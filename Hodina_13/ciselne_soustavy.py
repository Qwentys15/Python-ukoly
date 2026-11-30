# PŘEVODY ČÍSEL SOUSTAV POUŽÍVANÝCH V IT (z DEC do BIN/HEX/OCT)

#FUNKCE KONVERZE NA CIFRU ČÍSELNÉ SOUSTAVY
def cifra_na_znak(hodnota):
    if hodnota>=0 and hodnota<=9:
        return str(hodnota)
    elif hodnota==10:
        return "A"
    elif hodnota==11:
         return "B"
    elif hodnota==12:
         return "C"
    elif hodnota==13:
        return "D"
    elif hodnota==14:
        return "E"
    elif hodnota==15:
        return "F"
    else:
        return "?"

print(cifra_na_znak(-5))
print(cifra_na_znak(16))
print(cifra_na_znak(5))
print(cifra_na_znak(10))
print(cifra_na_znak(15))
print(cifra_na_znak(15) + cifra_na_znak(0) + cifra_na_znak(10))

while   > 0 