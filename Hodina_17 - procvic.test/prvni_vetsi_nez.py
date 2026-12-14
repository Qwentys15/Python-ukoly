def prvni_vetsi_nez(cisla, prah):
    i = 0
    while i < len(cisla):
        if cisla[i] > prah:
            return cisla[i]
        i += 1
    return None


# Vzorové vstupní hodnoty a příklad použití
seznam_cisel = [4, 7, 2, 12, 9, 15]

vysledek = prvni_vetsi_nez(seznam_cisel, 10)
print(f"První číslo větší než 10 v seznamu {seznam_cisel} je: {vysledek}")
# Výstup: 12

# Další příklady volání:
print(prvni_vetsi_nez([1, 3, 5, 8], 10))  # None (žádný prvek není větší než 10)
print(prvni_vetsi_nez([], 5))             # None (prázdný seznam)