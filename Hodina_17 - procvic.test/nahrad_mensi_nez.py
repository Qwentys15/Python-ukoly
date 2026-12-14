def nahrad_mensi_nez(cisla, mez, nova_hodnota):
    i = 0
    while i < len(cisla):
        if cisla[i] < mez:
            cisla[i] = nova_hodnota
        i += 1
    return cisla


# Vzorové vstupní hodnoty a příklad použití
seznam_cisel = [4, -3, 0, 12, -1, 7, 2]

upraveny = nahrad_mensi_nez(seznam_cisel, 3, 0)
print(f"Upravený seznam: {upraveny}")
# Výstup: [4, 0, 0, 12, 0, 7, 0]

# Další příklady volání:
print(nahrad_mensi_nez([10, 20, 30], 5, -1))  # [10, 20, 30] (žádný prvek není menší než 5)
print(nahrad_mensi_nez([], 10, 0))             # [] (prázdný seznam)