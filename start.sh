#!/usr/bin/env bash
# Startet Backend (FastAPI, Port 8000) und Frontend (Vite, Port 5173).
# Beenden mit Strg+C.
set -e
cd "$(dirname "$0")"

# --- Backend vorbereiten ---
if [ ! -d .venv ]; then
  python3 -m venv .venv
fi
.venv/bin/pip install -q fastapi uvicorn

if [ ! -f data/vereinszeit.db ]; then
  mkdir -p data
  .venv/bin/python -m backend.init_db
fi

# --- Frontend vorbereiten ---
FRONTEND=frontend/LF12-Projekt-Sportverein
if [ ! -d "$FRONTEND/node_modules" ]; then
  (cd "$FRONTEND" && npm install)
fi

# Beim Beenden beide Prozesse stoppen
cleanup() {
  trap - INT TERM EXIT
  kill "$BACKEND_PID" "$FRONTEND_PID" 2>/dev/null || true
}
trap cleanup INT TERM EXIT

# --- Starten ---
.venv/bin/uvicorn backend.app:app --reload &
BACKEND_PID=$!

(cd "$FRONTEND" && exec npm run dev) &
FRONTEND_PID=$!

echo "Backend:  http://127.0.0.1:8000  (Docs: /docs)"
echo "Frontend: http://localhost:5173"

wait
