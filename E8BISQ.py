# e8bisq
# bucles en python

import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.WHITE + titulo + Style.RESET_ALL)

print("\n---- programa 8: numeros impares ---")

n = int(input("introduce un numero entero positivo: "))
for i in range(1, n+1, 2):
    print(i, end=",")