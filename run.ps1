$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not $env:ALYN_ADMIN_USER) {
    $env:ALYN_ADMIN_USER = Read-Host "Choose an admin username"
}

if (-not $env:ALYN_ADMIN_PASSWORD) {
    $securePassword = Read-Host "Choose an admin password" -AsSecureString
    $passwordPointer = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($securePassword)
    try {
        $env:ALYN_ADMIN_PASSWORD = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($passwordPointer)
    }
    finally {
        [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($passwordPointer)
    }
}

python -c "import flask" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Error "Flask is not installed. Run: python -m pip install -r backend\requirements.txt"
}

python backend\app.py
