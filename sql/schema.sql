PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS sportler (
    sportler_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    vorname        TEXT    NOT NULL CHECK (length(trim(vorname)) > 0),
    nachname       TEXT    NOT NULL CHECK (length(trim(nachname)) > 0),
    geburtsdatum   TEXT    NOT NULL CHECK (date(geburtsdatum) = geburtsdatum),
    eintrittsdatum TEXT    NOT NULL CHECK (date(eintrittsdatum) = eintrittsdatum),
    austrittsdatum TEXT    CHECK (
        austrittsdatum IS NULL
        OR (date(austrittsdatum) = austrittsdatum AND austrittsdatum >= eintrittsdatum)
    )
);

CREATE TABLE IF NOT EXISTS disziplin (
    disziplin_id     INTEGER PRIMARY KEY AUTOINCREMENT,
    bezeichnung      TEXT    NOT NULL CHECK (length(trim(bezeichnung)) > 0),
    sportart         TEXT,
    zeiteinheit      TEXT    NOT NULL CHECK (zeiteinheit IN ('ms', 's', 'min')),
    wertungsrichtung TEXT    NOT NULL CHECK (wertungsrichtung IN ('ASC', 'DESC')),
    UNIQUE (bezeichnung, sportart)
);

-- Verhindert doppelte Disziplinen ohne Sportart (SQLite wertet NULL in UNIQUE sonst als verschieden)
CREATE UNIQUE INDEX IF NOT EXISTS idx_disziplin_bezeichnung_ohne_sportart
    ON disziplin (bezeichnung)
    WHERE sportart IS NULL;

CREATE TABLE IF NOT EXISTS trainingszeit (
    trainingszeit_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sportler_id      INTEGER NOT NULL,
    disziplin_id     INTEGER NOT NULL,
    zeit_ms          INTEGER NOT NULL CHECK (zeit_ms > 0),
    datum            TEXT    NOT NULL CHECK (date(datum) = datum),
    notiz            TEXT,
    FOREIGN KEY (sportler_id)  REFERENCES sportler (sportler_id)   ON DELETE CASCADE,
    FOREIGN KEY (disziplin_id) REFERENCES disziplin (disziplin_id) ON DELETE RESTRICT
);

-- Indizes für schnelle Historien-, Bestzeiten- und Zeitraumabfragen
CREATE INDEX IF NOT EXISTS idx_trainingszeit_sportler_disziplin_datum
    ON trainingszeit (sportler_id, disziplin_id, datum);

CREATE INDEX IF NOT EXISTS idx_trainingszeit_disziplin_datum
    ON trainingszeit (disziplin_id, datum);