# naver_tv_uploader/gui_notify.py
"""main.py와 make_template.py가 공유하는 알림 헬퍼.

콘솔 출력과 함께 가능하면 tkinter 팝업으로도 알린다 (더블클릭 실행 시
콘솔이 안 보이는 환경을 고려한 이중 안내). 팝업 자체가 실패해도 이 함수는
예외를 던지지 않지만, 진단을 위해 실패 사유를 stderr에 남긴다.
"""
import sys


def notify(title: str, message: str, error: bool = False) -> None:
    print(message)
    try:
        import tkinter as tk
        from tkinter import messagebox

        root = tk.Tk()
        root.withdraw()
        if error:
            messagebox.showerror(title, message)
        else:
            messagebox.showinfo(title, message)
        root.destroy()
    except Exception as exc:
        print(f"(팝업창 표시 실패, 무시하고 진행: {exc})", file=sys.stderr)
