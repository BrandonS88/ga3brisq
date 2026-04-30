# e1bisq
# bucles en python

import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.WHITE + titulo + Style.RESET_ALL)



print("\n---- programa 1: registro  de asistemcia ---")

total_empleados = int(input("ingrese el numero de empleados a registrar: "))
contador = 0
asistentes = []

while contador < total_empleados:
    nombre = input(f"ingrese el nombre del empleado #{contador + 1}: ")
    asistentes. append(nombre)
    print(f"{nombre} ha sido registrado.")
    contador += 1

print("\n listado completo:")
for persona in asistentes:
    print("- "+ persona)