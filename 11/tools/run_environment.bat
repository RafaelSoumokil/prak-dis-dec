@echo off
title Modul11 - Lingkungan
echo ============================================================
echo  MODUL 11 - PERSIAPAN LINGKUNGAN PRAKTIKUM
echo ============================================================
echo.
echo [1] Sistem operasi
ver
echo.
echo [2] Python
python --version
echo.
echo [3] Git
"C:\Program Files\Git\cmd\git.exe" --version
echo.
echo [4] GitHub CLI
"C:\Users\Admin\AppData\Local\Microsoft\WinGet\Packages\GitHub.cli_Microsoft.Winget.Source_8wekyb3d8bbwe\bin\gh.exe" --version
echo.
echo [5] Visual Studio Code
code --version
echo.
echo [6] Library Python yang dipakai
python -c "import hashlib, time; print('hashlib dan time siap digunakan')"
echo.
echo [Selesai] Lingkungan siap.
