from datetime import date

# Später beim Zusammenführen nur diese Zeile auf die Datei deines Kollegen ändern:
from backend import queries_temp as db_queries
from backend.schemas import SportlerAustritt, SportlerCreate, TrainingszeitCreate


class ApiFehler(Exception):
    def __init__(self, status_code: int, error: str, message: str):
        self.status_code = status_code
        self.error = error
        self.message = message
        super().__init__(message)


def formatiere_zeit(zeit_ms: int, einheit: str) -> str:
    if einheit == "ms":
        return f"{zeit_ms} ms"
    if einheit == "s":
        return f"{round(zeit_ms / 1000, 2):.2f}".replace(".", ",") + " s"
    if einheit == "min":
        hundertstel = round(zeit_ms / 10)
        minuten, rest = divmod(hundertstel, 6000)
        sekunden, h = divmod(rest, 100)
        return f"{minuten:02d}:{sekunden:02d},{h:02d}"
    return f"{zeit_ms} ms"


def liste_sportler() -> list[dict]:
    return db_queries.get_alle_sportler()


def hole_sportler_details(sportler_id: int) -> dict:
    sportler = db_queries.get_sportler_by_id(sportler_id)
    if sportler is None:
        raise ApiFehler(
            404,
            "not_found",
            f"Sportler mit ID {sportler_id} wurde nicht gefunden.",
        )

    disziplinen = db_queries.get_alle_disziplinen()
    zeiten = db_queries.get_zeiten_by_sportler(sportler_id)

    zeiten_pro_disziplin = {d["disziplin_id"]: [] for d in disziplinen}
    einheit_pro_disziplin = {d["disziplin_id"]: d["zeiteinheit"] for d in disziplinen}

    for z in zeiten:
        d_id = z["disziplin_id"]
        if d_id in zeiten_pro_disziplin:
            zeiten_pro_disziplin[d_id].append(
                {
                    "trainingszeit_id": z["trainingszeit_id"],
                    "datum": z["datum"],
                    "zeit_ms": z["zeit_ms"],
                    "zeit_formatiert": formatiere_zeit(
                        z["zeit_ms"], einheit_pro_disziplin[d_id]
                    ),
                    "notiz": z["notiz"],
                }
            )

    disziplinen_liste = []
    for d in disziplinen:
        eintrag = dict(d)
        eintrag["zeiten"] = zeiten_pro_disziplin[d["disziplin_id"]]
        disziplinen_liste.append(eintrag)

    # Falls später auch eintrittsdatum/austrittsdatum hier raus sollen, einfach ergänzen
    return {
        "sportler_id": sportler["sportler_id"],
        "vorname": sportler["vorname"],
        "nachname": sportler["nachname"],
        "geburtsdatum": sportler["geburtsdatum"],
        "disziplinen": disziplinen_liste,
    }


def lege_sportler_an(daten: SportlerCreate) -> dict:
    return db_queries.create_sportler(
        vorname=daten.vorname,
        nachname=daten.nachname,
        geburtsdatum=daten.geburtsdatum.isoformat(),
        eintrittsdatum=daten.eintrittsdatum.isoformat(),
    )


def trage_sportler_aus(sportler_id: int, daten: SportlerAustritt) -> dict:
    sportler = db_queries.get_sportler_by_id(sportler_id)
    if sportler is None:
        raise ApiFehler(
            404,
            "not_found",
            f"Sportler mit ID {sportler_id} wurde nicht gefunden.",
        )

    eintritt = date.fromisoformat(sportler["eintrittsdatum"])
    if daten.austrittsdatum < eintritt:
        raise ApiFehler(
            400,
            "validation_error",
            "Das Austrittsdatum darf nicht vor dem Eintrittsdatum liegen.",
        )

    aktualisiert = db_queries.update_austrittsdatum(
        sportler_id, daten.austrittsdatum.isoformat()
    )
    if aktualisiert is None:
        raise ApiFehler(
            404,
            "not_found",
            f"Sportler mit ID {sportler_id} wurde nicht gefunden.",
        )
    return aktualisiert


def loesche_sportler(sportler_id: int) -> None:
    if not db_queries.delete_sportler(sportler_id):
        raise ApiFehler(
            404,
            "not_found",
            f"Sportler mit ID {sportler_id} wurde nicht gefunden.",
        )


def fuege_trainingszeit_hinzu(daten: TrainingszeitCreate) -> dict:
    sportler = db_queries.get_sportler_by_id(daten.sportler_id)
    if sportler is None:
        raise ApiFehler(
            404,
            "not_found",
            f"Sportler mit ID {daten.sportler_id} wurde nicht gefunden.",
        )

    disziplin = db_queries.get_disziplin_by_id(daten.disziplin_id)
    if disziplin is None:
        raise ApiFehler(
            404,
            "not_found",
            f"Disziplin mit ID {daten.disziplin_id} wurde nicht gefunden.",
        )

    if sportler["austrittsdatum"] is not None:
        austritt = date.fromisoformat(sportler["austrittsdatum"])
        if daten.datum > austritt:
            raise ApiFehler(
                400,
                "validation_error",
                "Das Trainingsdatum darf nicht nach dem Austrittsdatum liegen.",
            )

    gespeichert = db_queries.create_trainingszeit(
        sportler_id=daten.sportler_id,
        disziplin_id=daten.disziplin_id,
        zeit_ms=daten.zeit_ms,
        datum=daten.datum.isoformat(),
        notiz=daten.notiz,
    )
    gespeichert["zeit_formatiert"] = formatiere_zeit(
        gespeichert["zeit_ms"], disziplin["zeiteinheit"]
    )
    return gespeichert