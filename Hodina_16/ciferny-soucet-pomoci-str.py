# funkce spočítá ciferný součet celého čísla pomocí řetězce
# *********************************************************
def cf(x):
    x_text = str(x)       # konverzuji integer na string
    soucet = 0
    i = 0
    while i < len(x_text):
        soucet += int(x_text[i])
        i += 1
    return soucet



# Hlavní porgram volá funkci
pocitadlo = 1
cislo = 0
while cislo>=0:
    cislo = int(input(f"Zadej {pocitadlo} kladné celé číslo (záporné ukončí zadávání): "))
    pocitadlo += 1
    if cislo>=0: 
        print(f"Číslo {cislo} má ciferný součet {cf(cislo)}")
print("Konce programu")
