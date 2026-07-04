# naver_tv_uploader/browser_session.py
"""Playwright persistent context 실행과 로그인 상태 확인."""
from playwright.sync_api import sync_playwright, Page

import selectors as SEL


def launch_persistent_context(profile_dir: str, headless: bool = False):
    playwright = sync_playwright().start()
    context = playwright.chromium.launch_persistent_context(
        profile_dir, headless=headless
    )
    return playwright, context


def is_logged_in(page: Page) -> bool:
    locator = page.locator(SEL.LOGGED_IN_MARKER)
    return locator.count() > 0 and locator.first.is_visible()


def ensure_logged_in(page: Page, wait_for_user=input) -> None:
    if is_logged_in(page):
        return
    print("네이버 로그인이 필요합니다. 브라우저 창에서 로그인한 뒤 Enter를 눌러주세요.")
    wait_for_user()
    if not is_logged_in(page):
        raise RuntimeError("로그인을 확인할 수 없습니다. 다시 시도해주세요.")
