# naver_tv_uploader/excel_io.py
"""엑셀 읽기/쓰기/검증. 컬럼 순서: 채널명, 업로드유형, 영상경로, 제목, 설명, 썸네일경로, 상태, 비고."""
from dataclasses import dataclass
import os
import openpyxl

HEADERS = ["채널명", "업로드유형", "영상경로", "제목", "설명", "썸네일경로", "상태", "비고"]

VALID_UPLOAD_TYPES = ("동영상", "클립")
TITLE_LIMITS = {"동영상": 120, "클립": 24}
DESC_LIMITS = {"동영상": (0, 3000), "클립": (10, 200)}

COL_CHANNEL = 1
COL_UPLOAD_TYPE = 2
COL_VIDEO_PATH = 3
COL_TITLE = 4
COL_DESCRIPTION = 5
COL_THUMBNAIL_PATH = 6
COL_STATUS = 7
COL_NOTE = 8


@dataclass
class UploadRow:
    row_index: int
    channel: str
    upload_type: str
    video_path: str
    title: str
    description: str
    thumbnail_path: str | None
    status: str


def read_rows(path: str) -> list[UploadRow]:
    if not os.path.isfile(path):
        raise FileNotFoundError(f"엑셀 파일을 찾을 수 없습니다: {path}")

    wb = openpyxl.load_workbook(path)
    ws = wb.active

    header = [ws.cell(row=1, column=i).value for i in range(1, 9)]
    if header != HEADERS:
        raise ValueError(f"엑셀 헤더가 올바르지 않습니다. 필요한 컬럼 순서: {HEADERS}")

    rows: list[UploadRow] = []
    for excel_row in range(2, ws.max_row + 1):
        channel = ws.cell(row=excel_row, column=COL_CHANNEL).value
        if channel is None or str(channel).strip() == "":
            continue
        thumbnail = ws.cell(row=excel_row, column=COL_THUMBNAIL_PATH).value
        rows.append(
            UploadRow(
                row_index=excel_row,
                channel=str(channel).strip(),
                upload_type=str(ws.cell(row=excel_row, column=COL_UPLOAD_TYPE).value or "").strip(),
                video_path=str(ws.cell(row=excel_row, column=COL_VIDEO_PATH).value or "").strip(),
                title=str(ws.cell(row=excel_row, column=COL_TITLE).value or ""),
                description=str(ws.cell(row=excel_row, column=COL_DESCRIPTION).value or ""),
                thumbnail_path=(str(thumbnail).strip() if thumbnail else None),
                status=str(ws.cell(row=excel_row, column=COL_STATUS).value or "").strip(),
            )
        )
    return rows


def validate_row(row: UploadRow) -> str | None:
    if row.upload_type not in VALID_UPLOAD_TYPES:
        return "업로드유형은 '동영상' 또는 '클립'이어야 합니다."

    title_limit = TITLE_LIMITS[row.upload_type]
    if len(row.title) > title_limit:
        label = "클립" if row.upload_type == "클립" else "동영상"
        return f"{label} 제목은 {title_limit}자 이하여야 합니다."

    min_len, max_len = DESC_LIMITS[row.upload_type]
    if not (min_len <= len(row.description) <= max_len):
        label = "클립" if row.upload_type == "클립" else "동영상"
        return f"{label} 설명은 {min_len}~{max_len}자여야 합니다."

    if not os.path.isfile(row.video_path):
        return f"영상 파일을 찾을 수 없습니다: {row.video_path}"

    if row.thumbnail_path and not os.path.isfile(row.thumbnail_path):
        return f"썸네일 파일을 찾을 수 없습니다: {row.thumbnail_path}"

    return None


def write_status(path: str, row_index: int, status: str, note: str) -> None:
    wb = openpyxl.load_workbook(path)
    ws = wb.active
    ws.cell(row=row_index, column=COL_STATUS).value = status
    ws.cell(row=row_index, column=COL_NOTE).value = note
    wb.save(path)
