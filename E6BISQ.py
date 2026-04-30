# e6bisq
# bucles en python

import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.WHITE + titulo + Style.RESET_ALL)

print("\n---- programa 6: pedir una palabra y la muestre 10 veces ---")

word = input("introduce una palabra: ")
for i in range(10):
    print(word)