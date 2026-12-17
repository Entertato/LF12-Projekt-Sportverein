import sqlite3
from backend.db import get_connection


def _open_conn() -> sqlite3.Connection:
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def get_alle_sportler() -> list[dict]:
    conn = _open_conn()
    try:
        rows = conn.execute(
            "SELECT sportler_id, vorname, nachname, geburtsdatum "
            "FROM sportler ORDER BY sportler_id"
        ).fetchall()
    finally:
        conn.close()
    return [dict(row) for row in rows]


def get_sportler_by_id(sportler_id: int) -> dict | None:
    conn = _open_conn()
    try:
        row = conn.execute(
            "SELECT sportler_id, vorname, nachname, geburtsdatum, "
            "eintrittsdatum, austrittsdatum "
            "FROM sportler WHERE sportler_id = ?",
            (sportler_id,),
        ).fetchone()
    finally:
        conn.close()
    return dict(row) if row is not None else None


def get_alle_disziplinen() -> list[dict]:
    conn = _open_conn()
    try:
        rows = conn.execute(
            "SELECT disziplin_id, bezeichnung, sportart, zeiteinheit, wertungsrichtung "
            "FROM disziplin ORDER BY disziplin_id"
        ).fetchall()
    finally:
        conn.close()
    return [dict(row) for row in rows]


def get_disziplin_by_id(disziplin_id: int) -> dict | None:
    conn = _open_conn()
    try:
        row = conn.execute(
            "SELECT disziplin_id, bezeichnung, sportart, zeiteinheit, wertungsrichtung "
            "FROM disziplin WHERE disziplin_id = ?",
            (disziplin_id,),
        ).fetchone()
    finally:
        conn.close()
    return dict(row) if row is not None else None


def get_zeiten_by_sportler(sportler_id: int) -> list[dict]:
    conn = _open_conn()
    try:
        rows = conn.execute(
            "SELECT trainingszeit_id, disziplin_id, datum, zeit_ms, notiz "
            "FROM trainingszeit WHERE sportler_id = ? "
            "ORDER BY datum ASC, trainingszeit_id ASC",
            (sportler_id,),
        ).fetchall()
    finally:
        conn.close()
    return [dict(row) for row in rows]


def create_sportler(
    vorname: str,
    nachname: str,
    geburtsdatum: str,
    eintrittsdatum: str,
) -> dict:
    conn = _open_conn()
    try:
        cursor = conn.execute(
            "INSERT INTO sportler (vorname, nachname, geburtsdatum, eintrittsdatum, austrittsdatum) "
            "VALUES (?, ?, ?, ?, NULL)",
            (vorname, nachname, geburtsdatum, eintrittsdatum),
        )
        conn.commit()
        neue_id = cursor.lastrowid
        row = conn.execute(
            "SELECT sportler_id, vorname, nachname, geburtsdatum, "
            "eintrittsdatum, austrittsdatum "
            "FROM sportler WHERE sportler_id = ?",
            (neue_id,),
        ).fetchone()
    finally:
        conn.close()
    return dict(row)


def update_austrittsdatum(sportler_id: int, austrittsdatum: str) -> dict | None:
    conn = _open_conn()
    try:
        cursor = conn.execute(
            "UPDATE sportler SET austrittsdatum = ? WHERE sportler_id = ?",
            (austrittsdatum, sportler_id),
        )
        conn.commit()
        if cursor.rowcount == 0:
            return None
        row = conn.execute(
            "SELECT sportler_id, vorname, nachname, geburtsdatum, "
            "eintrittsdatum, austrittsdatum "
            "FROM sportler WHERE sportler_id = ?",
            (sportler_id,),
        ).fetchone()
    finally:
        conn.close()
    return dict(row)


def delete_sportler(sportler_id: int) -> bool:
    conn = _open_conn()
    try:
        # Zugehörige Zeiten zuerst entfernen, falls kein ON DELETE CASCADE gesetzt ist
        conn.execute("DELETE FROM trainingszeit WHERE sportler_id = ?", (sportler_id,))
        cursor = conn.execute(
            "DELETE FROM sportler WHERE sportler_id = ?",
            (sportler_id,),
        )
        conn.commit()
        return cursor.rowcount > 0
    finally:
        conn.close()


def create_trainingszeit(
    sportler_id: int,
    disziplin_id: int,
    zeit_ms: int,
    datum: str,
    notiz: str | None,
) -> dict:
    conn = _open_conn()
    try:
        cursor = conn.execute(
            "INSERT INTO trainingszeit (sportler_id, disziplin_id, zeit_ms, datum, notiz) "
            "VALUES (?, ?, ?, ?, ?)",
            (sportler_id, disziplin_id, zeit_ms, datum, notiz),
        )
        conn.commit()
        neue_id = cursor.lastrowid
        row = conn.execute(
            "SELECT trainingszeit_id, sportler_id, disziplin_id, zeit_ms, datum, notiz "
            "FROM trainingszeit WHERE trainingszeit_id = ?",
            (neue_id,),
        ).fetchone()
    finally:
        conn.close()
    return dict(row)