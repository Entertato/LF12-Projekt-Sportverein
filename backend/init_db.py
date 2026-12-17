import argparse
from pathlib import Path

try:
    from .db import DB_PATH, ROOT_DIR, get_connection
except ImportError:
    from db import DB_PATH, ROOT_DIR, get_connection

SCHEMA_FILE = ROOT_DIR / "sql" / "schema.sql"
SEED_FILE = ROOT_DIR / "sql" / "seed.sql"


def init_db(db_path: Path = DB_PATH, reset: bool = False, seed: bool = True) -> None:
    if db_path.exists():
        if not reset:
            print(f"Datenbank existiert bereits: {db_path}")
            print("Zum Neuaufbauen mit Testdaten: python backend/init_db.py --reset")
            return
        db_path.unlink()

    db_path.parent.mkdir(parents=True, exist_ok=True)

    conn = get_connection(db_path)
    try:
        conn.executescript(SCHEMA_FILE.read_text(encoding="utf-8"))
        if seed:
            conn.executescript(SEED_FILE.read_text(encoding="utf-8"))
        conn.commit()

        counts = {
            table: conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            for table in ("sportler", "disziplin", "trainingszeit")
        }
    finally:
        conn.close()

    print(f"Datenbank bereit: {db_path}")
    print(
        f"Datensätze -> sportler: {counts['sportler']}, "
        f"disziplin: {counts['disziplin']}, "
        f"trainingszeit: {counts['trainingszeit']}"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Initialisiert die SQLite-Datenbank.")
    parser.add_argument(
        "--reset",
        action="store_true",
        help="Löscht eine vorhandene DB und legt sie komplett neu an.",
    )
    parser.add_argument(
        "--no-seed",
        action="store_true",
        help="Erstellt nur die leeren Tabellen ohne Testdaten.",
    )
    args = parser.parse_args()
    init_db(reset=args.reset, seed=not args.no_seed)