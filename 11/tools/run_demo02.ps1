$Host.UI.RawUI.WindowTitle = "Modul11 - Uji Integritas"
Set-Location "C:\KULIAH\Modul11_Blockchain\src"
Clear-Host
python blockchain_demo_02_integrity.py
$Host.UI.RawUI.WindowTitle = "Modul11 - Uji Integritas"
Write-Host ""
Write-Host "Selesai. Tekan tombol X untuk menutup jendela ini." -ForegroundColor Yellow
