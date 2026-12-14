def prvni_zaporne(cisla):
    i = 0
    while i < len(cisla):
        if cisla[i] < 0:
            return cisla[i]
        i += 1
    return None


# Vzorové vstupní hodnoty a příklad použití
seznam_cisel = [4, 7, 0, -3, 9, -8]

vysledek = prvni_zaporne(seznam_cisel)
print(f"První záporné číslo v seznamu {seznam_cisel} je: {vysledek}")
# Výstup: -3

# Další příklady volání:
print(prvni_zaporne([1, 0, 5, 8]))  # None (nula není záporná, žádné záporné číslo tam není)
print(prvni_zaporne([]))          # None (prázdný seznam)