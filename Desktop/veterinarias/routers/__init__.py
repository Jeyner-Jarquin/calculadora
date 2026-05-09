from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from models import models
from schemas import schemas
from services.ai_service import generar_triaje_ia

router = APIRouter()

@router.post("/duenos/", response_model=schemas.OwnerOut)
def create_owner(owner: schemas.OwnerCreate, db: Session = Depends(get_db)):
    db_owner = models.Owner(**owner.dict())
    db.add(db_owner)
    db.commit()
    db.refresh(db_owner)
    return db_owner

@router.post("/triaje/analizar/{cita_id}")
def analizar_cita(cita_id: int, db: Session = Depends(get_db)):
    # 1. Buscar la cita
    cita = db.query(models.Appointment).filter(models.Appointment.id == cita_id).first()
    if not cita:
        raise HTTPException(status_code=404, detail="Cita no encontrada")

    # 2. Obtener datos para la IA
    analisis = generar_triaje_ia(
        motivo=cita.motivo_consulta,
        especie=cita.pet.especie.value,
        raza=cita.pet.raza
    )

    # 3. Guardar en AITriage
    nuevo_triaje = models.AITriage(
        appointment_id=cita_id,
        sintomas_detallados=cita.motivo_consulta,
        analisis_generado=analisis,
        nivel_urgencia=3 # Aquí podrías extraer el número del texto de la IA
    )
    db.add(nuevo_triaje)
    db.commit()
    return {"analisis": analisis}