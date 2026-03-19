# I. Partie 1 : Premières boucles while

## 1. Exercice 1 : Compteur simple

Afficher les nombres de 1 à 10 avec une boucle while.
Exemple attendu :
1
2
3
...
10

## 2. Exercice 2 : Compter à rebours

Afficher les nombres de 10 à 1 avec une boucle while.
Résultat :
10
9
8
...
1

## 3. Exercice 3 : Somme de nombres

Demander à l’utilisateur un nombre n.
Afficher la somme :
1 + 2 + 3 + ... + n
Exemple :
Entrez un nombre : 5
Résultat : 15 (5+4+3+2+1)

## 4. Exercice 4 : Mot de passe

Demander un mot de passe à l’utilisateur tant qu’il est incorrect.
Mot de passe attendu :
python
Lorsque le bon mot de passe est saisi :
Accès autorisé

# II. Partie 2 : Boucles for

## 1. Exercice 5 : Affichage d’une suite (fonction)

Créer une fonction :
afficher_nombres(n)
Paramètre :

- n : nombre entier
La fonction doit afficher tous les nombres de 0 jusqu’à n en utilisant une boucle for et range().
Exemple :
afficher_nombres(5)
Affichage :
0 1 2 3 4 5

## 2. Exercice 6 : Table de multiplication (fonction)

Créer une fonction :
table_mult(nombre)
Paramètre :

- nombre : entier
La fonction doit afficher la table de multiplication du nombre jusqu’à 10.
Exemple :
table_mult(3)
Résultat :

3 x 1 = 3

3 x 2 = ...

3 x 10 = 30

Utiliser une boucle for.

## 3. Exercice 7 : Calcul d’une somme (fonction)

Créer une fonction :
somme_nombres(n)
Paramètre :

- n : entier
La fonction doit calculer la somme :
1 + 2 + 3 + ... + n
La fonction retourne la valeur avec return.
Exemple :
print(somme_nombres(10))
Résultat attendu :
55

# III. Partie 3 : Parcourir des données

## 1. Exercice 8 : Parcourir une chaîne (fonction)

Créer une fonction :
afficher_lettres(mot)
Paramètre :

- mot : chaîne de caractères
La fonction doit parcourir le mot et afficher chaque lettre sur une ligne.
Exemple :
afficher_lettres("python")
Résultat :
p y t h o n
Utiliser une boucle for?

## 2. Exercice 9 : Compter les voyelles (fonction)

Créer une fonction :
compter_voyelles(texte)
Paramètre :

- texte : chaîne de caractères
La fonction doit :
1. Parcourir le texte
2. Compter le nombre de voyelles :
a e i o u y


La fonction doit retourner le nombre de voyelles.
Exemple :
print(compter_voyelles("bonjour"))
Résultat :
3

## 3. Exercice 10 : Filtrer une liste (fonction)

Créer une fonction :
notes_valides(liste_notes)
Paramètre :

- liste_notes : liste d’entiers
Exemple de liste :
[12, 15, 9, 17, 8, 14]
La fonction doit :
- Parcourir la liste
- Afficher uniquement les notes supérieures ou égales à 10


# IV. Exercices BONUS

## 1. Bonus 1 : Jeu du nombre mystère (fonction)

Créer une fonction : affiche_carre(n)
Paramètre :

- n : entier
Fonction qui affiche :
1
4
9
16
25
...
n^2
Indice : carré d’un nombre i : i**

## 2. Bonus 2 : Dessiner un carré (fonction)

Créer une fonction :
dessiner_carre(taille)
Paramètre :

- taille : entier
La fonction doit afficher un carré d’étoiles.
Exemple :
dessiner_carre(4)
Résultat :
\****
****
****
****
Indice : utiliser deux boucles imbriquées.

## 3. Bonus 3 : Trouver le plus grand nombre (fonction)

Créer une fonction :
plus_grand_nombre()
Le programme doit :

1. Demander 3 nombres à l’utilisateur
2. Déterminer le plus grand nombre
3. Afficher le résultat avec une phrase + le résultat

## 4. Bonus 4 : Trier une liste (fonction)

Créer une fonction :
trier_liste(liste)
Paramètre :

- liste : liste de nombres
Exemple :
[7, 2, 9, 1, 5]
La fonction doit afficher la liste du plus petit au plus grand.
Interdiction d’utiliser : sort() (sinon c’est trop facile ^^)
Indice :
- Utiliser des boucles
- Comparer les valeurs.


