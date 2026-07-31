# -*- coding: utf-8 -*-
"""
modelos.py

Define la estructura de datos de una tarea del gestor.

Una tarea, en este proyecto, es simplemente un diccionario con un
nombre obligatorio y cualquier cantidad de datos opcionales (por
ejemplo: prioridad, fecha_limite, etiqueta).
"""

from typing import Any, Dict


def crear_tarea(nombre: str, **kwargs: Any) -> Dict[str, Any]:
    """
    Crea una tarea nueva en forma de diccionario.

    Args:
        nombre: Nombre o descripción corta de la tarea.
        **kwargs: Datos extra y opcionales de la tarea (por ejemplo,
            prioridad="alta", fecha_limite="2026-08-01", etiqueta="casa").

    Returns:
        Un diccionario con la clave "nombre" y, si se pasaron, las
        claves adicionales recibidas en kwargs.
    """
    tarea: Dict[str, Any] = {"nombre": nombre}
    tarea.update(kwargs)
    return tarea
