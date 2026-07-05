# naver_tv_uploader/tests/test_browser_session.py
from unittest.mock import MagicMock, patch

import browser_session


def test_is_logged_in_true_when_channel_button_present(studio_page):
    assert browser_session.is_logged_in(studio_page) is True


def test_is_logged_in_false_when_login_required_shown(logged_out_studio_page):
    assert browser_session.is_logged_in(logged_out_studio_page) is False


def test_ensure_logged_in_returns_immediately_if_already_logged_in(studio_page):
    calls = []
    browser_session.ensure_logged_in(studio_page, wait_for_user=lambda: calls.append(1))
    assert calls == []


def test_ensure_logged_in_waits_for_user_when_logged_out(logged_out_studio_page):
    calls = []

    def fake_wait():
        calls.append(1)
        # 사용자가 로그인했다고 가정하고 로그인 상태로 전환
        logged_out_studio_page.evaluate(
            "document.getElementById('dashboard').style.display='block';"
            "document.getElementById('login-required').style.display='none';"
        )

    browser_session.ensure_logged_in(logged_out_studio_page, wait_for_user=fake_wait)

    assert calls == [1]


def test_ensure_logged_in_raises_after_max_attempts_exhausted(logged_out_studio_page):
    calls = []

    def fake_wait():
        calls.append(1)
        # 로그인 상태로 전환되지 않음 (사용자가 로그인을 완료하지 못한 상황을 시뮬레이션)

    import pytest
    with pytest.raises(RuntimeError):
        browser_session.ensure_logged_in(logged_out_studio_page, wait_for_user=fake_wait, max_attempts=2)

    assert calls == [1, 1]


def test_launch_persistent_context_passes_chrome_channel_by_default():
    with patch("browser_session.sync_playwright") as mock_sync_playwright:
        mock_playwright = MagicMock()
        mock_sync_playwright.return_value.start.return_value = mock_playwright
        mock_context = MagicMock()
        mock_playwright.chromium.launch_persistent_context.return_value = mock_context

        playwright, context = browser_session.launch_persistent_context("some/profile/dir")

        mock_playwright.chromium.launch_persistent_context.assert_called_once_with(
            "some/profile/dir", headless=False, channel="chrome"
        )
        assert playwright is mock_playwright
        assert context is mock_context


def test_launch_persistent_context_allows_channel_override():
    with patch("browser_session.sync_playwright") as mock_sync_playwright:
        mock_playwright = MagicMock()
        mock_sync_playwright.return_value.start.return_value = mock_playwright

        browser_session.launch_persistent_context("some/profile/dir", channel="msedge")

        mock_playwright.chromium.launch_persistent_context.assert_called_once_with(
            "some/profile/dir", headless=False, channel="msedge"
        )
