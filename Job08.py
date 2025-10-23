L = [8,24,27,48,2,16,9,7,84,91]
pair = []
impair = []

for elem in L:
    match elem % 2:
        case 0:
            pair.append(elem)
        case _:
            impair.append(elem)
        
total = sum(pair)

print(f"Voici les nombres pair : {pair}")
print(f"Voici les nombres impair : {impair}")
print(f"Voici la somme des nomnbres pair : {total}")
