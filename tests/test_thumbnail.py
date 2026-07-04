# naver_tv_uploader/tests/test_thumbnail.py
import upload_flow
import thumbnail


def test_set_thumbnail_does_nothing_when_path_is_none(studio_page, tmp_path):
    video = tmp_path / "video.mp4"
    video.write_bytes(b"x")
    upload_flow.open_upload_dialog(studio_page, "동영상")
    upload_flow.select_file(studio_page, str(video))

    thumbnail.set_thumbnail(studio_page, None)

    assert studio_page.locator("#cover-modal").is_visible() is False


def test_set_thumbnail_uploads_to_both_slots_and_closes_popup(studio_page, tmp_path):
    video = tmp_path / "video.mp4"
    video.write_bytes(b"x")
    thumb = tmp_path / "thumb.jpg"
    thumb.write_bytes(b"fake jpg bytes")
    upload_flow.open_upload_dialog(studio_page, "동영상")
    upload_flow.select_file(studio_page, str(video))

    thumbnail.set_thumbnail(studio_page, str(thumb))

    assert studio_page.eval_on_selector("#cover-file-input", "el => el.files[0].name") == "thumb.jpg"
    assert studio_page.eval_on_selector("#cover-1x1-file-input", "el => el.files[0].name") == "thumb.jpg"
    assert studio_page.locator("#cover-modal").is_visible() is False
