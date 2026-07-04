# naver_tv_uploader/tests/test_browser_session.py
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
