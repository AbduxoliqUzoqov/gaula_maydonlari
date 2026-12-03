# Build the Windows application and installer. Python and Inno Setup are needed only on the build machine.
param([string]$PythonExe = "python", [string]$InnoCompiler = "")
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
if (-not (Test-Path -LiteralPath (Join-Path $PSScriptRoot '.builddeps\PyInstaller\__main__.py'))) {
  & $PythonExe -m pip install --target .builddeps pyinstaller==6.22.3
  if ($LASTEXITCODE -ne 0) { throw "PyInstaller could not be installed." }
}
$env:PYTHONPATH = (Join-Path $PSScriptRoot '.builddeps')
$iconPath = Join-Path $PSScriptRoot 'app.ico'
$guidePath = Join-Path $PSScriptRoot 'oquv_qollanma.md'
& $PythonExe -m PyInstaller --noconfirm --windowed --name GaluaLab --icon $iconPath --version-file (Join-Path $PSScriptRoot 'installer\version_info.txt') --add-data "${iconPath};." --add-data "${guidePath};." --workpath build\pyinstaller --specpath build --distpath dist (Join-Path $PSScriptRoot 'app.py')
if ($LASTEXITCODE -ne 0) { throw "Application build failed." }
if (-not $InnoCompiler) {
  $candidates = @((Join-Path $env:LOCALAPPDATA 'Programs\Inno Setup 7\ISCC.exe'), (Join-Path ${env:ProgramFiles(x86)} 'Inno Setup 6\ISCC.exe'), (Join-Path $env:ProgramFiles 'Inno Setup 7\ISCC.exe'))
  $InnoCompiler = $candidates | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
}
if (-not $InnoCompiler -or -not (Test-Path -LiteralPath $InnoCompiler)) { throw "Inno Setup compiler was not found. Install Inno Setup or pass -InnoCompiler." }
& $InnoCompiler /Qp installer\GaluaLab.iss
if ($LASTEXITCODE -ne 0) { throw "Installer build failed." }
Write-Host "Installer: $(Join-Path $PSScriptRoot 'setup\GaluaLab-Setup.exe')"
