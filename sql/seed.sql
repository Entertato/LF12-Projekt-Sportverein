PRAGMA foreign_keys = ON;

-- Sportler (IDs explizit, damit die Zuordnung der Testzeiten leicht lesbar ist)
INSERT INTO sportler (sportler_id, vorname, nachname, geburtsdatum, eintrittsdatum, austrittsdatum) VALUES
    (1, 'Max',   'Mustermann', '2008-04-12', '2022-03-01', NULL),
    (2, 'Anna',  'Beispiel',   '2007-09-03', '2021-08-15', NULL),
    (3, 'Jonas', 'Klein',      '2009-01-22', '2023-05-10', NULL),
    (4, 'Lisa',  'Alt',        '2005-01-08', '2020-05-10', '2026-09-30'), -- ausgetreten
    (5, 'Ben',   'Neu',        '2010-06-15', '2026-12-01', NULL);         -- Testfall: 0 Zeiten

-- Disziplinen (s/min, ASC/DESC und eine ungenutzte Disziplin zum Löschtest)
INSERT INTO disziplin (disziplin_id, bezeichnung, sportart, zeiteinheit, wertungsrichtung) VALUES
    (1, '100 m Lauf',     'Leichtathletik', 's',   'ASC'),   -- kleiner = besser
    (2, '100 m Freistil', 'Schwimmen',      'min', 'ASC'),   -- kleiner = besser
    (3, 'Plank (Halten)', 'Fitness',        's',   'DESC'),  -- größer = besser
    (4, '3000 m Lauf',    'Leichtathletik', 'min', 'ASC');   -- Testfall: 0 Zeiten

-- Trainingszeiten (einheitlich in Millisekunden)
INSERT INTO trainingszeit (sportler_id, disziplin_id, zeit_ms, datum, notiz) VALUES
    -- 100 m Lauf: Max (Steigerung, PB am 04.12.2026)
    (1, 1, 12480, '2026-09-05', 'Saisonstart'),
    (1, 1, 12320, '2026-09-19', NULL),
    (1, 1, 12100, '2026-10-03', 'Trockene Bahn'),
    (1, 1, 12150, '2026-10-17', 'Regen'),
    (1, 1, 11840, '2026-12-04', 'Testlauf'),
    (1, 1, 11920, '2026-12-15', 'Halle'),

    -- 100 m Lauf: Anna
    (2, 1, 12400, '2026-09-10', NULL),
    (2, 1, 12250, '2026-10-01', NULL),
    (2, 1, 12050, '2026-11-28', 'Wettkampf'),
    (2, 1, 12120, '2026-12-10', 'Halle'),

    -- 100 m Lauf: Jonas (nahezu konstant -> Stagnation)
    (3, 1, 12380, '2026-09-12', NULL),
    (3, 1, 12320, '2026-11-15', NULL),
    (3, 1, 12350, '2026-12-08', NULL),

    -- 100 m Lauf: Lisa (historische Zeiten vor ihrem Austritt am 30.09.2026)
    (4, 1, 12600, '2026-06-15', 'Sommertraining'),
    (4, 1, 12450, '2026-09-12', 'Abschlusstraining'),

    -- 100 m Freistil: Max & Anna (Format: min, z. B. 67900 ms = 01:07,90)
    (1, 2, 69800, '2026-09-22', NULL),
    (1, 2, 68400, '2026-11-05', 'Kurzbahn'),
    (1, 2, 67900, '2026-12-11', 'Kurzbahn'),
    (2, 2, 66500, '2026-09-22', NULL),
    (2, 2, 65900, '2026-11-05', NULL),
    (2, 2, 65200, '2026-12-11', 'Vereinsbestzeit'),

    -- Plank (Halten): DESC (größer = besser)
    (1, 3, 120000, '2026-10-02', NULL),
    (1, 3, 135000, '2026-11-12', NULL),
    (1, 3, 152000, '2026-12-14', 'Neue PB'),
    (2, 3, 140000, '2026-10-02', NULL),
    (2, 3, 165000, '2026-12-14', 'Saubere Technik'),
    (3, 3,  95000, '2026-12-14', 'Erster Versuch'); -- Testfall: nur 1 Wert (kein Trend)