# PŘEVODY ČÍSEL SOUSTAV POUŽÍVANÝCH V IT (z DEC do BIN/HEX/OCT)

#FUNKCE KONVERZE NA CIFRU ČÍSELNÉ SOUSTAVY
def cifra_na_znak(hodnota):
    if hodnota >= 0 and hodnota <= 9:
        return str(hodnota)
    elif hodnota == 10:
        return "A"
    elif hodnota == 11:
        return "B"
    elif hodnota == 12:
        return "C"
    elif hodnota == 13:
        return "D"
    elif hodnota == 14:
        return "E"
    elif hodnota == 15:
        return "F"
    else:
        return "?"


def preved_soustavu(cislo, zaklad):
    if cislo < 0:
        return None

    je_platny_zaklad = (
        zaklad == 2 or zaklad == 8 or zaklad == 10 or zaklad == 16
    )
    if not je_platny_zaklad:
        return None

    if cislo == 0:
        return "0"

    vysledek = ""
    aktualni_cislo = cislo

    while aktualni_cislo > 0:
        zbytek = aktualni_cislo % zaklad
        cifra = cifra_na_znak(zbytek)
        vysledek = cifra + vysledek
        aktualni_cislo = aktualni_cislo // zaklad

    return vysledek


print(cifra_na_znak(-5))
print(cifra_na_znak(16))
print(cifra_na_znak(5))
print(cifra_na_znak(10))
print(cifra_na_znak(15))
print(cifra_na_znak(15) + cifra_na_znak(0) + cifra_na_znak(10))

print()
print("DEC | BIN      | OCT | HEX")
print("----------------------------")

cislo = 0
konec = 16

while cislo <= konec:
    dec_text = preved_soustavu(cislo, 10)
    bin_text = preved_soustavu(cislo, 2)
    oct_text = preved_soustavu(cislo, 8)
    hex_text = preved_soustavu(cislo, 16)

    radek = (
        dec_text
        + "   | "
        + bin_text
        + (" " * (8 - len(str(bin_text))))
        + " | "
        + oct_text
        + (" " * (3 - len(str(oct_text))))
        + " | "
        + hex_text
    )
    print(radek)
    cislo = cislo + 1

print()
print("Test neplatneho cisla:", preved_soustavu(-3, 2))
print("Test neplatneho zakladu:", preved_soustavu(10, 5))