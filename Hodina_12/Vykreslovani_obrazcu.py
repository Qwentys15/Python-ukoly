# Vykreslování obrazců z hvězdiček

print("VÍTEJ V PROGRAMU PRO KRESLENÍ GEOMETRICKÝCH TVARŮ")

# A. Vyplněný čtverec
def ctverec(strana):
    radek = 0
    while radek < strana:
        print("*" * strana)
        radek += 1

# B. Vyplněný obdélník
def obdelnik(a, b):
    radek = 0
    while radek < b:
        print("*" * a)
        radek += 1

# C. Nevyplněný (dutý) čtverec
def ctverec_duty(strana):
    radek = 0
    while radek < strana:
        if radek == 0 or radek == strana - 1:
            print("*" * strana)
        else:
            print("*" + " " * (strana - 2) + "*")
        radek += 1

# D. Nevyplněný (dutý) obdélník
def obdelnik_duty(a, b):
    radek = 0
    while radek < b:
        if radek == 0 or radek == b - 1:
            print("*" * a)
        else:
            print("*" + " " * (a - 2) + "*")
        radek += 1

# E. Levý pravoúhlý trojúhelník
def trojuhelnik_levy(strana):
    radek = 1
    while radek <= strana:
        print("*" * radek)
        radek += 1

# F. Pravý pravoúhlý trojúhelník
def trojuhelnik_pravy(strana):
    radek = 1
    while radek <= strana:
        print(" " * (strana - radek) + "*" * radek)
        radek += 1

# G. Rovnoramenný trojúhelník
def trojuhelnik_rovnoramenny(strana):
    radek = 1
    hvezdicky = 1

    if strana % 2 == 0:
        hvezdicky = 2

    while hvezdicky <= strana:
        mezery = (strana - hvezdicky) // 2
        print(" " * mezery + "*" * hvezdicky)
        hvezdicky += 2

# Hlavní program
pokracovat = True

while pokracovat:
    volba = input("Jaký obrazec chceš vykreslit? [c, o, cn, on, tpl, tpp, tr]: ")

    if volba == "c":
        strana = int(input("Jak velká má být jeho strana? "))
        ctverec(strana)

    elif volba == "o":
        a = int(input("Délka strany a? "))
        b = int(input("Délka strany b? "))
        obdelnik(a, b)

    elif volba == "cn":
        strana = int(input("Jak velká má být jeho strana? "))
        ctverec_duty(strana)

    elif volba == "on":
        a = int(input("Délka strany a? "))
        b = int(input("Délka strany b? "))
        obdelnik_duty(a, b)

    elif volba == "tpl":
        strana = int(input("Jak dlouhá má být základna? "))
        trojuhelnik_levy(strana)

    elif volba == "tpp":
        strana = int(input("Jak dlouhá má být základna? "))
        trojuhelnik_pravy(strana)

    elif volba == "tr":
        strana = int(input("Jak dlouhá má být základna? "))
        trojuhelnik_rovnoramenny(strana)

    else:
        print("Neplatný výběr! Vyber z [c, o, cn, on, tpl, tpp, tr].")

    odpoved = input("Chceš vykreslit další obrazec? [ano / ne] ")

    if odpoved != "ano":
        pokracovat = False

print("DĚKUJI ZA POUŽITÍ PROGRAMU")