def posledni_vyskyt_index(seznam, hledany):
    i = 0
    posledni_index = -1
    while i < len(seznam):
        if seznam[i] == hledany:
            posledni_index = i
        i += 1
    return posledni_index


# Vzorové vstupní hodnoty a příklad použití
prvky = ["jablko", "hruska", "banan", "hruska", "pomeranc"]

index = posledni_vyskyt_index(prvky, "hruska")
print(f"Poslední výskyt prvku 'hruska' je na indexu: {index}")
# Výstup: 3

# Další příklady volání:
print(posledni_vyskyt_index([4, 7, 2, 7, 9], 7))   # 3
print(posledni_vyskyt_index([4, 7, 2, 9], 100)) # -1 (prvek v seznamu není)
print(posledni_vyskyt_index([], 5))              # -1 (prázdný seznam)