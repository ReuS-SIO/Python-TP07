# Exercice 5
def afficher_nombres(n:int):
    if n > 0:
        for i in range(0, n+1):
            print(i)
    elif n < 0:
        for i in range(n, 0+1):
            print(i)
    else:
        print(0)
afficher_nombres(5)
print()
afficher_nombres(-5)


print("---------------")


# Exercice 6
def table_mult(nombre:int):
    for i in range(0, 11):
        print(f"{nombre} x {i} = {nombre*i}")
table_mult(3)


print("---------------")


# Exercice 7
def somme_nombres(n:int):
    output = 0
    for i in range(1, n+1):
        output += i
    return output
print(somme_nombres(10))

