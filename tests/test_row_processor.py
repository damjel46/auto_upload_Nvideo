# naver_tv_uploader/tests/test_row_processor.py
from excel_io import UploadRow
import row_processor


class FakeOps:
    def __init__(self, fail_on_channel=None):
        self.calls = []
        self.fail_on_channel = fail_on_channel

    def switch_channel(self, channel):
        self.calls.append(("switch_channel", channel))
        if channel == self.fail_on_channel:
            raise RuntimeError("채널을 찾을 수 없습니다")

    def open_upload_dialog(self, upload_type):
        self.calls.append(("open_upload_dialog", upload_type))

    def select_file(self, path):
        self.calls.append(("select_file", path))

    def fill_details(self, title, desc):
        self.calls.append(("fill_details", title, desc))

    def set_thumbnail(self, path):
        self.calls.append(("set_thumbnail", path))

    def wait_for_save_enabled(self):
        self.calls.append(("wait_for_save_enabled",))

    def save(self):
        self.calls.append(("save",))


def make_row(**overrides):
    defaults = dict(
        row_index=2, channel="nonni_2", upload_type="동영상",
        video_path=__file__,  # 존재하는 실제 파일 경로를 재사용
        title="제목", description="설명", thumbnail_path=None, status="",
    )
    defaults.update(overrides)
    return UploadRow(**defaults)


def test_process_row_calls_ops_in_order_and_returns_success():
    ops = FakeOps()
    row = make_row()

    status, note = row_processor.process_row(ops, row)

    assert status == "완료"
    assert note == ""
    assert ops.calls == [
        ("switch_channel", "nonni_2"),
        ("open_upload_dialog", "동영상"),
        ("select_file", row.video_path),
        ("fill_details", "제목", "설명"),
        ("set_thumbnail", None),
        ("wait_for_save_enabled",),
        ("save",),
    ]


def test_process_row_returns_failure_on_validation_error():
    ops = FakeOps()
    row = make_row(upload_type="블로그")

    status, note = row_processor.process_row(ops, row)

    assert status == "실패"
    assert "업로드유형" in note
    assert ops.calls == []


def test_process_row_returns_failure_when_ops_raises():
    ops = FakeOps(fail_on_channel="nonni_2")
    row = make_row()

    status, note = row_processor.process_row(ops, row)

    assert status == "실패"
    assert "채널을 찾을 수 없습니다" in note


def test_process_all_skips_completed_rows_and_continues_after_failure():
    ops = FakeOps(fail_on_channel="nonni_2")
    rows = [
        make_row(row_index=2, status="완료"),
        make_row(row_index=3, channel="nonni_2"),
        make_row(row_index=4, channel="nonni"),
    ]

    results = row_processor.process_all(ops, rows)

    assert results == [
        (3, "실패", "채널을 찾을 수 없습니다"),
        (4, "완료", ""),
    ]
