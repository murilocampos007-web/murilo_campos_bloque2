# -*- coding: utf-8 -*-
"""
operaciones.py

Las 3 funciones principales del gestor: anadir, listar y buscar.
Ojo, ninguna usa variables globales - la lista de tareas siempre entra
como parametro y sale con return, el main.py es quien la guarda de
verdad entre una vuelta y otra del menu.
"""

from typing import Any, Dict, List

from app.modelos import crear_tarea


def anadir_tarea(
    lista_tareas: List[Dict[str, Any]], nombre: str, **kwargs: Any
) -> List[Dict[str, Any]]:
    """
    Mete una tarea nueva al final de la lista.

    nombre es obligatorio, y kwargs es para lo opcional
    (prioridad, fecha_limite, etiqueta... lo que se quiera pasar).
    Devuelve la lista ya actualizada.
    """
    tarea_nueva = crear_tarea(nombre, **kwargs)
    lista_tareas.append(tarea_nueva)
    return lista_tareas


def listar_tareas(lista_tareas: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Devuelve la lista de tareas tal cual esta, sin tocar nada."""
    return lista_tareas


def buscar_tarea(
    lista_tareas: List[Dict[str, Any]], palabra_clave: str
) -> List[Dict[str, Any]]:
    """
    Busca que tareas tienen palabra_clave en el nombre.

    No distingue mayusculas de minusculas. Si no encuentra nada,
    devuelve una lista vacia (no None, para no romper el for de main.py).
    """
    encontradas: List[Dict[str, Any]] = []

    for tarea in lista_tareas:
        if palabra_clave.lower() in tarea["nombre"].lower():
            encontradas.append(tarea)

    return encontradas
