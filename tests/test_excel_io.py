# naver_tv_uploader/tests/test_excel_io.py
import openpyxl
import pytest
import excel_io


HEADERS = ["채널명", "업로드유형", "영상경로", "제목", "설명", "썸네일경로", "상태", "비고"]


def make_workbook(tmp_path, rows):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(HEADERS)
    for row in rows:
        ws.append(row)
    path = tmp_path / "sheet.xlsx"
    wb.save(path)
    return str(path)


def test_read_rows_parses_all_columns(tmp_path):
    path = make_workbook(
        tmp_path,
        [["nonni_2", "동영상", "C:/v/a.mp4", "제목1", "설명1", "", "", ""]],
    )

    rows = excel_io.read_rows(path)

    assert len(rows) == 1
    row = rows[0]
    assert row.row_index == 2
    assert row.channel == "nonni_2"
    assert row.upload_type == "동영상"
    assert row.video_path == "C:/v/a.mp4"
    assert row.title == "제목1"
    assert row.description == "설명1"
    assert row.thumbnail_path is None
    assert row.status == ""


def test_validate_row_rejects_bad_upload_type(tmp_path):
    path = make_workbook(
        tmp_path,
        [["nonni_2", "블로그", "C:/v/a.mp4", "제목1", "설명1", "", "", ""]],
    )
    row = excel_io.read_rows(path)[0]

    error = excel_io.validate_row(row)

    assert error == "업로드유형은 '동영상' 또는 '클립'이어야 합니다."


def test_validate_row_rejects_title_over_limit_for_clip(tmp_path):
    long_title = "가" * 25
    path = make_workbook(
        tmp_path,
        [["nonni_2", "클립", "C:/v/a.mp4", long_title, "1234567890", "", "", ""]],
    )
    row = excel_io.read_rows(path)[0]

    error = excel_io.validate_row(row)

    assert error == "클립 제목은 24자 이하여야 합니다."


def test_validate_row_accepts_valid_video_row(tmp_path):
    path = make_workbook(
        tmp_path,
        [["nonni_2", "동영상", str(tmp_path / "missing.mp4"), "제목1", "설명1", "", "", ""]],
    )
    row = excel_io.read_rows(path)[0]

    error = excel_io.validate_row(row)

    assert error == "영상 파일을 찾을 수 없습니다: " + str(tmp_path / "missing.mp4")


def test_write_status_updates_status_and_note(tmp_path):
    path = make_workbook(
        tmp_path,
        [["nonni_2", "동영상", "C:/v/a.mp4", "제목1", "설명1", "", "", ""]],
    )

    excel_io.write_status(path, row_index=2, status="완료", note="")

    wb = openpyxl.load_workbook(path)
    ws = wb.active
    assert ws.cell(row=2, column=7).value == "완료"
    assert ws.cell(row=2, column=8).value in (None, "")
