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
