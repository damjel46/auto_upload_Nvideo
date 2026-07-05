# naver_tv_uploader/tests/test_upload_flow.py
import upload_flow


def test_full_video_upload_flow_appends_to_content_list(studio_page, tmp_path):
    video = tmp_path / "video.mp4"
    video.write_bytes(b"fake video bytes")

    upload_flow.open_upload_dialog(studio_page, "동영상")
    upload_flow.select_file(studio_page, str(video))
    upload_flow.fill_details(studio_page, "제 목", "설명 내용")

    assert studio_page.locator("#visibility-public").is_checked() is True

    upload_flow.wait_for_save_enabled(studio_page, timeout_ms=2000)
    upload_flow.save(studio_page)

    items = studio_page.locator(".content-item")
    assert items.count() == 1
    assert items.first.inner_text() == "제 목"


def test_clip_upload_uses_clip_modal_title(studio_page, tmp_path):
    video = tmp_path / "clip.mp4"
    video.write_bytes(b"fake clip bytes")

    upload_flow.open_upload_dialog(studio_page, "클립")
    assert studio_page.locator("#upload-modal-title").inner_text() == "클립 업로드"

    upload_flow.select_file(studio_page, str(video))
    assert studio_page.locator("#detail-title-heading").inner_text() == "클립 상세 정보"


def test_open_upload_dialog_rejects_unknown_upload_type(studio_page):
    import pytest

    with pytest.raises(ValueError):
        upload_flow.open_upload_dialog(studio_page, "블로그")
