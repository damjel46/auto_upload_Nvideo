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
from gui_notify import notify as _notify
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


PROFILE_CONFIG_FILENAME = "profile_dir.txt"


def _resolve_profile_dir(cli_arg: str | None) -> str:
    """--profile-dir 인자가 있으면 그대로 쓴다.

    없으면 exe와 같은 폴더의 `profile_dir.txt`에 적힌 경로를 쓴다. 이 파일은
    회사 계정처럼 평소 쓰는 크롬의 진짜 로그인 프로필을 재사용해야 하는
    사용자가, 매번 명령줄에 --profile-dir를 치지 않고도 exe를 더블클릭만 하면
    같은 경로가 쓰이도록 하기 위한 설정 파일이다. 둘 다 없으면 기존처럼
    자동화 전용 프로필(`chrome_profile`)을 쓴다.
    """
    if cli_arg:
        return cli_arg
    config_path = _app_dir() / PROFILE_CONFIG_FILENAME
    if config_path.exists():
        content = config_path.read_text(encoding="utf-8").strip()
        if content:
            return content
    return str(_app_dir() / "chrome_profile")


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
    parser.add_argument(
        "--profile-dir",
        default=None,
        help=(
            "로그인 세션을 저장할 Chrome 프로필 폴더. 생략하면 exe와 같은 폴더의 "
            f"{PROFILE_CONFIG_FILENAME} 파일에 적힌 경로를, 그마저 없으면 "
            "chrome_profile 폴더를 쓴다."
        ),
    )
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
        run(excel_path, _resolve_profile_dir(args.profile_dir), headless=args.headless)
    except (FileNotFoundError, ValueError, RuntimeError, PlaywrightError) as exc:
        _notify("오류", f"오류: {exc}", error=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
