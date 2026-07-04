# naver_tv_uploader/channel.py
"""Creator Studio 좌측 채널 드롭다운을 통한 채널 전환."""
import re

from playwright.sync_api import Page

import selectors as SEL


def switch_channel(page: Page, channel_name: str, timeout_ms: int = 5000) -> None:
    current = page.locator(SEL.CHANNEL_SWITCHER_BUTTON).inner_text().strip()
    if current == channel_name:
        return

    page.locator(SEL.CHANNEL_SWITCHER_BUTTON).click()
    exact = re.compile(rf"^{re.escape(channel_name)}$")
    item = page.locator(SEL.CHANNEL_ITEM).filter(has_text=exact).first
    item.click(timeout=timeout_ms)
    page.wait_for_function(
        f"document.querySelector('{SEL.CHANNEL_SWITCHER_BUTTON}').textContent.trim() === '{channel_name}'",
        timeout=timeout_ms,
    )
