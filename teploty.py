# Program pro práci s teplotami 
# *****************************

# funkce pro výpočet průměrné teploty za celé období
def prumerna_hodnota(seznam):
    i = 0               # proměnná, která vybírá konkrétní prvek (index)
    pocet_teplot = len(seznam)      # funkce len vrací počet prvků seznamu
    soucet = 0
    while i < pocet_teplot:
        soucet += seznam[i]
        i += 1
    return soucet / pocet_teplot




# hlavní program
teploty = [8, 2.6, -0.5, 7.4, 8.2, 6.3]
teploty.append(5.7)
print(teploty)
print(f"Průmerná teplota je {prumerna_hodnota(teploty)}")
teploty2 = [18, 16, 12, 15, 7.7, 8.2, 6.3] 
print(f"Průmerná teplota je {prumerna_hodnota(teploty2)}")
