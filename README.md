# LF12-Projekt Sportverein

## Voraussetzungen

- Python 3 (unter Debian/Ubuntu: `sudo apt install python3-full`)

## FastAPI installieren

Die Installation erfolgt in einer virtuellen Umgebung (unter Debian/Ubuntu ist
`pip install` systemweit durch PEP 668 gesperrt).

**Linux / macOS (bash):**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn
```

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install fastapi uvicorn
```

## Starten

Im Projektverzeichnis, bei aktivierter virtueller Umgebung:

```bash
uvicorn backend.app:app --reload
```

Die API läuft anschließend unter http://127.0.0.1:8000 (Dokumentation unter `/docs`).

## Häufige Fehler

| Meldung | Lösung |
| --- | --- |
| `Befehl 'python' wurde nicht gefunden` | Unter Linux `python3` verwenden |
| `.venvScriptsActivate.ps1: Befehl nicht gefunden` | Das ist der Windows-Befehl. Unter Linux `source .venv/bin/activate` |
| `externally-managed-environment` | Nicht systemweit installieren, sondern erst die virtuelle Umgebung anlegen und aktivieren |
| `Befehl 'uvicorn' wurde nicht gefunden` | Virtuelle Umgebung aktivieren (`source .venv/bin/activate`) und `pip install fastapi uvicorn` ausführen |



python -m pip install pytest httpx