# ALGORITMY PROČIŠTĚNÍ SEZNAMU

# Funkce přímého přístupu k prvkům seznamu
def filtruj_primy_pristu(seznam):
    platne = []
    index = 0
    while index < len(seznam):
        prvek = seznam[index]
        if prvek >=0:
            platne.append(prvek)
        index += 1 
    return platne

# Funkce fronta
from collections import deque

def filtruj_fronta(seznam):
    pocitadlo = 1
    pocet = len(seznam)
    while pocitadlo <= pocet:
        prvek = seznam.pop(0)       # vybírej první na řadě prvek (FIFO)
        if prvek >= 0: 
            seznam.append(prvek)
        pocitadlo += 1
    return seznam

 
s = [1, -5, 4, 5, 2, -3, -5, 0]
print("Původní seznam:", s)
print("Přímý přístup:", filtruj_primy_pristu(s))

s = [1, -5, 4, 5, 2, -3, -5, 0]
print("Fronta:", filtruj_fronta(s))


