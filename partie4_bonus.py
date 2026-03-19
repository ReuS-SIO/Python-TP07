# Bonus 1
def affiche_carre(n:int):
    for i in range(1, n):
        print(i ** 2)
affiche_carre(10)


print("------------")


# Bonus 2
def dessiner_carre(taille:int):
    char = "∎"
    for i in range(0, taille):
        for n in range(0, taille):
            print(char, end="")
        print()
dessiner_carre(4)
# Mais je préfère ma méthode:
print()
def dessiner_carreV2(taille:int):
    char = "∎"
    for i in range(0, taille):
        print(char*taille)
dessiner_carreV2(4)


print("-------------")


# Bonus 3
def plus_grand_nombre():
    liste = [int(input(f"Entrez votre nombre n°{i} :")) for i in range(1, 4)]
    print(f"Le plus grand des trois nombres que vous avez entrés est {max(liste)}.")
plus_grand_nombre()


print("-------------")


# Bonus 4
def trier_liste(liste:list):
    taille = len(liste)
    liste.sort()
    for i in range(taille):
        for j in range(0, taille-i-1):
            if liste[j] < liste[j+1]:
                liste[j], liste[j+1] = liste[j+1], liste[j]
    return liste
print(trier_liste([7, 2, 9, 1, 5]))
# J'avoue m'être un peu aidé d'internet pour celui là.


# Petit 'benchmark' pour évaluer les performances de mon implémentation de tri
# par rapport à la méthode sort intégrée de Pythonfrom random import randint
from time import perf_counter
from random import randint

nb_element = 10_000
liste = [randint(0, 999999) for i in range(nb_element)]

temps1 = perf_counter()
trier_liste(liste)
print(f"Il faut {perf_counter() - temps1} s trier avec mon implémentation.")

temps2 = perf_counter()
liste.sort()
print(f"Il faut {perf_counter() - temps2} s trier avec sort intégré à python.")

# Les résultats 
# Il faut 4.902199900010601s trier avec mon implémentation.
# Il faut 0.00013040000339969993s trier avec sort intégré à python.

