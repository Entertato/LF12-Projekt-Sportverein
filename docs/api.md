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

---

## 3. Sportler anlegen

`POST /api/sportler`

Legt einen neuen Sportler an. `austrittsdatum` ist beim Anlegen noch `null`.

**Was das Frontend schickt (Request Body):**
```json
{
  "vorname": "Mia",
  "nachname": "Berger",
  "geburtsdatum": "2010-03-14",
  "eintrittsdatum": "2026-12-17"
}
```

**Antwort (`201 Created`):**
```json
{
  "sportler_id": 6,
  "vorname": "Mia",
  "nachname": "Berger",
  "geburtsdatum": "2010-03-14",
  "eintrittsdatum": "2026-12-17",
  "austrittsdatum": null
}
```

---

## 4. Sportler austragen (mit Austrittsdatum)

`PATCH /api/sportler/{sportler_id}`  
Beispiel: `PATCH /api/sportler/6`

Setzt das `austrittsdatum` – der Sportler gilt ab dann als inaktiv, seine bisherigen Zeiten bleiben aber erhalten. *(Muss `>= eintrittsdatum` sein.)*

**Was das Frontend schickt (Request Body):**
```json
{
  "austrittsdatum": "2026-12-17"
}
```

**Antwort (`200 OK`):**
```json
{
  "sportler_id": 6,
  "vorname": "Mia",
  "nachname": "Berger",
  "geburtsdatum": "2010-03-14",
  "eintrittsdatum": "2026-12-17",
  "austrittsdatum": "2026-12-17"
}
```

*(Falls ein Sportler komplett aus der Datenbank gelöscht werden soll, z. B. bei Fehleingabe: `DELETE /api/sportler/{sportler_id}` → Antwort `204 No Content`, löscht auch seine Zeiten.)*

---

## 5. Trainingszeit einfügen

`POST /api/trainingszeiten`

Die Zuordnung passiert einfach über `sportler_id` und `disziplin_id`. `notiz` darf weggelassen oder `null` sein.

**Was das Frontend schickt (Request Body):**
```json
{
  "sportler_id": 1,
  "disziplin_id": 1,
  "zeit_ms": 11950,
  "datum": "2026-12-17",
  "notiz": "Gute Bedingungen"
}
```

**Antwort (`201 Created`):**
```json
{
  "trainingszeit_id": 28,
  "sportler_id": 1,
  "disziplin_id": 1,
  "zeit_ms": 11950,
  "zeit_formatiert": "11,95 s",
  "datum": "2026-12-17",
  "notiz": "Gute Bedingungen"
}
```

---

## Typische Fehler bei Punkt 3–5

* **`400 Bad Request`:** Pflichtfeld fehlt, `zeit_ms <= 0`, `austrittsdatum` liegt vor `eintrittsdatum` oder Trainingsdatum liegt nach dem `austrittsdatum`.
* **`404 Not Found`:** `sportler_id` oder `disziplin_id` gibt es nicht.

**Fehler (`404 Not Found`), falls die ID nicht existiert:**
```json
{
  "error": "not_found",
  "message": "Sportler mit ID 99 wurde nicht gefunden."
}
```