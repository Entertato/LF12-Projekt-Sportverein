import sqlite3
import pytest
from fastapi.testclient import TestClient

from backend import queries_temp
from backend.app import app
from backend.service import formatiere_zeit


@pytest.fixture()
def client(tmp_path, monkeypatch):
    db_pfad = tmp_path / "test_vereinszeit.db"

    def test_connection():
        conn = sqlite3.connect(db_pfad)
        conn.row_factory = sqlite3.Row
        return conn

    conn = test_connection()
    conn.executescript(
        """
        CREATE TABLE sportler (
            sportler_id INTEGER PRIMARY KEY AUTOINCREMENT,
            vorname TEXT NOT NULL,
            nachname TEXT NOT NULL,
            geburtsdatum TEXT NOT NULL,
            eintrittsdatum TEXT NOT NULL,
            austrittsdatum TEXT
        );

        CREATE TABLE disziplin (
            disziplin_id INTEGER PRIMARY KEY AUTOINCREMENT,
            bezeichnung TEXT NOT NULL,
            sportart TEXT NOT NULL,
            zeiteinheit TEXT NOT NULL,
            wertungsrichtung TEXT NOT NULL
        );

        CREATE TABLE trainingszeit (
            trainingszeit_id INTEGER PRIMARY KEY AUTOINCREMENT,
            sportler_id INTEGER NOT NULL,
            disziplin_id INTEGER NOT NULL,
            datum TEXT NOT NULL,
            zeit_ms INTEGER NOT NULL,
            notiz TEXT,
            FOREIGN KEY (sportler_id) REFERENCES sportler(sportler_id),
            FOREIGN KEY (disziplin_id) REFERENCES disziplin(disziplin_id)
        );

        INSERT INTO sportler (vorname, nachname, geburtsdatum, eintrittsdatum, austrittsdatum)
        VALUES
            ('Max', 'Mustermann', '2008-04-12', '2022-03-01', NULL),
            ('Anna', 'Beispiel', '2007-09-03', '2023-05-15', NULL);

        INSERT INTO disziplin (bezeichnung, sportart, zeiteinheit, wertungsrichtung)
        VALUES
            ('100 m Lauf', 'Leichtathletik', 's', 'ASC'),
            ('100 m Freistil', 'Schwimmen', 'min', 'ASC');

        INSERT INTO trainingszeit (sportler_id, disziplin_id, datum, zeit_ms, notiz)
        VALUES
            (1, 1, '2026-09-05', 12480, 'Saisonstart');
        """
    )
    conn.commit()
    conn.close()

    monkeypatch.setattr(queries_temp, "get_connection", test_connection)
    return TestClient(app)


def test_formatiere_zeit():
    assert formatiere_zeit(500, "ms") == "500 ms"
    assert formatiere_zeit(12480, "s") == "12,48 s"
    assert formatiere_zeit(67900, "min") == "01:07,90"
    assert formatiere_zeit(59996, "min") == "01:00,00"


def test_get_sportler(client):
    res = client.get("/api/sportler")
    assert res.status_code == 200
    daten = res.json()
    assert len(daten) == 2
    assert daten[0]["vorname"] == "Max"


def test_get_sportler_details_ok(client):
    res = client.get("/api/sportler/1")
    assert res.status_code == 200
    daten = res.json()
    assert len(daten["disziplinen"]) == 2
    assert daten["disziplinen"][0]["zeiten"][0]["zeit_formatiert"] == "12,48 s"
    assert daten["disziplinen"][1]["zeiten"] == []


def test_get_sportler_details_404(client):
    res = client.get("/api/sportler/99")
    assert res.status_code == 404
    assert res.json()["error"] == "not_found"


def test_create_sportler_und_validierung(client):
    res = client.post(
        "/api/sportler",
        json={
            "vorname": "Mia",
            "nachname": "Berger",
            "geburtsdatum": "2010-03-14",
            "eintrittsdatum": "2026-12-17",
        },
    )
    assert res.status_code == 201
    daten = res.json()
    assert daten["sportler_id"] == 3
    assert daten["austrittsdatum"] is None

    res_fehler = client.post(
        "/api/sportler",
        json={
            "vorname": "   ",
            "nachname": "Berger",
            "geburtsdatum": "2010-03-14",
            "eintrittsdatum": "2026-12-17",
        },
    )
    assert res_fehler.status_code == 400
    assert res_fehler.json()["error"] == "validation_error"


def test_austritt_ok_und_fehler(client):
    res_vorher = client.patch(
        "/api/sportler/1", json={"austrittsdatum": "2020-01-01"}
    )
    assert res_vorher.status_code == 400

    res_ok = client.patch("/api/sportler/1", json={"austrittsdatum": "2026-12-17"})
    assert res_ok.status_code == 200
    assert res_ok.json()["austrittsdatum"] == "2026-12-17"

    res_404 = client.patch("/api/sportler/99", json={"austrittsdatum": "2026-12-17"})
    assert res_404.status_code == 404


def test_post_trainingszeit_ok_und_fehler(client):
    res_ok = client.post(
        "/api/trainingszeiten",
        json={
            "sportler_id": 1,
            "disziplin_id": 1,
            "zeit_ms": 11950,
            "datum": "2026-12-17",
            "notiz": "Gute Bedingungen",
        },
    )
    assert res_ok.status_code == 201
    assert res_ok.json()["zeit_formatiert"] == "11,95 s"

    res_neg = client.post(
        "/api/trainingszeiten",
        json={
            "sportler_id": 1,
            "disziplin_id": 1,
            "zeit_ms": -500,
            "datum": "2026-12-17",
        },
    )
    assert res_neg.status_code == 400

    res_404 = client.post(
        "/api/trainingszeiten",
        json={
            "sportler_id": 1,
            "disziplin_id": 99,
            "zeit_ms": 11950,
            "datum": "2026-12-17",
        },
    )
    assert res_404.status_code == 404

    client.patch("/api/sportler/1", json={"austrittsdatum": "2026-12-10"})
    res_nach_austritt = client.post(
        "/api/trainingszeiten",
        json={
            "sportler_id": 1,
            "disziplin_id": 1,
            "zeit_ms": 12000,
            "datum": "2026-12-17",
        },
    )
    assert res_nach_austritt.status_code == 400


def test_delete_sportler(client):
    res = client.delete("/api/sportler/1")
    assert res.status_code == 204
    assert client.get("/api/sportler/1").status_code == 404
    assert client.delete("/api/sportler/99").status_code == 404