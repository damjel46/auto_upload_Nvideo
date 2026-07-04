# naver_tv_uploader/row_processor.py
"""행 단위 오케스트레이션. 브라우저 계층과 분리되어 있어 ops 객체만 주입하면 테스트 가능."""
import traceback
from typing import Protocol

from excel_io import UploadRow, validate_row


class UploadOps(Protocol):
    def switch_channel(self, channel: str) -> None: ...
    def open_upload_dialog(self, upload_type: str) -> None: ...
    def select_file(self, path: str) -> None: ...
    def fill_details(self, title: str, description: str) -> None: ...
    def set_thumbnail(self, path: str | None) -> None: ...
    def wait_for_save_enabled(self) -> None: ...
    def save(self) -> None: ...


def process_row(ops: UploadOps, row: UploadRow) -> tuple[str, str]:
    error = validate_row(row)
    if error:
        return ("실패", error)

    try:
        ops.switch_channel(row.channel)
        ops.open_upload_dialog(row.upload_type)
        ops.select_file(row.video_path)
        ops.fill_details(row.title, row.description)
        ops.set_thumbnail(row.thumbnail_path)
        ops.wait_for_save_enabled()
        ops.save()
        return ("완료", "")
    except Exception as exc:  # 한 행의 실패가 전체 실행을 막지 않도록 함
        traceback.print_exc()
        return ("실패", str(exc))


def process_all(ops: UploadOps, rows: list[UploadRow]) -> list[tuple[int, str, str]]:
    results = []
    for row in rows:
        if row.status == "완료":  # "완료"만 건너뛴다 — "실패"였던 행은 다음 실행에서 재시도 대상
            continue
        status, note = process_row(ops, row)
        results.append((row.row_index, status, note))
    return results
