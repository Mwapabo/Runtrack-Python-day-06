L = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]

taille = 0
for _ in L:
    taille += 1

# Tri à bulles (ordre croissant)
for i in range(taille):
    for j in range(0, taille - i - 1):
        if L[j] > L[j + 1]:
            temp = L[j]
            L[j] = L[j + 1]
            L[j + 1] = temp

# Suppression des doublons
L_sans_doublons = []
taille = 0
for _ in L:
    taille += 1

i = 0
while i < taille:
    # Ajouter l'élément s'il n'est pas déjà dans la nouvelle liste
    if L[i] not in L_sans_doublons:
        L_sans_doublons.append(L[i])
    i += 1

print("Liste triée et sans doublons :", L_sans_doublons)
