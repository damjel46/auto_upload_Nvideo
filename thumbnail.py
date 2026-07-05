# naver_tv_uploader/thumbnail.py
"""커버 이미지(16:9)와 1:1 커버에 동일한 커스텀 썸네일을 등록."""
from playwright.sync_api import Page

import selectors as SEL


def set_thumbnail(page: Page, thumbnail_path: str | None) -> None:
    """썸네일 경로가 있으면 16:9/1:1 커버에 등록한다.

    커버 관련 셀렉터가 실사이트와 맞지 않아 실패하면 예외가 그대로 전파된다.
    (row_processor는 이 경우 해당 행 전체를 실패로 처리한다 — 썸네일만 건너뛰고
    계속 진행하는 방식이 아니다. 이는 의도된 v1 동작이다.)
    """
    if not thumbnail_path:
        return

    page.locator(SEL.COVER_ICON_BUTTON).click()

    # 16:9와 1:1 커버 모두 같은 컴포넌트를 재사용하므로, 문서 순서상 첫 번째(16:9)와
    # 두 번째(1:1)로 구분한다.
    with page.expect_file_chooser() as fc_info:
        page.locator(SEL.COVER_CUSTOM_UPLOAD_SLOT).nth(0).click()
    fc_info.value.set_files(thumbnail_path)

    with page.expect_file_chooser() as fc_info_1x1:
        page.locator(SEL.COVER_CUSTOM_UPLOAD_SLOT).nth(1).click()
    fc_info_1x1.value.set_files(thumbnail_path)

    page.get_by_text(SEL.COVER_COMPLETE_BUTTON_TEXT, exact=True).click()
