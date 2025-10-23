L = [22.4,4.0,16.22,9.10,11.0,12.22,14.20,5.20,17.5]
Larron = []
def to_int(nombre):
    compteur = 0
    while compteur <= nombre:
        compteur += 1
    return compteur - 1

    
for x in L:
    Larron.append(to_int(x))

taille = 0
for _ in Larron:
    taille += 1
for i in range(taille):
    for j in range(0,taille - i - 1):
        if Larron[j] > Larron[j + 1]:
            temp = Larron[j]
            Larron[j] = Larron[j + 1]
            Larron[j + 1] = temp

print(Larron)
    


