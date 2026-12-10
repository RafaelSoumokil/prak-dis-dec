import ctypes
import sys
from ctypes import wintypes

title_like = sys.argv[1]
user32 = ctypes.windll.user32
EnumWindows = user32.EnumWindows
GetWindowTextW = user32.GetWindowTextW
GetWindowTextLengthW = user32.GetWindowTextLengthW
IsWindowVisible = user32.IsWindowVisible
PostMessageW = user32.PostMessageW

found = []


@ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)
def callback(hwnd, lparam):
    if IsWindowVisible(hwnd):
        length = GetWindowTextLengthW(hwnd)
        if length:
            buf = ctypes.create_unicode_buffer(length + 1)
            GetWindowTextW(hwnd, buf, length + 1)
            if title_like.lower() in buf.value.lower():
                found.append((hwnd, buf.value))
    return True


EnumWindows(callback, 0)
for hwnd, title in found:
    print(f"Menutup hwnd={hwnd} title='{title}'")
    PostMessageW(hwnd, 0x0010, 0, 0)  # WM_CLOSE
if not found:
    print("Tidak ada window yang cocok.")
