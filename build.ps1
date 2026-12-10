
# YamaControl Windows Build Script

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$Version = "1.0.0"
$ReleaseName = "YamaControl-v$Version-Windows-x64-Portable"

Write-Host "Building YamaControl $Version" -ForegroundColor Cyan

# Run regression tests.
python -m unittest discover -s tests -v

if ($LASTEXITCODE -ne 0) {
    throw "Automated tests failed."
}

# Build standalone executable.
python -m PyInstaller `
    --name YamaControl `
    --onefile `
    --windowed `
    --clean `
    --noconfirm `
    --collect-all hid `
    --icon assets/YamaControl.ico `
    --version-file version_info.txt `
    launcher.py

if ($LASTEXITCODE -ne 0) {
    throw "Executable build failed."
}

# Create clean release directory.
$ReleaseDir = Join-Path $PSScriptRoot "release"
$PackageDir = Join-Path $ReleaseDir $ReleaseName

New-Item -ItemType Directory -Force $ReleaseDir | Out-Null

if (Test-Path $PackageDir) {
    Remove-Item $PackageDir -Recurse -Force
}

New-Item -ItemType Directory $PackageDir | Out-Null

# Copy public distribution files only.
Copy-Item ".\dist\YamaControl.exe" $PackageDir
Copy-Item ".\README.md" $PackageDir
Copy-Item ".\README.es.md" $PackageDir
Copy-Item ".\LICENSE" $PackageDir
Copy-Item ".\CHANGELOG.md" $PackageDir

# Include third-party license notices.
Copy-Item ".\licenses" $PackageDir -Recurse -Force

# Create portable release archive.
$ZipPath = Join-Path $ReleaseDir "$ReleaseName.zip"

Compress-Archive `
    -Path "$PackageDir\*" `
    -DestinationPath $ZipPath `
    -Force

# Generate SHA-256 checksum.
$Hash = Get-FileHash $ZipPath -Algorithm SHA256

"$($Hash.Hash)  $ReleaseName.zip" |
    Set-Content "$ZipPath.sha256"

Write-Host ""
Write-Host "Build complete!" -ForegroundColor Green
Write-Host "Package: $ZipPath"
Write-Host "SHA256: $($Hash.Hash)"