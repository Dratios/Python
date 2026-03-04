import os
taille=int(input("Entrez la taille de vos vecteurs : "))
nb1=0
nb2=1
binet=0
somme =0
Fibo=[]
Binet=[]
Diff=[]
for i in range(taille-1):
    somme=nb1+nb2
    Fibo.append(somme)
    nb1=nb2
    nb2=somme
    
    binet= (((1+5**(-1/2))/2)**(i))/5**(-1/2)
    Binet.append(binet)
    
    Diff.append(somme-binet)

for i in range(taille-1):
    print("Valeur ", i+1, " : ", Fibo[i], Binet[i], Diff[i])

os.system("pause")