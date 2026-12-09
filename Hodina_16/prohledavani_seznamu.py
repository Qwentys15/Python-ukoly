s_diakritikou = [ "Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž" ] 
bez_diakritiky = [ "A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z" ]


print(s_diakritikou.index("Ň"))
print(s_diakritikou.index("Á"))

pozice = -1
znak="Ň"
i = 0
while i<len(s_diakritikou):
    if s_diakritikou[i] == znak:
        pozice = i
        break
    i += 1
if pozice>=0:
    znak = bez_diakritiky[pozice]