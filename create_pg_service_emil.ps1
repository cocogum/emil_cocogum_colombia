param(
    [string]$ServiceName = "postgresql-emil-5544",
    [int]$Port = 5544,
    [string]$DataDir = "$env:LOCALAPPDATA\cocogum\postgres\emil_5544",
    [string]$PgBin = ""
)

$ErrorActionPreference = "Stop"

function Resolve-PgBin {
    param([string]$Preferred)

    if ($Preferred -and (Test-Path $Preferred)) {
        return $Preferred
    }

    $candidates = @(
        "C:\\Program Files\\PostgreSQL\\17\\bin",
        "C:\\Program Files\\PostgreSQL\\16\\bin",
        "C:\\Program Files\\PostgreSQL\\15\\bin"
    )

    foreach ($c in $candidates) {
        if (Test-Path (Join-Path $c "pg_ctl.exe")) {
            return $c
        }
    }

    $cmd = Get-Command pg_ctl.exe -ErrorAction SilentlyContinue
    if ($cmd) {
        return Split-Path $cmd.Source -Parent
    }

    throw "No se encontró pg_ctl.exe. Instala PostgreSQL 17 y agrega bin a PATH."
}

function Set-ConfigValue {
    param(
        [string]$FilePath,
        [string]$Key,
        [string]$Value
    )

    $lines = Get-Content $FilePath
    $pattern = "^\s*#?\s*${Key}\s*="
    if ($lines -match $pattern) {
        $lines = $lines -replace $pattern, "${Key} = ${Value}"
    } else {
        $lines += "${Key} = ${Value}"
    }
    Set-Content -Path $FilePath -Value $lines
}

$pgBinPath = Resolve-PgBin -Preferred $PgBin
$pgCtl = Join-Path $pgBinPath "pg_ctl.exe"
$initdb = Join-Path $pgBinPath "initdb.exe"

if (-not (Test-Path $DataDir)) {
    New-Item -ItemType Directory -Path $DataDir | Out-Null
}

if (-not (Test-Path (Join-Path $DataDir "PG_VERSION"))) {
    Write-Host "Inicializando cluster PostgreSQL en: $DataDir"
    $secure = Read-Host -AsSecureString "Password para superusuario 'postgres' (nuevo cluster)"
    $bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure)
    $plain = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($bstr)

    $pwFile = [System.IO.Path]::GetTempFileName()
    Set-Content -Path $pwFile -Value $plain

    try {
        & $initdb -D $DataDir -U postgres --auth=md5 --pwfile $pwFile --encoding=UTF8 | Out-Host
    } finally {
        Remove-Item -Force $pwFile -ErrorAction SilentlyContinue
        [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr)
    }
}

$conf = Join-Path $DataDir "postgresql.conf"
$hba = Join-Path $DataDir "pg_hba.conf"

Set-ConfigValue -FilePath $conf -Key "port" -Value $Port
Set-ConfigValue -FilePath $conf -Key "listen_addresses" -Value "'127.0.0.1'"

$hbaLines = Get-Content $hba
if (-not ($hbaLines -match "127.0.0.1/32")) {
    Add-Content -Path $hba -Value "host all all 127.0.0.1/32 md5"
}

Write-Host "Registrando servicio: $ServiceName"
& $pgCtl register -N $ServiceName -D $DataDir -S auto | Out-Host

Write-Host "Iniciando servicio: $ServiceName"
& $pgCtl start -N $ServiceName | Out-Host

Write-Host "Listo. PostgreSQL EMIL en 127.0.0.1:$Port"
Write-Host "DATABASE_URL sugerida: postgres://postgres:TU_PASSWORD@127.0.0.1:$Port/emil"
