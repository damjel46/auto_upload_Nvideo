# naver_tv_uploader/main.py
"""CLI/더블클릭 진입점: 엑셀을 읽어 순서대로 네이버TV에 업로드한다."""
import argparse
import datetime
import pathlib
import sys

import browser_session
import channel as channel_mod
import excel_io
import row_processor
import thumbnail
import upload_flow
from playwright.sync_api import Error as PlaywrightError

DASHBOARD_URL = "https://creator.tv.naver.com/"


def _app_dir() -> pathlib.Path:
    """실행 기준 폴더를 계산한다.

    PyInstaller로 빌드된 실행파일에서는 `__file__`이 실행 시 압축 해제되는
    임시 폴더를 가리키므로, `chrome_profile`/로그 파일이 실행할 때마다
    사라지는 문제가 생긴다. `sys.frozen`이 True면 실제 exe 파일이 있는
    폴더를 기준으로 삼는다.
    """
    if getattr(sys, "frozen", False):
        return pathlib.Path(sys.executable).parent
    return pathlib.Path(__file__).parent


DEFAULT_PROFILE_DIR = str(_app_dir() / "chrome_profile")


def _resolve_excel_path(cli_arg: str | None, ask_func=None) -> str | None:
    """커맨드라인 인자가 있으면 그대로 쓰고, 없으면 파일선택창을 띄운다."""
    if cli_arg:
        return cli_arg

    if ask_func is None:
        from tkinter import filedialog

        ask_func = filedialog.askopenfilename

    selected = ask_func(
        title="업로드 목록 엑셀 파일을 선택하세요",
        filetypes=[("Excel files", "*.xlsx"), ("모든 파일", "*.*")],
    )
    return selected or None


def _notify(title: str, message: str, error: bool = False) -> None:
    """콘솔 출력과 함께, 가능하면 팝업창으로도 알린다 (콘솔이 안 보이는
    실행 환경을 고려한 이중 안내). 팝업 자체가 실패해도 이 함수는 예외를
    던지지 않지만, 진단을 위해 실패 사유를 stderr에 남긴다."""
    print(message)
    try:
        import tkinter as tk
        from tkinter import messagebox

        root = tk.Tk()
        root.withdraw()
        if error:
            messagebox.showerror(title, message)
        else:
            messagebox.showinfo(title, message)
        root.destroy()
    except Exception as exc:
        print(f"(팝업창 표시 실패, 무시하고 진행: {exc})", file=sys.stderr)


class RealUploadOps:
    def __init__(self, page):
        self.page = page

    def switch_channel(self, channel: str) -> None:
        channel_mod.switch_channel(self.page, channel)

    def open_upload_dialog(self, upload_type: str) -> None:
        upload_flow.open_upload_dialog(self.page, upload_type)

    def select_file(self, path: str) -> None:
        upload_flow.select_file(self.page, path)

    def fill_details(self, title: str, description: str) -> None:
        upload_flow.fill_details(self.page, title, description)

    def set_thumbnail(self, path) -> None:
        thumbnail.set_thumbnail(self.page, path)

    def wait_for_save_enabled(self) -> None:
        upload_flow.wait_for_save_enabled(self.page)

    def save(self) -> None:
        upload_flow.save(self.page)


def run(excel_path: str, profile_dir: str = DEFAULT_PROFILE_DIR, headless: bool = False) -> None:
    with browser_session.browser_session(profile_dir, headless=headless) as context:
        page = context.pages[0] if context.pages else context.new_page()
        page.goto(DASHBOARD_URL)
        browser_session.ensure_logged_in(page)

        rows = excel_io.read_rows(excel_path)
        ops = RealUploadOps(page)
        results = row_processor.process_all(ops, rows)

        log_path = str(
            _app_dir() / f"upload_log_{datetime.datetime.now():%Y%m%d_%H%M%S}.txt"
        )
        success = 0
        failure = 0
        with open(log_path, "w", encoding="utf-8") as log_file:
            for row_index, status, note in results:
                excel_io.write_status(excel_path, row_index, status, note)
                log_file.write(f"[{row_index}] {status} {note}\n")
                if status == "완료":
                    success += 1
                else:
                    failure += 1

        _notify(
            "업로드 완료",
            f"완료 {success}건, 실패 {failure}건.\n로그: {log_path}",
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="네이버TV 업로드 자동화")
    parser.add_argument(
        "excel_path",
        nargs="?",
        default=None,
        help="업로드 목록 엑셀 파일 경로 (생략하면 파일선택창이 뜬다)",
    )
    parser.add_argument("--profile-dir", default=DEFAULT_PROFILE_DIR)
    parser.add_argument(
        "--headless",
        action="store_true",
        help="브라우저 창을 표시하지 않고 실행 (이미 로그인된 프로필 필요)",
    )
    args = parser.parse_args()

    excel_path = _resolve_excel_path(args.excel_path)
    if not excel_path:
        _notify("알림", "파일을 선택하지 않아 종료합니다.")
        return

    try:
        run(excel_path, args.profile_dir, headless=args.headless)
    except (FileNotFoundError, ValueError, RuntimeError, PlaywrightError) as exc:
        _notify("오류", f"오류: {exc}", error=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
