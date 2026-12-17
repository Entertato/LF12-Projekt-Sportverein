from db import get_connection


def get_Sportler_All(conn):
    result = []
    query = "SELECT * FROM sportler WHERE austrittsdatum IS NULL"
    cursor = conn.cursor()
    cursor.execute(query)
    for row in cursor:
        result.append({
            "sportler_id": row["sportler_id"],
            "vorname": row["vorname"],
            "nachname": row["nachname"],
            "geburtsdatum": row["geburtsdatum"],
            "eintrittsdatum": row["eintrittsdatum"],
            "austrittsdatum": row["austrittsdatum"]
        })
    return result

def get_Sportler_by_id(conn, value):
    result = []
    query = "SELECT * FROM sportler WHERE sportler_id = ?"
    cursor = conn.cursor()
    cursor.execute(query, (value,))
    for row in cursor:
        result.append({
            "sportler_id": row["sportler_id"],
            "vorname": row["vorname"],
            "nachname": row["nachname"],
            "geburtsdatum": row["geburtsdatum"],
            "eintrittsdatum": row["eintrittsdatum"],
            "austrittsdatum": row["austrittsdatum"]
        })
    return result

def get_Disziplin_by_id(conn, param):
    result = []
    query = "SELECT * FROM disziplin WHERE disziplin_id = ?"
    cursor = conn.cursor()
    cursor.execute(query, (param,))
    row = cursor.fetchone()
    return dict(row) if row is not None else None

def get_Disziplin_zu_Sportler_Zeit(conn, param):
    sportler = get_Sportler_by_id(conn, param)
    result = {
        "sportler_id": sportler[0]["sportler_id"],
        "vorname": sportler[0]["vorname"],
        "nachname": sportler[0]["nachname"],
        "geburtsdatum": sportler[0]["geburtsdatum"],
        "disziplinen": []
    }
    query = "SELECT * FROM trainingszeit WHERE sportler_id = ?"
    cursor = conn.cursor()
    cursor.execute(query, (param,))
    n = 0
    for row in cursor:
        disziplin = get_Disziplin_by_id(conn, row["disziplin_id"])
        result["disziplinen"].append(
            {
                **disziplin,
                "zeiten": []
            }
        )
        result["disziplinen"][n]["zeiten"].append(
            {
                "trainingszeit_id": row["trainingszeit_id"],
                "datum": row["datum"],
                "zeit_ms": row["zeit_ms"],
                "zeit_formatiert": "12,48 s", ## TODO formatierung schreiben
                "notiz": row["notiz"]
            }
        )
        n+=1
    return result


conect = get_connection()
# result = get_Sportler_All(conect)
# print(result)
# result2 = get_Sportler_by_id(conect, "1")
# print(f"result2 = {result2}")
result = get_Disziplin_zu_Sportler_Zeit(conect, 1)
print(result)