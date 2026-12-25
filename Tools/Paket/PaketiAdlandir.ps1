# Unreal'in "Windows" adiyla cikardigi paketi "Toygard" yapar ve klasore oyunun simgesini koyar.
# Paketleme bitince PaketiAdlandir.bat'a cift tiklanir. Yer verilmezse son secilen paket klasoru kullanilir.
param([string]$Yer)
$ErrorActionPreference = 'Stop'
$proje = Split-Path (Split-Path $PSScriptRoot)
if (-not $Yer) {
    $ayar = Join-Path $proje 'Saved\Config\WindowsEditor\Game.ini'
    $bulunan = Select-String -Path $ayar -Pattern 'StagingDirectory=\(Path="([^"]+)"' | Select-Object -First 1
    if (-not $bulunan) { Write-Host 'Son paket klasoru bulunamadi.'; exit 1 }
    $Yer = $bulunan.Matches[0].Groups[1].Value
}
$paket = Join-Path $Yer 'Windows'
# Yalnizca gercekten Toygard paketi olan klasore dokun
if (-not (Test-Path (Join-Path $paket 'Toygard.exe')) -or -not (Test-Path (Join-Path $paket 'Toygard\Content'))) {
    Write-Host "Burada Toygard paketi yok: $paket"; exit 1
}
$ad = 'Toygard'
if (Test-Path (Join-Path $Yer $ad)) { $ad = 'Toygard_' + (Get-Date -Format 'yyyy-MM-dd_HH-mm-ss') }  # eski paketi ezme
Rename-Item -LiteralPath $paket -NewName $ad
$yeni = Join-Path $Yer $ad
Copy-Item -LiteralPath (Join-Path $proje 'Build\Windows\Application.ico') -Destination (Join-Path $yeni 'Toygard.ico')
$ini = Join-Path $yeni 'desktop.ini'
Set-Content -LiteralPath $ini -Encoding Unicode -Value "[.ShellClassInfo]`r`nIconResource=Toygard.ico,0"
(Get-Item -LiteralPath $ini -Force).Attributes = 'Hidden,System'
(Get-Item -LiteralPath (Join-Path $yeni 'Toygard.ico')).Attributes = 'Hidden'
$klasor = Get-Item -LiteralPath $yeni
$klasor.Attributes = $klasor.Attributes -bor [IO.FileAttributes]::ReadOnly   # Windows klasor simgesini bununla okur
Write-Host "Hazir: $yeni"
