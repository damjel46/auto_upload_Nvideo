# naver_tv_uploader/upload_flow.py
"""업로드 메뉴 열기 -> 파일 선택 -> 제목/설명 입력 -> 저장 활성화 대기 -> 저장."""
from playwright.sync_api import Page

import selectors as SEL


def open_upload_dialog(page: Page, upload_type: str) -> None:
    if upload_type not in ("동영상", "클립"):
        raise ValueError(f"알 수 없는 업로드유형입니다: {upload_type!r}")

    page.get_by_text(SEL.CREATE_BUTTON_TEXT, exact=True).click()
    menu_text = SEL.MENU_VIDEO_TEXT if upload_type == "동영상" else SEL.MENU_CLIP_TEXT
    # 메뉴 항목 텍스트가 화면에 중복 렌더링되는 경우가 있어(listbox 안/밖) .first로 특정한다.
    page.get_by_text(menu_text, exact=True).first.click()


def select_file(page: Page, video_path: str) -> None:
    with page.expect_file_chooser() as fc_info:
        page.get_by_text(SEL.FILE_SELECT_BUTTON_TEXT, exact=True).click()
    fc_info.value.set_files(video_path)


def fill_details(page: Page, title: str, description: str) -> None:
    # CSS class 기반 선택은 실사이트에서 다른 무관한 입력창과 클래스가 겹쳐 불안정했다.
    # 화면에 보이는 라벨 텍스트로 찾는 접근성 기반 방식이 훨씬 안정적이다.
    page.get_by_role("textbox", name=SEL.TITLE_LABEL_TEXT).fill(title)
    page.get_by_role("textbox", name=SEL.DESC_LABEL_TEXT).fill(description)
    # 공개 여부 기본값이 항상 "공개"는 아닐 수 있어 명시적으로 선택한다.
    # exact=True로 매칭해 "비공개"/"공개 예약"과 헷갈리지 않게 한다.
    page.get_by_role("radio", name=SEL.PUBLIC_RADIO_LABEL_TEXT, exact=True).check()


def wait_for_save_enabled(page: Page, timeout_ms: int = 180000) -> None:
    page.wait_for_selector(f"{SEL.SAVE_BUTTON}:not([disabled])", timeout=timeout_ms)


def save(page: Page) -> None:
    page.locator(SEL.SAVE_BUTTON).click()
    # 인코딩이 아직 끝나지 않았을 때 "영상을 인코딩하고 있습니다" 확인 팝업이 뜨는
    # 경우가 있다 (항상 뜨는 건 아님). 뜨면 확인을 눌러 닫아준다.
    try:
        page.get_by_role(
            "button", name=SEL.ENCODING_CONFIRM_BUTTON_TEXT, exact=True
        ).click(timeout=SEL.ENCODING_CONFIRM_TIMEOUT_MS)
    except Exception:
        pass
