"""더블클릭 진입점: 저장 위치를 물어보고 업로드목록.xlsx 템플릿을 생성한다."""
import template_generator


def _ask_save_path(ask_func=None) -> str | None:
    if ask_func is None:
        from tkinter import filedialog

        ask_func = filedialog.asksaveasfilename

    path = ask_func(
        title="템플릿을 저장할 위치를 선택하세요",
        defaultextension=".xlsx",
        initialfile="업로드목록.xlsx",
        filetypes=[("Excel files", "*.xlsx")],
    )
    return path or None


def main() -> None:
    import tkinter as tk
    from tkinter import messagebox

    root = tk.Tk()
    root.withdraw()

    path = _ask_save_path()
    if path:
        template_generator.create_template(path)
        messagebox.showinfo("템플릿 생성 완료", f"템플릿이 생성되었습니다:\n{path}")

    root.destroy()


if __name__ == "__main__":
    main()
