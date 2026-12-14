def vyber_kladna(cisla):
    kladna = []
    i = 0
    while i < len(cisla):
        if cisla[i] > 0:
            kladna.append(cisla[i])
        i += 1
    return kladna


# Vzorové vstupní hodnoty a příklad použití
seznam_cisel = [4, -3, 0, 12, -1, 7, -8]

vysledek = vyber_kladna(seznam_cisel)
print(f"Původní seznam: {seznam_cisel}")
print(f"Kladná čísla: {vysledek}")
# Výstup: [4, 12, 7]

# Další příklady volání:
print(vyber_kladna([-5, 0, -2]))  # [] (žádné kladné číslo)
print(vyber_kladna([]))            # [] (prázdný seznam)