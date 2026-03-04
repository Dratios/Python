nb=int(input("Saisissez votre nombre à convertir en binaire : "))
n=-1
T=[]
quotient=nb
nbvaleurs= -1
reste=0
if nb==0:
    print("Voici votre nombre en binaire :  [0]")
else:
    while nb>nbvaleurs:
        n=n+1
        nbvaleurs=2**n
    while quotient != 0:
        reste = quotient%2
        T.append(reste)
        quotient= quotient//2
        n=n-1
    T.reverse()
    print("Voici votre nombre en binaire : ", T)