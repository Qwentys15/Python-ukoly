def otoc_seznam(seznam):
    novy_seznam = []
    i = len(seznam) - 1
    while i >= 0:
        novy_seznam.append(seznam[i])
        i -= 1
    return novy_seznam


# Vzorové vstupní hodnoty a příklad použití
cisla = [4, 7, 2, 7, 9, 7, 1]

otoceny = otoc_seznam(cisla)
print(f"Původní seznam: {cisla}")
print(f"Otočený seznam: {otoceny}")

# Další příklady volání:
print(otoc_seznam([10, 20, 30]))
print(otoc_seznam([]))