# e7bisq
# bucles en python

import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.WHITE + titulo + Style.RESET_ALL)

print("\n---- programa 7: pida usuario, edad y muestre los años que ha cumplido ---")

edad = int(input("¿cuantos años tines? "))
for i in range(edad):
    print("has cumplido " + str(i+1) + " años")