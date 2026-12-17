// 윈도우에서 실행할 때 검은 명령창이 뜨지 않게
#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

fn main() {
    honglife_calendar_lib::run()
}
