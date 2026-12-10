import ctypes
import sys
import time
from ctypes import wintypes

from PIL import Image

title_like = sys.argv[1]
out_file = sys.argv[2]
width = int(sys.argv[3]) if len(sys.argv) > 3 else 1240
height = int(sys.argv[4]) if len(sys.argv) > 4 else 700

user32 = ctypes.windll.user32
gdi32 = ctypes.windll.gdi32
EnumWindows = user32.EnumWindows
GetWindowTextW = user32.GetWindowTextW
GetWindowTextLengthW = user32.GetWindowTextLengthW
IsWindowVisible = user32.IsWindowVisible
SetForegroundWindow = user32.SetForegroundWindow
ShowWindow = user32.ShowWindow
MoveWindow = user32.MoveWindow
GetWindowRect = user32.GetWindowRect
PrintWindow = user32.PrintWindow
GetWindowDC = user32.GetWindowDC
CreateCompatibleDC = gdi32.CreateCompatibleDC
CreateCompatibleBitmap = gdi32.CreateCompatibleBitmap
SelectObject = gdi32.SelectObject
GetDIBits = gdi32.GetDIBits
DeleteObject = gdi32.DeleteObject
DeleteDC = gdi32.DeleteDC
ReleaseDC = user32.ReleaseDC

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
if not found:
    print("Window tidak ditemukan:", title_like)
    sys.exit(1)

hwnd, title = found[0]
ShowWindow(hwnd, 9)
MoveWindow(hwnd, 10, 10, width, height, True)
time.sleep(0.7)
SetForegroundWindow(hwnd)
time.sleep(0.7)


class RECT(ctypes.Structure):
    _fields_ = [("left", wintypes.LONG), ("top", wintypes.LONG),
                ("right", wintypes.LONG), ("bottom", wintypes.LONG)]


rect = RECT()
GetWindowRect(hwnd, ctypes.byref(rect))
w = rect.right - rect.left
h = rect.bottom - rect.top
if w <= 0 or h <= 0:
    print("Ukuran window tidak valid")
    sys.exit(1)

hwnd_dc = GetWindowDC(hwnd)
mfc_dc = CreateCompatibleDC(hwnd_dc)
save_bitmap = CreateCompatibleBitmap(hwnd_dc, w, h)
SelectObject(mfc_dc, save_bitmap)
result = PrintWindow(hwnd, mfc_dc, 2)


class BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [
        ("biSize", wintypes.DWORD),
        ("biWidth", wintypes.LONG),
        ("biHeight", wintypes.LONG),
        ("biPlanes", wintypes.WORD),
        ("biBitCount", wintypes.WORD),
        ("biCompression", wintypes.DWORD),
        ("biSizeImage", wintypes.DWORD),
        ("biXPelsPerMeter", wintypes.LONG),
        ("biYPelsPerMeter", wintypes.LONG),
        ("biClrUsed", wintypes.DWORD),
        ("biClrImportant", wintypes.DWORD),
    ]


bmi = BITMAPINFOHEADER()
bmi.biSize = ctypes.sizeof(BITMAPINFOHEADER)
bmi.biWidth = w
bmi.biHeight = -h  # top-down
bmi.biPlanes = 1
bmi.biBitCount = 32
bmi.biCompression = 0

buf = ctypes.create_string_buffer(w * h * 4)
got = GetDIBits(mfc_dc, save_bitmap, 0, h, buf, ctypes.byref(bmi), 0)
img = Image.frombuffer("RGBA", (w, h), buf, "raw", "BGRA", 0, 1).convert("RGB")
img.save(out_file)

DeleteObject(save_bitmap)
DeleteDC(mfc_dc)
ReleaseDC(hwnd, hwnd_dc)
print(f"OK: {out_file} ({w}x{h}) | window='{title}' | hwnd={hwnd} | printwindow={result} | getdibits={got}")
