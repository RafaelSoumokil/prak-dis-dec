param(
    [Parameter(Mandatory=$true)][string]$TitleLike,
    [Parameter(Mandatory=$true)][string]$OutFile,
    [int]$Width = 1200,
    [int]$Height = 720
)

Add-Type -AssemblyName System.Drawing

$sig = @'
using System;
using System.Runtime.InteropServices;
public class Win32Capture {
    [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
    [DllImport("user32.dll")] public static extern bool MoveWindow(IntPtr hWnd, int X, int Y, int nWidth, int nHeight, bool bRepaint);
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
    [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr hWnd, IntPtr hdcBlt, uint nFlags);
    [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
}
'@
if (-not ("Win32Capture" -as [type])) { Add-Type -TypeDefinition $sig }

$proc = Get-Process | Where-Object {
    $_.MainWindowHandle -ne 0 -and $_.MainWindowTitle -like "*$TitleLike*"
} | Sort-Object StartTime -Descending | Select-Object -First 1

if (-not $proc) {
    Write-Error "Jendela dengan judul mengandung '$TitleLike' tidak ditemukan."
    exit 1
}

$h = $proc.MainWindowHandle
[Win32Capture]::ShowWindow($h, 9) | Out-Null   # SW_RESTORE
[Win32Capture]::MoveWindow($h, 20, 20, $Width, $Height, $true) | Out-Null
Start-Sleep -Milliseconds 700
[Win32Capture]::SetForegroundWindow($h) | Out-Null
Start-Sleep -Milliseconds 700

$rect = New-Object Win32Capture+RECT
[Win32Capture]::GetWindowRect($h, [ref]$rect) | Out-Null
$w = $rect.Right - $rect.Left
$hh = $rect.Bottom - $rect.Top
if ($w -le 0 -or $hh -le 0) { Write-Error "Ukuran jendela tidak valid."; exit 1 }

$bmp = New-Object System.Drawing.Bitmap $w, $hh
$g = [System.Drawing.Graphics]::FromImage($bmp)
$hdc = $g.GetHdc()
$ok = [Win32Capture]::PrintWindow($h, $hdc, 2)   # PW_RENDERFULLCONTENT
$g.ReleaseHdc($hdc)
$g.Dispose()

$dir = Split-Path -Parent $OutFile
if ($dir -and -not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
$bmp.Save($OutFile, [System.Drawing.Imaging.ImageFormat]::Png)
$bmp.Dispose()

Write-Output "OK: $OutFile ($w x $hh) | window='$($proc.MainWindowTitle)' | printwindow=$ok"
