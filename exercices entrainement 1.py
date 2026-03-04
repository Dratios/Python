tableau1=[4,8,7,12]
tableau2=[3,6]
nb1=len(tableau1)
nb2=len(tableau2)
result=0
for i in range(0, nb1):
    for j in range(0, nb2):
        result=result+tableau1[i]*tableau2[j]
    j=j+1
i=i+1

print(result)