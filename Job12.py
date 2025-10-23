L = [2,5,14,85,74]

taille = 0

for _ in L:
    taille += 1

for i in range(taille):
    for j in range(0,taille - i - 1):
        if L[j] > L[j + 1]:
            temp = L[j]
            L[j] = L[j + 1]
            L[j + 1] = temp

print(L)
