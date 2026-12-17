# API-Übersicht (Basis: `http://localhost:8000`)

Alle Antworten sind JSON (`snake_case`). Datumsangaben nutzen `YYYY-MM-DD`, Zeiten liegen in Millisekunden (`zeit_ms`) und lesbar formatiert (`zeit_formatiert`) vor.

---

## 1. Alle Teilnehmer abrufen

`GET /api/sportler`

Liefert alle Sportler für die Startansicht (Übersichtsliste).

**Antwort (`200 OK`):**
```json
[
  {
    "sportler_id": 1,
    "vorname": "Max",
    "nachname": "Mustermann",
    "geburtsdatum": "2008-04-12"
  },
  {
    "sportler_id": 2,
    "vorname": "Anna",
    "nachname": "Beispiel",
    "geburtsdatum": "2007-09-03"
  },
  {
    "sportler_id": 3,
    "vorname": "Jonas",
    "nachname": "Klein",
    "geburtsdatum": "2009-01-22"
  }
]
```

---

## 2. Details nach Klick: Alle Disziplinen & Zeiten eines Teilnehmers

`GET /api/sportler/{sportler_id}`  
Beispiel: `GET /api/sportler/1`

Liefert den gewählten Sportler sowie **alle Disziplinen** jeweils mit seinen gespeicherten Trainingszeiten (`zeiten`). Hat der Sportler in einer Disziplin noch keine Zeit, ist `zeiten` einfach eine leere Liste (`[]`).

**Antwort (`200 OK`, Beispiel gekürzt):**
```json
{
  "sportler_id": 1,
  "vorname": "Max",
  "nachname": "Mustermann",
  "geburtsdatum": "2008-04-12",
  "disziplinen": [
    {
      "disziplin_id": 1,
      "bezeichnung": "100 m Lauf",
      "sportart": "Leichtathletik",
      "zeiteinheit": "s",
      "wertungsrichtung": "ASC",
      "zeiten": [
        {
          "trainingszeit_id": 1,
          "datum": "2026-09-05",
          "zeit_ms": 12480,
          "zeit_formatiert": "12,48 s",
          "notiz": "Saisonstart"
        },
        {
          "trainingszeit_id": 5,
          "datum": "2026-12-04",
          "zeit_ms": 11840,
          "zeit_formatiert": "11,84 s",
          "notiz": "Testlauf"
        }
      ]
    },
    {
      "disziplin_id": 2,
      "bezeichnung": "100 m Freistil",
      "sportart": "Schwimmen",
      "zeiteinheit": "min",
      "wertungsrichtung": "ASC",
      "zeiten": [
        {
          "trainingszeit_id": 18,
          "datum": "2026-12-11",
          "zeit_ms": 67900,
          "zeit_formatiert": "01:07,90",
          "notiz": "Kurzbahn"
        }
      ]
    },
    {
      "disziplin_id": 3,
      "bezeichnung": "Plank (Halten)",
      "sportart": "Fitness",
      "zeiteinheit": "s",
      "wertungsrichtung": "DESC",
      "zeiten": [
        {
          "trainingszeit_id": 24,
          "datum": "2026-12-14",
          "zeit_ms": 152000,
          "zeit_formatiert": "152,00 s",
          "notiz": "Neue PB"
        }
      ]
    },
    {
      "disziplin_id": 4,
      "bezeichnung": "3000 m Lauf",
      "sportart": "Leichtathletik",
      "zeiteinheit": "min",
      "wertungsrichtung": "ASC",
      "zeiten": []
    }
  ]
}
```

**Fehler (`404 Not Found`), falls die ID nicht existiert:**
```json
{
  "error": "not_found",
  "message": "Sportler mit ID 99 wurde nicht gefunden."
}
```