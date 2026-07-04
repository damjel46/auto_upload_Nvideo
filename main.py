# naver_tv_uploader/main.py
"""CLI 진입점: 엑셀을 읽어 순서대로 네이버TV에 업로드한다."""
import argparse
import datetime
import pathlib

import browser_session
import channel as channel_mod
import excel_io
import row_processor
import thumbnail
import upload_flow

DEFAULT_PROFILE_DIR = str(pathlib.Path(__file__).parent / "chrome_profile")
DASHBOARD_URL = "https://creator.tv.naver.com/"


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


def run(excel_path: str, profile_dir: str = DEFAULT_PROFILE_DIR) -> None:
    with browser_session.browser_session(profile_dir) as context:
        page = context.pages[0] if context.pages else context.new_page()
        page.goto(DASHBOARD_URL)
        browser_session.ensure_logged_in(page)

        rows = excel_io.read_rows(excel_path)
        ops = RealUploadOps(page)
        results = row_processor.process_all(ops, rows)

        log_path = f"upload_log_{datetime.datetime.now():%Y%m%d_%H%M%S}.txt"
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

        print(f"완료 {success}건, 실패 {failure}건. 로그: {log_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="네이버TV 업로드 자동화")
    parser.add_argument("excel_path", help="업로드 목록 엑셀 파일 경로")
    parser.add_argument("--profile-dir", default=DEFAULT_PROFILE_DIR)
    args = parser.parse_args()
    run(args.excel_path, args.profile_dir)


if __name__ == "__main__":
    main()
