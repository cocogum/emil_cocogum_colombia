# Configura base de datos PostgreSQL para EMIL (requiere psql en PATH)
$ErrorActionPreference = "Stop"

$PGHOST = $env:PGHOST
$PGPORT = $env:PGPORT
$PGUSER = $env:PGUSER

if (-not $PGHOST) { $PGHOST = "127.0.0.1" }
if (-not $PGPORT) { $PGPORT = "5544" }
if (-not $PGUSER) { $PGUSER = "postgres" }

$scriptPath = Join-Path $PSScriptRoot "setup_db_emil.sql"

Write-Host "Usando PGHOST=$PGHOST PGPORT=$PGPORT PGUSER=$PGUSER"
& psql -h $PGHOST -p $PGPORT -U $PGUSER -f $scriptPath
