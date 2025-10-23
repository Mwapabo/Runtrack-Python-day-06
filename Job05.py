L = [1,2,3,4,5]
print(L)
print(L[1])

if L[3] == 4:
    L[3] = L[2]+L[4]
    print(L)
    print(L[4])
else:
    print("Ce n'est pas possible")