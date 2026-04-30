# e9bisq
# bucles en python

import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.WHITE + titulo + Style.RESET_ALL)

print("\n---- programa 9: número hasta cero separados por comas ---")

numero = int(input("introduce un numero entero positivo: "))
for i in range(numero, -1, -1):
    print(i, end=",")