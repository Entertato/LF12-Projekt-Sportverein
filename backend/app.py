from fastapi import FastAPI, Request, Response, status
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from backend import service
from backend.schemas import SportlerAustritt, SportlerCreate, TrainingszeitCreate
from backend.service import ApiFehler

app = FastAPI(title="Vereinszeit API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(ApiFehler)
async def api_fehler_handler(_request: Request, exc: ApiFehler):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.error, "message": exc.message},
    )


@app.exception_handler(RequestValidationError)
async def validation_fehler_handler(_request: Request, exc: RequestValidationError):
    erster = exc.errors()[0] if exc.errors() else {}
    feld = ".".join(str(teil) for teil in erster.get("loc", []) if teil != "body")
    grund = erster.get("msg", "Ungültige Eingabe.")
    nachricht = f"{feld}: {grund}" if feld else grund
    return JSONResponse(
        status_code=400,
        content={"error": "validation_error", "message": nachricht},
    )


@app.get("/api/sportler")
def get_sportler():
    return service.liste_sportler()


@app.get("/api/sportler/{sportler_id}")
def get_sportler_details(sportler_id: int):
    return service.hole_sportler_details(sportler_id)


@app.post("/api/sportler", status_code=status.HTTP_201_CREATED)
def post_sportler(daten: SportlerCreate):
    return service.lege_sportler_an(daten)


@app.patch("/api/sportler/{sportler_id}")
def patch_sportler(sportler_id: int, daten: SportlerAustritt):
    return service.trage_sportler_aus(sportler_id, daten)


@app.delete("/api/sportler/{sportler_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sportler(sportler_id: int):
    service.loesche_sportler(sportler_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.post("/api/trainingszeiten", status_code=status.HTTP_201_CREATED)
def post_trainingszeit(daten: TrainingszeitCreate):
    return service.fuege_trainingszeit_hinzu(daten)