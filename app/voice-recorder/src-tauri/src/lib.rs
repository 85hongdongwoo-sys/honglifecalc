use std::collections::HashMap;
use std::fs::{self, File, OpenOptions};
use std::io::{Seek, SeekFrom, Write};
use std::path::PathBuf;
use std::sync::Mutex;
use std::time::UNIX_EPOCH;

use serde::Serialize;
use tauri::ipc::{InvokeBody, Request};
use tauri::{AppHandle, Emitter, Manager, State};
use tauri_plugin_global_shortcut::{Code, GlobalShortcutExt, Modifiers, Shortcut, ShortcutState};
use tauri_plugin_opener::OpenerExt;

/// Recordings in progress: id -> (temporary .part path, final path)
#[derive(Default)]
struct Recs(Mutex<HashMap<String, (PathBuf, PathBuf)>>);

const EXTS: [&str; 4] = ["m4a", "wav", "webm", "mp3"];

fn out_dir(app: &AppHandle) -> Result<PathBuf, String> {
    let base = app
        .path()
        .audio_dir()
        .or_else(|_| app.path().document_dir())
        .or_else(|_| app.path().home_dir())
        .map_err(|e| e.to_string())?;
    let dir = base.join("HongLife Recorder");
    fs::create_dir_all(&dir).map_err(|e| e.to_string())?;
    Ok(dir)
}

fn clean_name(name: &str) -> String {
    let s: String = name
        .chars()
        .map(|c| if c.is_alphanumeric() || matches!(c, '-' | '_' | '.' | ' ') { c } else { '_' })
        .collect();
    let s = s.trim().trim_start_matches('.').to_string();
    if s.is_empty() { "recording.mp3".into() } else { s }
}

fn inside(app: &AppHandle, p: &PathBuf) -> Result<(), String> {
    let dir = out_dir(app)?.canonicalize().map_err(|e| e.to_string())?;
    let p = p.canonicalize().map_err(|e| e.to_string())?;
    if p.starts_with(&dir) { Ok(()) } else { Err("not allowed".into()) }
}

#[tauri::command]
fn rec_dir(app: AppHandle) -> Result<String, String> {
    Ok(out_dir(&app)?.to_string_lossy().into_owned())
}

#[tauri::command]
fn rec_begin(app: AppHandle, recs: State<Recs>, name: String) -> Result<String, String> {
    let dir = out_dir(&app)?;
    let name = clean_name(&name);
    let (stem, ext) = match name.rfind('.') {
        Some(i) => (name[..i].to_string(), name[i..].to_string()),
        None => (name.clone(), String::new()),
    };
    let mut fin = dir.join(&name);
    let mut n = 2;
    while fin.exists() {
        fin = dir.join(format!("{} ({}){}", stem, n, ext));
        n += 1;
    }
    let part = fin.with_extension(format!("{}.part", ext.trim_start_matches('.')));
    File::create(&part).map_err(|e| e.to_string())?;
    let id = format!("{}", std::time::SystemTime::now().duration_since(UNIX_EPOCH).map(|d| d.as_nanos()).unwrap_or(0));
    recs.0.lock().map_err(|e| e.to_string())?.insert(id.clone(), (part, fin));
    Ok(id)
}

#[tauri::command]
fn rec_chunk(recs: State<Recs>, request: Request<'_>) -> Result<(), String> {
    let id = request.headers().get("x-rec-id").and_then(|v| v.to_str().ok()).ok_or("missing id")?.to_string();
    let InvokeBody::Raw(bytes) = request.body() else {
        return Err("expected raw bytes".into());
    };
    let part = {
        let map = recs.0.lock().map_err(|e| e.to_string())?;
        map.get(&id).ok_or("unknown recording")?.0.clone()
    };
    let mut f = OpenOptions::new().append(true).open(&part).map_err(|e| e.to_string())?;
    f.write_all(bytes).map_err(|e| e.to_string())
}

/// Finish: for WAV, write the real sizes into the 44-byte header; then rename .part to the final name.
#[tauri::command]
fn rec_end(recs: State<Recs>, id: String, wav: bool) -> Result<String, String> {
    let (part, fin) = recs.0.lock().map_err(|e| e.to_string())?.remove(&id).ok_or("unknown recording")?;
    if wav {
        let len = fs::metadata(&part).map_err(|e| e.to_string())?.len();
        if len >= 44 {
            let data = (len - 44).min(u32::MAX as u64) as u32;
            let mut f = OpenOptions::new().write(true).open(&part).map_err(|e| e.to_string())?;
            f.seek(SeekFrom::Start(4)).map_err(|e| e.to_string())?;
            f.write_all(&(data.saturating_add(36)).to_le_bytes()).map_err(|e| e.to_string())?;
            f.seek(SeekFrom::Start(40)).map_err(|e| e.to_string())?;
            f.write_all(&data.to_le_bytes()).map_err(|e| e.to_string())?;
        }
    }
    fs::rename(&part, &fin).map_err(|e| e.to_string())?;
    Ok(fin.to_string_lossy().into_owned())
}

#[derive(Serialize)]
struct RecRow {
    name: String,
    path: String,
    size: u64,
    mtime: u64,
    marks: usize,
}

#[tauri::command]
fn list_recs(app: AppHandle) -> Result<Vec<RecRow>, String> {
    let dir = out_dir(&app)?;
    let mut rows = Vec::new();
    for e in fs::read_dir(&dir).map_err(|e| e.to_string())?.flatten() {
        let p = e.path();
        let ext = p.extension().and_then(|x| x.to_str()).unwrap_or("").to_lowercase();
        if !EXTS.contains(&ext.as_str()) || !p.is_file() {
            continue;
        }
        let m = match e.metadata() { Ok(m) => m, Err(_) => continue };
        let mtime = m.modified().ok().and_then(|t| t.duration_since(UNIX_EPOCH).ok()).map(|d| d.as_secs()).unwrap_or(0);
        let mut side = p.clone().into_os_string();
        side.push(".markers.txt");
        let marks = fs::read_to_string(PathBuf::from(side)).map(|s| s.lines().filter(|l| !l.trim().is_empty()).count()).unwrap_or(0);
        rows.push(RecRow { name: e.file_name().to_string_lossy().into_owned(), path: p.to_string_lossy().into_owned(), size: m.len(), mtime, marks });
    }
    rows.sort_by(|a, b| b.mtime.cmp(&a.mtime));
    rows.truncate(200);
    Ok(rows)
}

#[tauri::command]
fn write_markers(app: AppHandle, path: String, text: String) -> Result<(), String> {
    let p = PathBuf::from(&path);
    inside(&app, &p)?;
    let mut side = p.into_os_string();
    side.push(".markers.txt");
    fs::write(PathBuf::from(side), text).map_err(|e| e.to_string())
}

#[tauri::command]
fn open_file(app: AppHandle, path: String) -> Result<(), String> {
    let p = PathBuf::from(&path);
    inside(&app, &p)?;
    app.opener().open_path(path, None::<&str>).map_err(|e| e.to_string())
}

#[tauri::command]
fn reveal(app: AppHandle, path: Option<String>) -> Result<(), String> {
    let p = match path { Some(p) => PathBuf::from(p), None => out_dir(&app)? };
    inside(&app, &p)?;
    if p.is_dir() {
        app.opener().open_path(p.to_string_lossy().into_owned(), None::<&str>).map_err(|e| e.to_string())
    } else {
        app.opener().reveal_item_in_dir(p).map_err(|e| e.to_string())
    }
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    let toggle = Shortcut::new(Some(Modifiers::CONTROL | Modifiers::ALT), Code::KeyR);
    let pause = Shortcut::new(Some(Modifiers::CONTROL | Modifiers::ALT), Code::KeyP);
    let mark = Shortcut::new(Some(Modifiers::CONTROL | Modifiers::ALT), Code::KeyM);
    let (t2, p2, m2) = (toggle.clone(), pause.clone(), mark.clone());
    tauri::Builder::default()
        .manage(Recs::default())
        .plugin(tauri_plugin_opener::init())
        .plugin(
            tauri_plugin_global_shortcut::Builder::new()
                .with_handler(move |app, sc, ev| {
                    if ev.state() != ShortcutState::Pressed {
                        return;
                    }
                    let k = if sc == &t2 { "toggle" } else if sc == &p2 { "pause" } else if sc == &m2 { "mark" } else { return };
                    let _ = app.emit("hotkey", k);
                })
                .build(),
        )
        .setup(move |app| {
            // A shortcut another program already uses is skipped quietly.
            let _ = app.global_shortcut().register(toggle);
            let _ = app.global_shortcut().register(pause);
            let _ = app.global_shortcut().register(mark);
            Ok(())
        })
        .invoke_handler(tauri::generate_handler![rec_dir, rec_begin, rec_chunk, rec_end, list_recs, write_markers, open_file, reveal])
        .run(tauri::generate_context!())
        .expect("error while running Hong Life Voice Recorder");
}
