T=[]
nb=int(input("Entrez le nombre de valeur : "))
val=0
for i in range(nb-1):
    val=input("Entrez le nombre : ")
    T.append(val)
posMax=0
for i in range(nb-1):
    if T[i]>T[posMax]:
        posMax=i
print("Elément le plus grand : ",T[posMax])
print("Position de cet element : ", posMax)