# -*- coding: utf-8 -*-
"""
modelos.py

Aqui defino como es una tarea para todo el proyecto. Una tarea es
solo un diccionario: el nombre es obligatorio, y todo lo demas
(prioridad, fecha_limite, etiqueta...) es opcional y se añade con kwargs.
"""

from typing import Any, Dict


def crear_tarea(nombre: str, **kwargs: Any) -> Dict[str, Any]:
    """
    Crea el diccionario de una tarea nueva.

    nombre es lo unico obligatorio. Lo que venga en kwargs
    (por ejemplo prioridad="alta", fecha_limite="2026-08-01")
    se mete tal cual dentro del diccionario de la tarea.
    """
    tarea: Dict[str, Any] = {"nombre": nombre}
    tarea.update(kwargs)
    return tarea
