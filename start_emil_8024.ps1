# Inicia EMIL en puerto 8024
$ErrorActionPreference = "Stop"

$base = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $base

python manage.py runserver 0.0.0.0:8024
