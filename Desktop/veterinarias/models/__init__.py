from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Enum, Text
from sqlalchemy.orm import relationship
from database.db import Base
import enum

class Especie(enum.Enum):
    Canino = "Canino"
    Felino = "Felino"
    Ave = "Ave"
    Exotico = "Exotico"

class Status(enum.Enum):
    Pendiente = "Pendiente"
    Completada = "Completada"
    Cancelada = "Cancelada"

class Owner(Base):
    __tablename__ = "owners"
    id = Column(Integer, primary_key=True, index=True)
    nombre_completo = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    telefono = Column(String(20), nullable=False)
    direccion = Column(String(255))
    pets = relationship("Pet", back_populates="owner")

class Pet(Base):
    __tablename__ = "pets"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), nullable=False)
    especie = Column(Enum(Especie), nullable=False)
    raza = Column(String(50))
    fecha_nacimiento = Column(DateTime)
    owner_id = Column(Integer, ForeignKey("owners.id"))
    owner = relationship("Owner", back_populates="pets")
    appointments = relationship("Appointment", back_populates="pet")

class Vet(Base):
    __tablename__ = "vets"
    id = Column(Integer, primary_key=True, index=True)
    nombre_completo = Column(String(100), nullable=False)
    especialidad = Column(String(100))
    numero_licencia = Column(String(50), unique=True, index=True)
    appointments = relationship("Appointment", back_populates="vet")

class Appointment(Base):
    __tablename__ = "appointments"
    id = Column(Integer, primary_key=True, index=True)
    pet_id = Column(Integer, ForeignKey("pets.id"))
    vet_id = Column(Integer, ForeignKey("vets.id"))
    fecha_hora = Column(DateTime, nullable=False)
    motivo_consulta = Column(Text)
    estado = Column(Enum(Status), default=Status.Pendiente)
    
    pet = relationship("Pet", back_populates="appointments")
    vet = relationship("Vet", back_populates="appointments")
    ai_triage = relationship("AITriage", back_populates="appointment", uselist=False)

class AITriage(Base):
    __tablename__ = "ai_triages"
    id = Column(Integer, primary_key=True, index=True)
    appointment_id = Column(Integer, ForeignKey("appointments.id"), unique=True)
    sintomas_detallados = Column(Text)
    analisis_generado = Column(Text)
    nivel_urgencia = Column(Integer) # Validar 1-5
    
    appointment = relationship("Appointment", back_populates="ai_triage")