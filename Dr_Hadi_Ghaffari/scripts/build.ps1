<#
.SYNOPSIS
    Builds and validates the Medical Virology Portal (SVGs, A4 Mindmaps, and integrity checks).
#>
param(
    [switch]$Serve,
    [int]$Port = 8000
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Push-Location $Root

try {
    Write-Host "[1/3] Repairing & validating supplemental SVGs..." -ForegroundColor Green
    python python/fix_svgs.py

    Write-Host "[2/3] Generating 16 session mindmaps (PNG, PDF A4 Landscape, Word A4 Landscape)..." -ForegroundColor Green
    python python/generate_mindmaps.py

    if ($Serve) {
        Write-Host "[3/3] Starting Python backend on http://127.0.0.1:$Port ..." -ForegroundColor Cyan
        python python/server.py $Port
    } else {
        Write-Host "[3/3] Build complete! Run with -Serve to launch locally." -ForegroundColor Cyan
    }
} finally {
    Pop-Location
}
