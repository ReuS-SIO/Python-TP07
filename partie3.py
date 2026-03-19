# Exercice 8
def afficher_lettres(mot:str):
    for i in mot:
        print(i)
afficher_lettres("python")


print("-----------")


# Exercice 9
def compter_voyelles(texte:str):
    voyelles = list("aeiouy")
    nombre_voyelle = 0
    for c in texte:
        if c in voyelles:
            nombre_voyelle += 1
    return nombre_voyelle
print(compter_voyelles("bonjour"))


print("-----------")


# Exercice 10
def notes_valides(liste_note:list):
    for note in liste_note:
        if note >= 10:
            print(note)
notes_valides([12,15,9,17,8,14,0,10])