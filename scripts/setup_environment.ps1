# Recreate the pinned Windows GPU environment without changing system Python.
# Does not download research models or datasets.
$ErrorActionPreference = 'Stop'
$researchRoot = Split-Path -Parent $PSScriptRoot
$uvExe = Join-Path $researchRoot '.tools\uv\uv.exe'
$bootstrapDir = Join-Path $researchRoot 'tmp\environment-bootstrap'
$uvVersion = '0.12.10'
$pythonVersion = '3.12.14'
$uvWheelUrl = 'https://files.pythonhosted.org/packages/a6/88/e980985d93283c546374b6b9dfa486a28091c4c056226711e31bb0f722d1/uv-0.12.10-py3-none-win_amd64.whl'
$uvWheelHash = '2ad71395c31b5db20c56327f62ee0299f75833308d4413284aba87324d092afa'

if (-not [Environment]::Is64BitProcess -or [Environment]::OSVersion.Platform -ne 'Win32NT') {
    throw 'This environment is pinned for Windows x64.'
}
if (-not (Test-Path -LiteralPath $uvExe)) {
    New-Item -ItemType Directory -Path $bootstrapDir,(Split-Path -Parent $uvExe) -Force | Out-Null
    $wheelPath = Join-Path $bootstrapDir 'uv-0.12.10-py3-none-win_amd64.whl'
    Invoke-WebRequest -Uri $uvWheelUrl -OutFile $wheelPath -UseBasicParsing
    if ((Get-FileHash -LiteralPath $wheelPath -Algorithm SHA256).Hash.ToLowerInvariant() -ne $uvWheelHash) {
        throw 'Downloaded uv wheel does not match the recorded SHA256.'
    }
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $archive = [System.IO.Compression.ZipFile]::OpenRead($wheelPath)
    try {
        $entries = @($archive.Entries | Where-Object { $_.FullName -match '(^|/)uv\.exe$' })
        if ($entries.Count -ne 1) { throw 'Unexpected uv wheel contents.' }
        [System.IO.Compression.ZipFileExtensions]::ExtractToFile($entries[0], $uvExe, $false)
    } finally { $archive.Dispose() }
}
$installedUvVersion = & $uvExe --version
if ($LASTEXITCODE -ne 0 -or $installedUvVersion -notmatch '^uv 0\.12\.10(?:\s|$)') {
    throw "Expected uv $uvVersion; found $installedUvVersion."
}

# These variables apply only to this process; no system PATH or registry changes.
$variableNames = @('UV_PYTHON_INSTALL_DIR', 'UV_PYTHON_BIN_DIR', 'UV_CACHE_DIR', 'UV_NO_PROGRESS')
$originalValues = @{}
foreach ($variableName in $variableNames) {
    $originalValues[$variableName] = [Environment]::GetEnvironmentVariable($variableName, 'Process')
}
try {
    $env:UV_PYTHON_INSTALL_DIR = Join-Path $researchRoot '.python'
    $env:UV_PYTHON_BIN_DIR = Join-Path $researchRoot '.tools\python-bin'
    $env:UV_CACHE_DIR = Join-Path $researchRoot 'tmp\uv-cache'
    $env:UV_NO_PROGRESS = '1'
    & $uvExe python install $pythonVersion --no-bin
    if ($LASTEXITCODE -ne 0) { throw 'Managed Python installation failed.' }
    & $uvExe sync --project $researchRoot --locked --no-dev --managed-python --python $pythonVersion
    if ($LASTEXITCODE -ne 0) { throw 'Locked dependency installation failed.' }
    & $uvExe pip check --python (Join-Path $researchRoot '.venv\Scripts\python.exe')
    if ($LASTEXITCODE -ne 0) { throw 'Installed dependency compatibility check failed.' }
    Write-Output 'Environment installed. Run scripts/check_environment.py to verify CUDA and NF4.'
} finally {
    foreach ($variableName in $variableNames) {
        [Environment]::SetEnvironmentVariable($variableName, $originalValues[$variableName], 'Process')
    }
}
