from datetime import date
from pydantic import BaseModel, Field, field_validator


class SportlerCreate(BaseModel):
    vorname: str = Field(min_length=1)
    nachname: str = Field(min_length=1)
    geburtsdatum: date
    eintrittsdatum: date

    @field_validator("vorname", "nachname")
    @classmethod
    def nicht_leer(cls, wert: str) -> str:
        bereinigt = wert.strip()
        if not bereinigt:
            raise ValueError("Darf nicht leer sein.")
        return bereinigt


class SportlerAustritt(BaseModel):
    austrittsdatum: date


class TrainingszeitCreate(BaseModel):
    sportler_id: int = Field(gt=0)
    disziplin_id: int = Field(gt=0)
    zeit_ms: int = Field(gt=0)
    datum: date
    notiz: str | None = None

    @field_validator("notiz")
    @classmethod
    def notiz_bereinigen(cls, wert: str | None) -> str | None:
        if wert is None:
            return None
        bereinigt = wert.strip()
        return bereinigt if bereinigt else None