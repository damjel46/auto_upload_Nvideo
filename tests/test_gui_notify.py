# naver_tv_uploader/tests/test_gui_notify.py
# 주의: 아래 테스트들은 반드시 messagebox.showinfo/showerror 또는 tkinter.Tk를
# monkeypatch로 막아야 한다. 실제 팝업을 그대로 띄우면 사람이 클릭할 때까지
# 무한정 멈춘다 (테스트 실행이 영원히 끝나지 않음).
import gui_notify


def test_notify_shows_messagebox_and_prints_to_stdout(monkeypatch, capsys):
    import tkinter.messagebox as messagebox

    calls = []
    monkeypatch.setattr(messagebox, "showinfo", lambda title, message: calls.append((title, message)))

    gui_notify.notify("제목", "본문 메시지")

    captured = capsys.readouterr()
    assert "본문 메시지" in captured.out
    assert calls == [("제목", "본문 메시지")]


def test_notify_does_not_raise_when_tkinter_popup_fails(monkeypatch, capsys):
    import tkinter

    def broken_tk(*args, **kwargs):
        raise RuntimeError("디스플레이 없음 (시뮬레이션)")

    monkeypatch.setattr(tkinter, "Tk", broken_tk)

    gui_notify.notify("제목", "본문 메시지")  # 예외를 던지지 않아야 함

    captured = capsys.readouterr()
    assert "본문 메시지" in captured.out
    assert "팝업창 표시 실패" in captured.err
