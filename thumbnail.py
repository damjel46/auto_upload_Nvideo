# naver_tv_uploader/thumbnail.py
"""커버 이미지(16:9)에 커스텀 썸네일을 등록."""
from playwright.sync_api import Page

import selectors as SEL


def set_thumbnail(page: Page, thumbnail_path: str | None) -> None:
    """썸네일 경로가 있으면 16:9 커버에 등록한다. (1:1 커버는 실사용상 별도 선택 불필요)

    커버 관련 셀렉터가 실사이트와 맞지 않아 실패하면 예외가 그대로 전파된다.
    (row_processor는 이 경우 해당 행 전체를 실패로 처리한다 — 썸네일만 건너뛰고
    계속 진행하는 방식이 아니다. 이는 의도된 v1 동작이다.)
    """
    if not thumbnail_path:
        return

    page.locator(SEL.COVER_ICON_BUTTON).click()

    # 실사용 확인 결과 1:1 커버는 별도로 선택하지 않아도 되어, 16:9 커버만 등록한다.
    with page.expect_file_chooser() as fc_info:
        page.locator(SEL.COVER_CUSTOM_UPLOAD_SLOT).first.click()
    fc_info.value.set_files(thumbnail_path)

    page.get_by_text(SEL.COVER_COMPLETE_BUTTON_TEXT, exact=True).click()
