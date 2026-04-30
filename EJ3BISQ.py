# e3bisq
# bucles en python

import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.WHITE + titulo + Style.RESET_ALL)

print("\n---- programa 3: simulacion de logs de error ---")

errores = int(input("¿cuantos errores desea simular?: "))

for i in range(1, errores + 1):
    print(f"[error {i}] fallo detectando en el sistema de base de datos.")
