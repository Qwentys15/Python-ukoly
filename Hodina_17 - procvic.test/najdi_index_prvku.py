def najdi_index_prvku(seznam, hledany):
    i = 0
    while i < len(seznam):
        if seznam[i] == hledany:
            return i
        i += 1
    return -1


# Vzorové vstupní hodnoty a příklad použití
prvky = ["jablko", "hruska", "banan", "hruska", "pomeranc"]

index = najdi_index_prvku(prvky, "hruska")
print(f"První výskyt prvku 'hruska' je na indexu: {index}")
# Výstup: 1

# Další příklady volání:
print(najdi_index_prvku([4, 7, 2, 9], 7))   # 1
print(najdi_index_prvku([4, 7, 2, 9], 100)) # -1 (prvek v seznamu není)
print(najdi_index_prvku([], 5))              # -1 (prázdný seznam)