# Startet Backend (FastAPI, Port 8000) und Frontend (Vite, Port 5173).
# Beenden mit Strg+C (stoppt beide Prozesse).
# Falls Skripte blockiert sind: powershell -ExecutionPolicy Bypass -File .\start.ps1
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

# --- Backend vorbereiten ---
if (-not (Test-Path ".venv")) {
    python -m venv .venv
}
& .venv\Scripts\python.exe -m pip install -q fastapi uvicorn

if (-not (Test-Path "data\vereinszeit.db")) {
    New-Item -ItemType Directory -Force data | Out-Null
    & .venv\Scripts\python.exe -m backend.init_db
}

# --- Frontend vorbereiten ---
$frontend = Join-Path $PSScriptRoot "frontend\LF12-Projekt-Sportverein"
if (-not (Test-Path (Join-Path $frontend "node_modules"))) {
    Push-Location $frontend
    npm install
    Pop-Location
}

# --- Starten ---
$backend = Start-Process -PassThru -NoNewWindow -FilePath ".venv\Scripts\python.exe" `
    -ArgumentList "-m", "uvicorn", "backend.app:app", "--reload"
$front = Start-Process -PassThru -NoNewWindow -WorkingDirectory $frontend `
    -FilePath "cmd.exe" -ArgumentList "/c", "npm run dev"

Write-Host "Backend:  http://127.0.0.1:8000  (Docs: /docs)"
Write-Host "Frontend: http://localhost:5173"

try {
    Wait-Process -Id $backend.Id, $front.Id
}
finally {
    # taskkill /T beendet auch die Kindprozesse (uvicorn-Reloader, node)
    foreach ($p in $backend, $front) {
        if ($p -and -not $p.HasExited) { taskkill /PID $p.Id /T /F | Out-Null }
    }
}
