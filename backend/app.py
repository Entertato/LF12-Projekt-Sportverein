from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from backend.db import get_connection

app = FastAPI()

# Erlaubt dem Vue-Frontend (z. B. localhost:5173), Anfragen ans Backend zu schicken
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def formatiere_zeit(zeit_ms: int, einheit: str) -> str:
    if einheit == "ms":
        return f"{zeit_ms} ms"
    if einheit == "s":
        return f"{round(zeit_ms / 1000, 2):.2f}".replace(".", ",") + " s"
    # einheit == "min"
    hundertstel = round(zeit_ms / 10)
    minuten, rest = divmod(hundertstel, 6000)
    sekunden, h = divmod(rest, 100)
    return f"{minuten:02d}:{sekunden:02d},{h:02d}"


# 1. Alle Teilnehmer abrufen -> GET /api/sportler
@app.get("/api/sportler")
def get_sportler():
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT sportler_id, vorname, nachname, geburtsdatum "
            "FROM sportler ORDER BY sportler_id"
        ).fetchall()
    finally:
        conn.close()

    # FastAPI macht aus dieser Liste automatisch ein JSON-Array (200 OK)
    return [dict(row) for row in rows]


# 2. Details nach Klick -> GET /api/sportler/{sportler_id}
@app.get("/api/sportler/{sportler_id}")
def get_sportler_details(sportler_id: int):
    conn = get_connection()
    try:
        sportler = conn.execute(
            "SELECT sportler_id, vorname, nachname, geburtsdatum "
            "FROM sportler WHERE sportler_id = ?",
            (sportler_id,),
        ).fetchone()

        if sportler is None:
            return JSONResponse(
                status_code=404,
                content={
                    "error": "not_found",
                    "message": f"Sportler mit ID {sportler_id} wurde nicht gefunden.",
                },
            )

        disziplinen = conn.execute(
            "SELECT disziplin_id, bezeichnung, sportart, zeiteinheit, wertungsrichtung "
            "FROM disziplin ORDER BY disziplin_id"
        ).fetchall()

        zeiten = conn.execute(
            "SELECT trainingszeit_id, disziplin_id, datum, zeit_ms, notiz "
            "FROM trainingszeit WHERE sportler_id = ? "
            "ORDER BY datum ASC, trainingszeit_id ASC",
            (sportler_id,),
        ).fetchall()
    finally:
        conn.close()

    # Zeiten nach disziplin_id sortiert einsortieren (leere Liste [], falls keine vorhanden)
    zeiten_pro_disziplin = {d["disziplin_id"]: [] for d in disziplinen}
    einheit_pro_disziplin = {d["disziplin_id"]: d["zeiteinheit"] for d in disziplinen}

    for z in zeiten:
        d_id = z["disziplin_id"]
        zeiten_pro_disziplin[d_id].append({
            "trainingszeit_id": z["trainingszeit_id"],
            "datum": z["datum"],
            "zeit_ms": z["zeit_ms"],
            "zeit_formatiert": formatiere_zeit(z["zeit_ms"], einheit_pro_disziplin[d_id]),
            "notiz": z["notiz"],
        })

    # Alles zu einer verschachtelten Antwort zusammenbauen
    disziplinen_liste = []
    for d in disziplinen:
        eintrag = dict(d)
        eintrag["zeiten"] = zeiten_pro_disziplin[d["disziplin_id"]]
        disziplinen_liste.append(eintrag)

    ergebnis = dict(sportler)
    ergebnis["disziplinen"] = disziplinen_liste
    return ergebnis