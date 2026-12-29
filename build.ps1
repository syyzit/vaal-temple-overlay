# Builds dist\VaalTempleOverlay-Setup.exe. Needs Python 3.10+ and Inno Setup 6.
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$version = [regex]::Match((Get-Content temple.py -Raw -Encoding utf8), "(?m)^VERSION = '([\d.]+)'").Groups[1].Value
python -m pip install -r requirements.txt pyinstaller
if ($LASTEXITCODE) { exit 1 }
python -m PyInstaller --noconfirm --onedir --windowed --name VaalTempleOverlay --icon icon.ico `
  --add-data "bridge.js;." --add-data "config.json;." --add-data "icon.ico;." --add-data "LICENSE;." --add-data "NOTICE.md;." --add-data "site;site" temple.py
if ($LASTEXITCODE) { exit 1 }
& "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe" "/DVersion=$version" installer.iss
exit $LASTEXITCODE
