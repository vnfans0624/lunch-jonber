# 점심까지 존버: Claude 없이 실행하는 Windows 위젯
# index.html(같은 폴더 또는 exe 안에 묶인 것)을 테두리 없는 창에 띄운다.
import os
import subprocess
import sys

import webview

TITLE = "점심까지 존버"
W, H = 364, 168  # 웹 화면 520x240을 0.7배로 줄인 크기
MVP_URL = "https://piggyrun-mvp.vercel.app/"


def base_dir():
    return getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))


# 윈도 기본 알림(토스트). 문구는 환경변수로 넘겨 명령줄에 섞이지 않게 한다.
TOAST_PS = r"""
$null=[Windows.UI.Notifications.ToastNotificationManager,Windows.UI.Notifications,ContentType=WindowsRuntime]
$t=[Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02)
$n=$t.GetElementsByTagName('text')
$null=$n.Item(0).AppendChild($t.CreateTextNode($env:JONBER_TITLE))
$null=$n.Item(1).AppendChild($t.CreateTextNode($env:JONBER_MSG))
$id='{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}\WindowsPowerShell\v1.0\powershell.exe'
[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier($id).Show([Windows.UI.Notifications.ToastNotification]::new($t))
"""


class Api:
    def __init__(self):
        self._window = None

    def minimize(self):
        self._window.minimize()

    def quit(self):
        self._window.destroy()

    def toggle_top(self):
        self._window.on_top = not self._window.on_top
        return self._window.on_top

    def notify(self, msg):
        env = dict(os.environ, JONBER_TITLE=TITLE, JONBER_MSG=str(msg)[:200])
        subprocess.Popen(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", TOAST_PS],
            env=env,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        return True

    def open_url(self, url):
        # 로고 링크는 위젯 창이 아니라 기본 브라우저에서 연다. 돼지런 MVP 주소만 연다.
        if str(url).startswith(MVP_URL):
            import webbrowser
            webbrowser.open(MVP_URL)
        return True

    def fit(self, h=0):
        # 설정 화면을 열면 내용 높이만큼 창을 늘리고, 닫으면 원래 높이로 돌린다.
        resize(int(h) if h else H)
        return True


def _hwnd():
    import ctypes
    return ctypes.windll.user32.FindWindowW(None, TITLE)


def resize(h):
    try:
        import ctypes
        u = ctypes.windll.user32
        hwnd = _hwnd()
        if not hwnd:
            return
        k = u.GetDpiForWindow(hwnd) / 96
        u.SetWindowPos(hwnd, 0, 0, 0, round(W * k), round(max(H, min(h, 420)) * k), 0x0002 | 0x0004 | 0x0010)  # NOMOVE|NOZORDER|NOACTIVATE
    except Exception:
        pass


def place():
    # 화면 배율과 상관없이 위젯을 W x H(배율 반영)로 맞추고 작업 영역 오른쪽 위에 둔다.
    try:
        import ctypes
        from ctypes import wintypes
        u = ctypes.windll.user32
        hwnd = _hwnd()
        if not hwnd:
            return
        k = u.GetDpiForWindow(hwnd) / 96
        w, h, m = round(W * k), round(H * k), round(24 * k)
        wa = wintypes.RECT()
        u.SystemParametersInfoW(0x0030, 0, ctypes.byref(wa), 0)  # SPI_GETWORKAREA
        u.SetWindowPos(hwnd, 0, wa.right - w - m, wa.top + m, w, h, 0x0004 | 0x0010)  # NOZORDER|NOACTIVATE
    except Exception:
        pass


def place_later():
    # pywebview가 뜬 직후 창 위치를 한 번 더 바꾸므로 잠시 뒤에도 다시 맞춘다.
    import threading
    import time

    def run():
        for wait in (0.3, 1.0, 2.5):
            time.sleep(wait)
            place()

    threading.Thread(target=run, daemon=True).start()


def main():
    api = Api()
    api._window = webview.create_window(
        TITLE,
        url=os.path.join(base_dir(), "index.html"),
        js_api=api,
        width=W,
        height=H,
        frameless=True,
        easy_drag=False,
        on_top=True,
        resizable=False,
        background_color="#FFF5F8",
    )
    store = os.path.join(os.environ.get("APPDATA", os.path.expanduser("~")), "LunchJonber")
    os.makedirs(store, exist_ok=True)
    api._window.events.shown += place_later
    webview.start(private_mode=False, storage_path=store)


if __name__ == "__main__":
    main()
