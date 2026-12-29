; Installs for the current user only, so Windows never asks for an administrator.
#ifndef Version
  #define Version "0.0.0"
#endif
[Setup]
AppId={{6E0B0C5B-3C0B-4D43-9B0E-7C1B6E0D5A21}
AppName=Vaal Temple Overlay
AppVersion={#Version}
AppPublisher=Vaal Temple Overlay contributors
DefaultDirName={localappdata}\Programs\Vaal Temple Overlay
PrivilegesRequired=lowest
DisableProgramGroupPage=yes
DisableDirPage=yes
LicenseFile=LICENSE
SetupIconFile=icon.ico
UninstallDisplayIcon={app}\VaalTempleOverlay.exe
UninstallDisplayName=Vaal Temple Overlay
OutputDir=dist
OutputBaseFilename=VaalTempleOverlay-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes
[Tasks]
Name: desktopicon; Description: "Create a desktop shortcut"
[Files]
Source: "dist\VaalTempleOverlay\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion
[Icons]
Name: "{autoprograms}\Vaal Temple Overlay"; Filename: "{app}\VaalTempleOverlay.exe"
Name: "{autodesktop}\Vaal Temple Overlay"; Filename: "{app}\VaalTempleOverlay.exe"; Tasks: desktopicon
[Run]
Filename: "{app}\VaalTempleOverlay.exe"; Description: "Start Vaal Temple Overlay"; Flags: nowait postinstall skipifsilent
[UninstallDelete]
Type: filesandordirs; Name: "{localappdata}\VaalTempleOverlay"
