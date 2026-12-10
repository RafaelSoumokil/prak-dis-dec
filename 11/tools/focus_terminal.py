import ctypes
import sys
import time
from ctypes import wintypes

import pyautogui

title_like = sys.argv[1]
zoom_out = int(sys.argv[2]) if len(sys.argv) > 2 else 0
scroll_top = (len(sys.argv) > 3 and sys.argv[3] == "top")

user32 = ctypes.windll.user32
EnumWindows = user32.EnumWindows
GetWindowTextW = user32.GetWindowTextW
GetWindowTextLengthW = user32.GetWindowTextLengthW
IsWindowVisible = user32.IsWindowVisible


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


found = []
EnumWindows(callback, 0)
print("Window ditemukan:", found)
if not found:
    sys.exit(1)

hwnd = found[0][0]
user32.ShowWindow(hwnd, 9)  # SW_RESTORE
user32.SetForegroundWindow(hwnd)
time.sleep(0.8)

for _ in range(zoom_out):
    pyautogui.hotkey("ctrl", "-")
    time.sleep(0.25)

if scroll_top:
    pyautogui.hotkey("ctrl", "home")
    time.sleep(0.8)

print("OK fokus:", found[0][1], "| zoom_out:", zoom_out, "| scroll_top:", scroll_top)
