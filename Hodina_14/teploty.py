# Program pro práci s teplotami 
# *****************************

# funkce pro výpočet průměrné teploty za celé období
def prumerna_hodnota(seznam):
    i = 0  # proměnná, která vybírá konkrétní prvek (index)
    pocet_teplot = len(seznam)  # funkce len vrací počet prvků seznamu
    soucet = 0
    while i < pocet_teplot:
        soucet += seznam[i]
        i += 1
    return soucet / pocet_teplot


def nejnizsi_teplota(seznam):
    nejnizsi = seznam[0]
    i = 1
    while i < len(seznam):
        if seznam[i] < nejnizsi:
            nejnizsi = seznam[i]
        i += 1
    return nejnizsi


def pocet_podprumernych(seznam, prumer):
    pocet = 0
    i = 0
    while i < len(seznam):
        if seznam[i] < prumer:
            pocet += 1
        i += 1
    return pocet


def pocet_nadprumernych(seznam, prumer):
    pocet = 0
    i = 0
    while i < len(seznam):
        if seznam[i] > prumer:
            pocet += 1
        i += 1
    return pocet


def vypis_podprumerne_teploty(seznam, prumer):
    i = 0
    while i < len(seznam):
        if seznam[i] < prumer:
            print(seznam[i])
        i += 1


def vypis_nadprumerne_teploty(seznam, prumer):
    i = 0
    while i < len(seznam):
        if seznam[i] > prumer:
            print(seznam[i])
        i += 1


def vypis_podprumerne_dny(seznam, prumer):
    i = 0
    while i < len(seznam):
        if seznam[i] < prumer:
            print(f"{i + 1}.")
        i += 1


def vypis_nadprumerne_dny(seznam, prumer):
    i = 0
    while i < len(seznam):
        if seznam[i] > prumer:
            print(f"{i + 1}.")
        i += 1


# hlavní program
teploty = []
den = 1
while den <= 7:
    zadana_teplota = float(input(f"Zadej teplotu pro {den}. den: "))
    teploty.append(zadana_teplota)
    den += 1

print("Zadané teploty:", teploty)

prumer = prumerna_hodnota(teploty)
nejnizsi = nejnizsi_teplota(teploty)
pod_pocet = pocet_podprumernych(teploty, prumer)
nad_pocet = pocet_nadprumernych(teploty, prumer)

print(f"Průměrná týdenní teplota je {prumer:.2f}")
print(f"Nejnižší naměřená teplota je {nejnizsi}")
print(f"Počet podprůměrných dnů: {pod_pocet}")
print(f"Počet nadprůměrných dnů: {nad_pocet}")

print("Podprůměrné teploty:")
vypis_podprumerne_teploty(teploty, prumer)

print("Nadprůměrné teploty:")
vypis_nadprumerne_teploty(teploty, prumer)

print("Dny s podprůměrnou teplotou:")
vypis_podprumerne_dny(teploty, prumer)

print("Dny s nadprůměrnou teplotou:")
vypis_nadprumerne_dny(teploty, prumer)