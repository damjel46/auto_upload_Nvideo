# naver_tv_uploader/channel.py
"""Creator Studio 좌측 채널 드롭다운을 통한 채널 전환."""
import re

from playwright.sync_api import Page

import selectors as SEL


def switch_channel(page: Page, channel_name: str, timeout_ms: int = 5000) -> None:
    current = page.locator(SEL.CHANNEL_SWITCHER_BUTTON).first.inner_text().strip()
    if current == channel_name:
        return

    page.locator(SEL.CHANNEL_SWITCHER_BUTTON).first.click()
    # has_text는 부분 문자열 매칭이므로, "nonni"가 "nonni_2"에도 매칭되는 것을 막기 위해 정확히 일치하는 항목만 선택한다.
    exact = re.compile(rf"^{re.escape(channel_name)}$")
    item = page.locator(SEL.CHANNEL_ITEM).filter(has_text=exact).first
    try:
        item.click(timeout=timeout_ms)
    except Exception as e:
        raise RuntimeError(f"채널 '{channel_name}'을(를) 찾을 수 없습니다.") from e
    page.wait_for_function(
        "([sel, name]) => document.querySelector(sel).textContent.trim() === name",
        arg=[SEL.CHANNEL_SWITCHER_BUTTON, channel_name],
        timeout=timeout_ms,
    )
