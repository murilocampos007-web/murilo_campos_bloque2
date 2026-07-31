# -*- coding: utf-8 -*-
"""
main.py

Punto de entrada del Gestor de Tareas CLI. Este archivo solo se
encarga de mostrar el menú, pedir datos al usuario y llamar a las
funciones del paquete app/. La lógica de verdad vive en
app/modelos.py y app/operaciones.py.
"""

from typing import Any, Dict

from colorama import init, Fore, Style

from app.operaciones import anadir_tarea, listar_tareas, buscar_tarea

# init(autoreset=True) hace que no tengamos que escribir Style.RESET_ALL
# después de cada color, Colorama lo resetea solo en cada print.
init(autoreset=True)


def mostrar_menu() -> None:
    """Imprime en la terminal las opciones del menú principal."""
    print(Fore.CYAN + Style.BRIGHT + "\n=== GESTOR DE TAREAS ===")
    print(Fore.CYAN + "1. Añadir tarea")
    print(Fore.CYAN + "2. Ver todas las tareas")
    print(Fore.CYAN + "3. Buscar tarea")
    print(Fore.CYAN + "4. Salir")


def mostrar_tarea(tarea: Dict[str, Any]) -> None:
    """
    Imprime una tarea de forma legible, con colores.

    Args:
        tarea: Diccionario de la tarea a mostrar (con al menos la
            clave "nombre").
    """
    print(Fore.YELLOW + f"- {tarea['nombre']}")

    # Mostramos cualquier dato extra que la tarea tenga, aparte del nombre
    for clave, valor in tarea.items():
        if clave != "nombre":
            print(Fore.WHITE + f"    {clave}: {valor}")


def main() -> None:
    """Ejecuta el bucle principal del programa (el menú while True)."""
    tareas: list = []

    while True:
        mostrar_menu()
        opcion = input("Elige una opción (1-4): ")

        if opcion == "1":
            nombre = input("Nombre de la tarea: ")

            # Pedimos datos opcionales. Si el usuario deja en blanco,
            # simplemente no se añaden a la tarea.
            prioridad = input("Prioridad (opcional, Enter para omitir): ")
            fecha_limite = input("Fecha límite (opcional, Enter para omitir): ")
            etiqueta = input("Etiqueta (opcional, Enter para omitir): ")

            datos_extra: Dict[str, Any] = {}
            if prioridad:
                datos_extra["prioridad"] = prioridad
            if fecha_limite:
                datos_extra["fecha_limite"] = fecha_limite
            if etiqueta:
                datos_extra["etiqueta"] = etiqueta

            tareas = anadir_tarea(tareas, nombre, **datos_extra)
            print(Fore.GREEN + "Tarea añadida correctamente.")

        elif opcion == "2":
            todas_las_tareas = listar_tareas(tareas)
            if not todas_las_tareas:
                print(Fore.RED + "No hay tareas guardadas todavía.")
            else:
                print(Fore.CYAN + "\n--- TUS TAREAS ---")
                for tarea in todas_las_tareas:
                    mostrar_tarea(tarea)

        elif opcion == "3":
            palabra_clave = input("Palabra clave a buscar: ")
            encontradas = buscar_tarea(tareas, palabra_clave)
            if not encontradas:
                print(Fore.RED + "No se encontró ninguna tarea con esa palabra.")
            else:
                print(Fore.CYAN + "\n--- RESULTADOS ---")
                for tarea in encontradas:
                    mostrar_tarea(tarea)

        elif opcion == "4":
            print(Fore.CYAN + "¡Hasta luego!")
            break

        else:
            print(Fore.RED + "Opción no válida. Elige un número del 1 al 4.")


if __name__ == "__main__":
    main()
