# e2bisq
# bucles en python

import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.WHITE + titulo + Style.RESET_ALL)

print("\n---- programa 2: registro  de tareas ---")

cantidad = int(input("¿Cuantas tareas deseas ingresar ?: "))
tareas = []

for i in range(cantidad):
    tarea = input(f"Ingrese la tarea #{i + 1}: ")
    tareas.append(tarea)
print("\nTareas registradas:")

for i in range(len(tareas)):
    print(f"Tarea {i + 1}: {tareas[i]}")



