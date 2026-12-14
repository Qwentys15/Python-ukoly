def vsechna_kladna(cisla):
    i = 0
    while i < len(cisla):
        if cisla[i] <= 0:
            return False
        i += 1
    return True


# Vzorové vstupní hodnoty a příklad použití
seznam_cisel = [4, 7, 2, 9, 1]

vysledek = vsechna_kladna(seznam_cisel)
print(f"Jsou všechna čísla v seznamu {seznam_cisel} kladná? {vysledek}")
# Výstup: True

# Další příklady volání:
print(vsechna_kladna([4, 0, 2]))   # False (nula není kladná)
print(vsechna_kladna([4, -1, 2]))  # False (záporné číslo)
print(vsechna_kladna([]))          # True (cyklus neproběhne, žádné číslo <= 0 tam není)