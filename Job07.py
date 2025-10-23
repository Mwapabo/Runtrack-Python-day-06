L = [8,24,48,2,16]
multiple = []
nonmultiple = []

match L[0] % 3:
    case 0:
        multiple.append(L[0])
        print(f"{L[0]} est un multiple de 3")
    case _:
        nonmultiple.append(L[0])
        print(f"{L[0]} n'est pas un multiple de 3")

match L[1] % 3:
    case 0:
        multiple.append(L[1])
        print(f"{L[1]} est un multiple de 3")
    case _:
        nonmultiple.append(L[1])
        print(f"{L[1]} n'est pas un multiple de 3")

match L[2] % 3:
    case 0:
        multiple.append(L[2])
        print(f"{L[2]} est un multiple de 3")
    case _:
        nonmultiple.append(L[2])
        print(f"{L[2]} est un multiple de 3")

match L[3] % 3:
    case 0:
        multiple.append(L[3])
        print(f"{L[3]} est un multiple de 3")
    case _:
        nonmultiple.append(L[3])
        print(f"{L[3]} n'est pas un multiple de 3")

match L[4] % 3:
    case 0:
        multiple.append(L[4])
        print(f"{L[4]} est un multiple de 3")
    case _:
        nonmultiple.append(L[4])
        print(f"{L[4]} n'est pas un multiple de 3")

print(multiple)
print(nonmultiple)





for elem in L:
    match elem % 3:
        case 0:
            multiple.append(elem)
            print(f"{elem} est un multiple de 3")
        case _:
            nonmultiple.append(elem)
            print(f"{elem} n'est pas une multiple de 3")
        
print("Multiple de 3 :",multiple)
print("Non-Multiple de 3 :",nonmultiple)