# e5bisq
# bucles en python

import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.WHITE + titulo + Style.RESET_ALL)

print("\n---- programa 5: puestos por departamento (anidado) ---")

departamentos = int(input("¿cuantos departamentos hay?: "))
nombres_departamentos = []

for i in range(departamentos):
    nombre = input(f"nombre del departamento #{i + 1}: ")
    nombres_departamentos.append(nombre)
    puestos = int(input(f"¿cuantos puestos tiene {nombre}?: "))
    print(f" puestos en {nombre}: ")