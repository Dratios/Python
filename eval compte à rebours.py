validemin =False
validesec= False

#oui je me prend la tête énormément ici j'ai pas compris
while validemin and validesec != True:
    min=int(input("Entrez un nombre de minutes. (positif) : "))
    sec=int(input("Entrez un nombre de secondes. (positif) : "))
    if min <= 0:
        validemin =False
        print("Nombre de minutes ou secondes incorrect.")
    else:
        validemin =True
    if sec <= 0:
        validesec =False
        print("Nombre de minutes ou secondes incorrect.")
    else:
        validemin =True
while min <0:
    min=int(input("Entrez un nombre de min positif"))
while sec <0:
    sec=int()