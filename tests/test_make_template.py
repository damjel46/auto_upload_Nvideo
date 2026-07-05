import make_template


def test_ask_save_path_returns_selected_path():
    result = make_template._ask_save_path(ask_func=lambda **kwargs: "picked.xlsx")

    assert result == "picked.xlsx"


def test_ask_save_path_returns_none_when_cancelled():
    result = make_template._ask_save_path(ask_func=lambda **kwargs: "")

    assert result is None


def test_ask_save_path_passes_default_filename_to_dialog():
    captured = {}

    def fake_ask(**kwargs):
        captured.update(kwargs)
        return "picked.xlsx"

    make_template._ask_save_path(ask_func=fake_ask)

    assert captured["initialfile"] == "업로드목록.xlsx"
    assert captured["defaultextension"] == ".xlsx"


def test_main_reports_error_when_create_template_fails(monkeypatch, tmp_path):
    notify_calls = []
    monkeypatch.setattr(make_template, "_notify", lambda title, message, error=False: notify_calls.append((title, message, error)))
    monkeypatch.setattr(make_template, "_ask_save_path", lambda: str(tmp_path / "template.xlsx"))

    def broken_create_template(path):
        raise PermissionError("파일이 열려 있습니다")

    monkeypatch.setattr(make_template.template_generator, "create_template", broken_create_template)

    import tkinter as tk
    from unittest.mock import MagicMock
    monkeypatch.setattr(tk, "Tk", lambda: MagicMock())

    make_template.main()

    assert len(notify_calls) == 1
    title, message, error = notify_calls[0]
    assert error is True
    assert "파일이 열려 있습니다" in message
