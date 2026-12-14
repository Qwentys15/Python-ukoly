def pocet_pod_limitem(cisla, limit):
    i = 0
    pocet = 0
    while i < len(cisla):
        if cisla[i] < limit:
            pocet += 1
        i += 1
    return pocet


# Vzorové vstupní hodnoty a příklad použití
seznam_cisel = [4, 12, 2, 18, 9, 5, 10]

vysledek = pocet_pod_limitem(seznam_cisel, 10)
print(f"Počet prvků menších než 10 v seznamu {seznam_cisel} je: {vysledek}")
# Výstup: 4 (prvky 4, 2, 9, 5; samotná 10 už není menší než 10)

# Další příklady volání:
print(pocet_pod_limitem([15, 20, 30], 10))  # 0 (žádný prvek není menší než 10)
print(pocet_pod_limitem([], 5))              # 0 (prázdný seznam)