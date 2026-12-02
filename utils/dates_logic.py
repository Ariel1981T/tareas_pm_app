

from datetime import date
from dataclasses import dataclass
from typing import Optional


DIAS_ALERTA_AMARILLA = 3


@dataclass
class EstadoSemaforo:
    color: str          
    etiqueta: str        
    dias: Optional[int]  


def calcular_estado_tarea(
    estado: str,
    fecha_vencimiento: date,
    fecha_real_termino: Optional[date],
    hoy: Optional[date] = None,
) -> EstadoSemaforo:
    """
    Calcula el semáforo y los días de atraso/excedente/restantes de una tarea.

    estado: 'Abierta', 'Solicitud de cierre', 'Cerrada', 'Cancelada'
    """
    if hoy is None:
        hoy = date.today()

    
    if estado == "Cerrada" and fecha_real_termino is not None:
        dias_excedente = (fecha_real_termino - fecha_vencimiento).days
        if dias_excedente <= 0:
            
            return EstadoSemaforo(
                color="verde",
                etiqueta="Cerrada en tiempo",
                dias=dias_excedente,  
            )
        else:
            
            return EstadoSemaforo(
                color="rojo",
                etiqueta=f"Cerrada con {dias_excedente} día(s) de exceso",
                dias=dias_excedente,
            )

    
    dias_restantes = (fecha_vencimiento - hoy).days

    if dias_restantes < 0:
        
        dias_atraso = -dias_restantes
        return EstadoSemaforo(
            color="rojo",
            etiqueta=f"Vencida, {dias_atraso} día(s) de atraso",
            dias=dias_atraso,
        )
    elif dias_restantes <= DIAS_ALERTA_AMARILLA:
        return EstadoSemaforo(
            color="amarillo",
            etiqueta=f"Vence en {dias_restantes} día(s)",
            dias=dias_restantes,
        )
    else:
        return EstadoSemaforo(
            color="verde",
            etiqueta=f"En tiempo ({dias_restantes} días restantes)",
            dias=dias_restantes,
        )


def semaforo_emoji(color: str) -> str:
    return {"verde": "🟢", "amarillo": "🟡", "rojo": "🔴"}.get(color, "⚪")
