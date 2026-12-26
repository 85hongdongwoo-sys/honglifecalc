use std::collections::HashMap;
use std::fs::{self, File, OpenOptions};
use std::io::Write;
use std::path::PathBuf;
use std::sync::Mutex;

use tauri::ipc::{InvokeBody, Request};
use tauri::{AppHandle, Emitter, Manager, State};
use tauri_plugin_global_shortcut::{Code, GlobalShortcutExt, Modifiers, Shortcut, ShortcutState};
use tauri_plugin_opener::OpenerExt;

/// Recordings in progress: id -> (temporary .part path, final path)
#[derive(Default)]
struct Recs(Mutex<HashMap<String, (PathBuf, PathBuf)>>);

fn out_dir(app: &AppHandle) -> Result<PathBuf, String> {
    let base = app
        .path()
        .video_dir()
        .or_else(|_| app.path().download_dir())
        .or_else(|_| app.path().home_dir())
        .map_err(|e| e.to_string())?;
    let dir = base.join("HongLife Screen Recorder");
    fs::create_dir_all(&dir).map_err(|e| e.to_string())?;
    Ok(dir)
}

fn clean_name(name: &str) -> String {
    let s: String = name
        .chars()
        .map(|c| if c.is_alphanumeric() || c == '-' || c == '_' || c == '.' || c == ' ' { c } else { '_' })
        .collect();
    let s = s.trim().trim_start_matches('.').to_string();
    if s.is_empty() { "recording.webm".into() } else { s }
}

fn inside_out_dir(app: &AppHandle, p: &PathBuf) -> Result<(), String> {
    let dir = out_dir(app)?;
    let dir = dir.canonicalize().map_err(|e| e.to_string())?;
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
    let id = format!("{}", std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).map(|d| d.as_nanos()).unwrap_or(0));
    recs.0.lock().map_err(|e| e.to_string())?.insert(id.clone(), (part, fin));
    Ok(id)
}

#[tauri::command]
fn rec_chunk(recs: State<Recs>, request: Request<'_>) -> Result<(), String> {
    let id = request
        .headers()
        .get("x-rec-id")
        .and_then(|v| v.to_str().ok())
        .ok_or("missing id")?
        .to_string();
    let InvokeBody::Raw(bytes) = request.body() else {
        return Err("expected raw bytes".into());
    };
    let part = {
        let map = recs.0.lock().map_err(|e| e.to_string())?;
        map.get(&id).ok_or("unknown recording")?.0.clone()
    };
    let mut f = OpenOptions::new().append(true).open(&part).map_err(|e| e.to_string())?;
    f.write_all(bytes).map_err(|e| e.to_string())?;
    Ok(())
}

#[tauri::command]
fn rec_end(recs: State<Recs>, id: String) -> Result<String, String> {
    let (part, fin) = recs.0.lock().map_err(|e| e.to_string())?.remove(&id).ok_or("unknown recording")?;
    fs::rename(&part, &fin).map_err(|e| e.to_string())?;
    Ok(fin.to_string_lossy().into_owned())
}

#[tauri::command]
fn open_file(app: AppHandle, path: String) -> Result<(), String> {
    let p = PathBuf::from(&path);
    inside_out_dir(&app, &p)?;
    app.opener().open_path(path, None::<&str>).map_err(|e| e.to_string())
}

#[tauri::command]
fn reveal(app: AppHandle, path: Option<String>) -> Result<(), String> {
    let p = match path {
        Some(p) => PathBuf::from(p),
        None => out_dir(&app)?,
    };
    inside_out_dir(&app, &p)?;
    if p.is_dir() {
        app.opener().open_path(p.to_string_lossy().into_owned(), None::<&str>).map_err(|e| e.to_string())
    } else {
        app.opener().reveal_item_in_dir(p).map_err(|e| e.to_string())
    }
}

#[tauri::command]
fn win_hide(app: AppHandle) {
    if let Some(w) = app.get_webview_window("main") {
        let _ = w.minimize();
    }
}

#[tauri::command]
fn win_show(app: AppHandle) {
    if let Some(w) = app.get_webview_window("main") {
        let _ = w.unminimize();
        let _ = w.show();
        let _ = w.set_focus();
    }
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    let stop = Shortcut::new(Some(Modifiers::CONTROL | Modifiers::ALT), Code::KeyR);
    let pause = Shortcut::new(Some(Modifiers::CONTROL | Modifiers::ALT), Code::KeyP);
    let (stop_h, pause_h) = (stop.clone(), pause.clone());
    tauri::Builder::default()
        .manage(Recs::default())
        .plugin(tauri_plugin_opener::init())
        .plugin(
            tauri_plugin_global_shortcut::Builder::new()
                .with_handler(move |app, sc, ev| {
                    if ev.state() != ShortcutState::Pressed {
                        return;
                    }
                    if sc == &stop_h {
                        let _ = app.emit("hotkey", "stop");
                    } else if sc == &pause_h {
                        let _ = app.emit("hotkey", "pause");
                    }
                })
                .build(),
        )
        .setup(move |app| {
            // A shortcut another program already uses is skipped quietly.
            let _ = app.global_shortcut().register(stop);
            let _ = app.global_shortcut().register(pause);
            Ok(())
        })
        .invoke_handler(tauri::generate_handler![
            rec_dir, rec_begin, rec_chunk, rec_end, open_file, reveal, win_hide, win_show
        ])
        .run(tauri::generate_context!())
        .expect("error while running Hong Life Screen Recorder");
}
