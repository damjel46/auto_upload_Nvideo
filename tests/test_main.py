import pathlib
import sys

import main


def test_app_dir_uses_file_parent_when_not_frozen(monkeypatch):
    monkeypatch.setattr(sys, "frozen", False, raising=False)

    result = main._app_dir()

    assert result == pathlib.Path(main.__file__).parent


def test_app_dir_uses_executable_parent_when_frozen(monkeypatch, tmp_path):
    fake_exe = tmp_path / "네이버TV업로드.exe"
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "executable", str(fake_exe))

    result = main._app_dir()

    assert result == tmp_path


def test_resolve_excel_path_returns_cli_arg_when_given():
    result = main._resolve_excel_path(
        "이미지지정.xlsx", ask_func=lambda **kwargs: "should_not_be_called.xlsx"
    )

    assert result == "이미지지정.xlsx"


def test_resolve_excel_path_uses_dialog_when_no_cli_arg():
    result = main._resolve_excel_path(None, ask_func=lambda **kwargs: "picked.xlsx")

    assert result == "picked.xlsx"


def test_resolve_excel_path_returns_none_when_dialog_cancelled():
    result = main._resolve_excel_path(None, ask_func=lambda **kwargs: "")

    assert result is None


def test_resolve_profile_dir_returns_cli_arg_when_given(monkeypatch, tmp_path):
    monkeypatch.setattr(main, "_app_dir", lambda: tmp_path)

    result = main._resolve_profile_dir("D:\\custom\\profile")

    assert result == "D:\\custom\\profile"


def test_resolve_profile_dir_reads_config_file_when_no_cli_arg(monkeypatch, tmp_path):
    monkeypatch.setattr(main, "_app_dir", lambda: tmp_path)
    (tmp_path / main.PROFILE_CONFIG_FILENAME).write_text(
        "C:\\Users\\test\\Chrome\\User Data\n", encoding="utf-8"
    )

    result = main._resolve_profile_dir(None)

    assert result == "C:\\Users\\test\\Chrome\\User Data"


def test_resolve_profile_dir_uses_default_when_no_cli_arg_and_no_config(monkeypatch, tmp_path):
    monkeypatch.setattr(main, "_app_dir", lambda: tmp_path)

    result = main._resolve_profile_dir(None)

    assert result == str(tmp_path / "chrome_profile")


def test_main_notifies_when_no_excel_path_selected(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["main.py"])
    monkeypatch.setattr(main, "_resolve_excel_path", lambda cli_arg, ask_func=None: None)

    notify_calls = []
    monkeypatch.setattr(main, "_notify", lambda title, message, error=False: notify_calls.append((title, message, error)))

    main.main()

    assert notify_calls == [("알림", "파일을 선택하지 않아 종료합니다.", False)]
