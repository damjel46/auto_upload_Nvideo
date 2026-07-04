# naver_tv_uploader/thumbnail.py
"""커버 이미지(16:9)와 1:1 커버에 동일한 커스텀 썸네일을 등록."""
from playwright.sync_api import Page

import selectors as SEL


def set_thumbnail(page: Page, thumbnail_path: str | None) -> None:
    if not thumbnail_path:
        return

    page.locator(SEL.COVER_ICON_BUTTON).click()

    with page.expect_file_chooser() as fc_info:
        page.locator(SEL.COVER_EMPTY_SLOT).click()
    fc_info.value.set_files(thumbnail_path)

    with page.expect_file_chooser() as fc_info_1x1:
        page.locator(SEL.COVER_1X1_EMPTY_SLOT).click()
    fc_info_1x1.value.set_files(thumbnail_path)

    page.get_by_text(SEL.COVER_COMPLETE_BUTTON_TEXT, exact=True).click()
