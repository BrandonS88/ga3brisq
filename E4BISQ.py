# e4bisq
# bucles en python

import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.WHITE + titulo + Style.RESET_ALL)

print("\n---- programa 4: carga de servidores (anidado) ---")

servidores = int(input("¿cuantos servidores desea simular?: "))
procesos = int(input("¿cuantos procesos por servidor?: "))

for i in range(1, servidores + 1):
    print(f"\n servidor #{i}: ")
    for j in range(1, procesos + 1):
        print(f"    cargando proceso {j}....")