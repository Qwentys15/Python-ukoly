def zdvojnasob_sude(cisla):
    i = 0
    while i < len(cisla):
        if cisla[i] % 2 == 0:
            cisla[i] = cisla[i] * 2
        i += 1
    return cisla


# Vzorové vstupní hodnoty a příklad použití
seznam_cisel = [4, 7, 2, 9, 0, 5, 6]

upraveny = zdvojnasob_sude(seznam_cisel)
print(f"Upravený seznam: {upraveny}")
# Výstup: [8, 7, 4, 9, 0, 5, 12]

# Další příklady volání:
print(zdvojnasob_sude([1, 3, 5]))  # [1, 3, 5] (žádné sudé číslo)
print(zdvojnasob_sude([]))         # [] (prázdný seznam)