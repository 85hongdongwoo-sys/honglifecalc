use std::collections::HashSet;
use std::fs;
use std::path::PathBuf;
use std::sync::Mutex;

use tauri::{AppHandle, Manager, State};
use tauri_plugin_opener::OpenerExt;

/// Output paths this app created in this session (only these may be removed after a failed or cancelled job).
#[derive(Default)]
struct Outs(Mutex<HashSet<PathBuf>>);

fn clean(s: &str) -> String {
    let t: String = s
        .chars()
        .map(|c| if matches!(c, '/' | '\\' | ':' | '*' | '?' | '"' | '<' | '>' | '|') || c.is_control() { '_' } else { c })
        .collect();
    let t = t.trim().trim_matches('.').to_string();
    if t.is_empty() { "video".into() } else { t }
}

fn tmp_dir(app: &AppHandle) -> Result<PathBuf, String> {
    let d = app.path().app_cache_dir().or_else(|_| app.path().temp_dir()).map_err(|e| e.to_string())?.join("work");
    fs::create_dir_all(&d).map_err(|e| e.to_string())?;
    Ok(d)
}

#[tauri::command]
fn file_size(path: String) -> Result<u64, String> {
    fs::metadata(&path).map(|m| m.len()).map_err(|e| e.to_string())
}

/// A file name next to the original that does not exist yet: "<stem>.<ext>", "<stem> (2).<ext>", ...
#[tauri::command]
fn free_path(outs: State<Outs>, dir: String, stem: String, ext: String) -> Result<String, String> {
    let d = PathBuf::from(&dir);
    if !d.is_dir() {
        return Err("folder not found".into());
    }
    let stem = clean(&stem);
    let ext = clean(&ext).to_lowercase();
    let mut p = d.join(format!("{}.{}", stem, ext));
    let mut n = 2;
    while p.exists() {
        p = d.join(format!("{} ({}).{}", stem, n, ext));
        n += 1;
    }
    outs.0.lock().map_err(|e| e.to_string())?.insert(p.clone());
    Ok(p.to_string_lossy().into_owned())
}

#[tauri::command]
fn temp_write(app: AppHandle, name: String, content: String) -> Result<String, String> {
    let p = tmp_dir(&app)?.join(clean(&name));
    fs::write(&p, content).map_err(|e| e.to_string())?;
    Ok(p.to_string_lossy().into_owned())
}

#[tauri::command]
fn temp_path(app: AppHandle, name: String) -> Result<String, String> {
    Ok(tmp_dir(&app)?.join(clean(&name)).to_string_lossy().into_owned())
}

#[tauri::command]
fn remove_partial(outs: State<Outs>, path: String) -> Result<(), String> {
    let p = PathBuf::from(&path);
    let mut set = outs.0.lock().map_err(|e| e.to_string())?;
    if set.remove(&p) && p.is_file() {
        fs::remove_file(&p).map_err(|e| e.to_string())?;
    }
    Ok(())
}

#[tauri::command]
fn open_file(app: AppHandle, path: String) -> Result<(), String> {
    if !PathBuf::from(&path).exists() {
        return Err("not found".into());
    }
    app.opener().open_path(path, None::<&str>).map_err(|e| e.to_string())
}

#[tauri::command]
fn reveal(app: AppHandle, path: String) -> Result<(), String> {
    let p = PathBuf::from(&path);
    if !p.exists() {
        return Err("not found".into());
    }
    app.opener().reveal_item_in_dir(p).map_err(|e| e.to_string())
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    tauri::Builder::default()
        .manage(Outs::default())
        .plugin(tauri_plugin_shell::init())
        .plugin(tauri_plugin_dialog::init())
        .plugin(tauri_plugin_opener::init())
        .invoke_handler(tauri::generate_handler![file_size, free_path, temp_write, temp_path, remove_partial, open_file, reveal])
        .run(tauri::generate_context!())
        .expect("error while running Hong Life Video Editor");
}
