import math
L = [8,24,27,48,2,16,9,102,7,84,91]

filtres = [x for x in L if 24 < x < 91]
prod = math.prod(filtres)
print(prod)