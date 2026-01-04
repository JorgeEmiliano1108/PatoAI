from dataclasses import dataclass
from typing import List, Optional

@dataclass
class RequerimientoSuelo:
    ph_min: float
    ph_max: float
    tipo: str #Arcilloso, Arenoso, Franco

@dataclass
class Planta:
    id: str
    nombre_comun: str
    nombre_cientifico: str
    descripcion: str
    requerimientos_suelo: RequerimientoSuelo
    ciclo_dias: int

def es_compatible_con_suelo(self, ph_suelo: float, tipo_suelo: str)-> bool:
    """Lógica de dominio pura: valida si la planta sobrevive aquí."""
    ph_ok = self.requerimientos_suelo.ph_min <= ph_suelo <= self.requerimientos_suelo.ph_max
    tipo_ok = tipo_suelo.lower() in self.requerimientos_suelo.tipo.lower()
    return ph_ok and tipo_ok