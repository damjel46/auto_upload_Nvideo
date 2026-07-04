# naver_tv_uploader/tests/test_channel.py
import channel


def test_switch_channel_updates_displayed_channel(studio_page):
    channel.switch_channel(studio_page, "nonni")

    assert studio_page.locator("#channel-btn").inner_text().strip() == "nonni"


def test_switch_channel_is_noop_when_already_active(studio_page):
    # nonni_2가 기본값이므로 같은 채널로 전환 시도해도 드롭다운이 열려있지 않아야 함
    channel.switch_channel(studio_page, "nonni_2")

    assert studio_page.locator("#channel-list").is_visible() is False


def test_switch_channel_raises_when_channel_not_found(studio_page):
    import pytest

    with pytest.raises(Exception):
        channel.switch_channel(studio_page, "존재하지않는채널", timeout_ms=500)
