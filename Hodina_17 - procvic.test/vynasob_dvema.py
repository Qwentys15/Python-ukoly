def vynasob_dvema(seznam):
    i = 0
    while i < len(seznam):
        seznam[i] = seznam[i] * 2
        i += 1


# Vzorové vstupní hodnoty a příklad použití
cisla = [4, 7, 2, 7, 9, 7, 1]

vynasob_dvema(cisla)
print(f"Seznam po vynásobení dvěma: {cisla}")
# Výstup: Seznam po vynásobení dvěma: [8, 14, 4, 14, 18, 14, 2]

# Další příklady volání:
dalsi_cisla = [10, 20, 30]
vynasob_dvema(dalsi_cisla)
print(dalsi_cisla)

prazdny = []
vynasob_dvema(prazdny)
print(prazdny)