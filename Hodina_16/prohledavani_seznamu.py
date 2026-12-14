abeceda = [
    "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
    "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"
]
morseovka = [
    ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--",
    "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."
]

s_diakritikou = [ "Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž" ]
bez_diakritiky = [ "A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z" ]


def odstran_diakritiku(text):
    velky_text = text.upper()
    vysledek = ""
    i = 0
    while i < len(velky_text):
        znak = velky_text[i]
        pozice = -1
        j = 0
        while j < len(s_diakritikou):
            if s_diakritikou[j] == znak:
                pozice = j
                break
            j += 1

        if pozice >= 0:
            vysledek = vysledek + bez_diakritiky[pozice]
        else:
            vysledek = vysledek + znak

        i += 1
    return vysledek


def preloz_znak(hledany_znak):
    pozice = -1
    i = 0
    while i < len(abeceda):
        if abeceda[i] == hledany_znak:
            pozice = i
            break
        i += 1

    if pozice >= 0:
        return morseovka[pozice]
    else:
        return ""


def zakoduj_vetu(veta):
    upravena_veta = odstran_diakritiku(veta)
    vysledek = ""
    i = 0
    while i < len(upravena_veta):
        znak = upravena_veta[i]
        if znak == " ":
            vysledek = vysledek + "/"
        else:
            kod = preloz_znak(znak)
            if kod != "":
                vysledek = vysledek + kod + "/"
        i += 1
    return vysledek


# hlavní program
vstup = input("Zadej větu: ")
vystup = zakoduj_vetu(vstup)
print(vystup)