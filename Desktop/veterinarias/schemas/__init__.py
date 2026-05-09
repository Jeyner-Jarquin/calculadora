from pydantic import BaseModel, EmailStr, Field, validator
from datetime import datetime
from typing import Optional, List
from enum import Enum

class Especie(str, Enum):
    Canino = "Canino"
    Felino = "Felino"
    Ave = "Ave"
    Exotico = "Exotico"

class Status(str, Enum):
    Pendiente = "Pendiente"
    Completada = "Completada"
    Cancelada = "Cancelada"

# Esquemas para Owner
class OwnerCreate(BaseModel):
    nombre_completo: str
    email: EmailStr
    telefono: str
    direccion: Optional[str] = None

class OwnerOut(OwnerCreate):
    id: int
    class Config:
        from_attributes = True

# Esquemas para Pet
class PetCreate(BaseModel):
    nombre: str
    especie: Especie
    raza: str
    fecha_nacimiento: datetime
    owner_id: int

class PetOut(PetOut):
    id: int
    class Config:
        from_attributes = True

# Esquemas para Appointment
class AppointmentCreate(BaseModel):
    pet_id: int
    vet_id: int
    fecha_hora: datetime
    motivo_consulta: str

    @validator("fecha_hora")
    def fecha_no_pasada(cls, v):
        if v < datetime.now():
            raise ValueError("La fecha de la cita no puede estar en el pasado")
        return v

# Esquema para Triage
class TriageOut(BaseModel):
    id: int
    analisis_generado: str
    nivel_urgencia: int = Field(ge=1, le=5)
    class Config:
        from_attributes = True