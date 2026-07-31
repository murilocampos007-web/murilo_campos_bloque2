# -*- coding: utf-8 -*-
"""
operaciones.py

Funciones para añadir, listar y buscar tareas dentro de la lista de
tareas del programa. Ninguna de estas funciones depende de variables
globales: la lista de tareas siempre se recibe como parámetro y se
devuelve con return, para que sea el main.py quien la guarde.
"""

from typing import Any, Dict, List

from app.modelos import crear_tarea


def anadir_tarea(
    lista_tareas: List[Dict[str, Any]], nombre: str, **kwargs: Any
) -> List[Dict[str, Any]]:
    """
    Añade una tarea nueva a la lista de tareas.

    Args:
        lista_tareas: Lista actual de tareas, donde se guardará la nueva.
        nombre: Nombre de la tarea nueva.
        **kwargs: Datos opcionales de la tarea (prioridad, fecha_limite,
            etiqueta, etc.), tantos como se quiera pasar.

    Returns:
        La misma lista de tareas, ya con la tarea nueva añadida al final.
    """
    tarea_nueva = crear_tarea(nombre, **kwargs)
    lista_tareas.append(tarea_nueva)
    return lista_tareas


def listar_tareas(lista_tareas: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Devuelve todas las tareas guardadas hasta el momento.

    Args:
        lista_tareas: Lista actual de tareas.

    Returns:
        La lista de tareas, sin ninguna modificación.
    """
    return lista_tareas


def buscar_tarea(
    lista_tareas: List[Dict[str, Any]], palabra_clave: str
) -> List[Dict[str, Any]]:
    """
    Busca tareas cuyo nombre contenga la palabra clave indicada.

    La búsqueda no distingue mayúsculas de minúsculas.

    Args:
        lista_tareas: Lista actual de tareas.
        palabra_clave: Palabra o texto a buscar dentro del nombre de
            cada tarea.

    Returns:
        Una nueva lista, solo con las tareas cuyo nombre contiene la
        palabra clave. Si no hay coincidencias, devuelve una lista vacía.
    """
    encontradas: List[Dict[str, Any]] = []

    for tarea in lista_tareas:
        if palabra_clave.lower() in tarea["nombre"].lower():
            encontradas.append(tarea)

    return encontradas
