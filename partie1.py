# Exercice 1
i = 1
while i <= 10:
    print(i)
    i += 1

print("------------")

# Exercice 2
i = 10
while i > 0:
    print(i)
    i -= 1

print("------------")

# Exercice 3
n = int(input("Entrez un entier: "))
liste = []
while n > 0:
    liste.append(n)
    n -= 1
print(f"Résultat : {sum(liste)} ({'+'.join([str(x) for x in liste])})")

print("------------")

# Exercice 4
# Très mauvaise pratique de ne pas limiter à un nombre max
# de tentatives dans une boucle while, mais ce sont les consignes
# de l'éxo ;)
correct_mdp, mdp = "python", None
while mdp != correct_mdp:
    mdp = input("Entrez votre mot de passe puissant :")
print("Accès autorisé !")
