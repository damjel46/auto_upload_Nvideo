# naver_tv_uploader/browser_session.py
"""Playwright persistent context 실행과 로그인 상태 확인."""
from contextlib import contextmanager

from playwright.sync_api import sync_playwright, Page

import selectors as SEL


def launch_persistent_context(
    profile_dir: str, headless: bool = False, channel: str = "chrome"
):
    # headless 기본값은 False: 최초 설정 시 사용자가 브라우저 창에서
    # 실제 네이버 로그인 페이지를 보고 직접 상호작용할 수 있어야 하기 때문
    # (테스트 픽스처는 항상 headless로 실행됨).
    # channel 기본값은 "chrome": Playwright 전용 크로미움을 따로 배포/설치할
    # 필요 없이, 대상 PC에 이미 설치된 크롬을 그대로 제어하기 위함.
    playwright = sync_playwright().start()
    context = playwright.chromium.launch_persistent_context(
        profile_dir, headless=headless, channel=channel
    )
    return playwright, context


@contextmanager
def browser_session(profile_dir: str, headless: bool = False, channel: str = "chrome"):
    """launch_persistent_context를 감싸 컨텍스트 종료를 보장하는 헬퍼.
    사용 예: with browser_session(profile_dir) as context: ...
    """
    playwright, context = launch_persistent_context(
        profile_dir, headless=headless, channel=channel
    )
    try:
        yield context
    finally:
        context.close()
        playwright.stop()


def is_logged_in(page: Page) -> bool:
    locator = page.locator(SEL.LOGGED_IN_MARKER)
    return locator.count() > 0 and locator.first.is_visible()


def ensure_logged_in(page: Page, wait_for_user=input, max_attempts: int = 5) -> None:
    if is_logged_in(page):
        return
    print("네이버 로그인이 필요합니다. 브라우저 창에서 로그인한 뒤 Enter를 눌러주세요.")
    for _ in range(max_attempts):
        wait_for_user()
        if is_logged_in(page):
            return
        print("아직 로그인이 확인되지 않았습니다. 로그인을 완료한 뒤 다시 Enter를 눌러주세요.")
    raise RuntimeError("로그인을 확인할 수 없습니다. 다시 시도해주세요.")
