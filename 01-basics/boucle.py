nombres = input("Merci de saisir une liste de nombres séparés par des virgules")

liste_nombres = [int(x) for x in nombres.split(",")]
somme = 0
for nombre in liste_nombres:
    somme = nombre + somme
print(f"La somme des nombres de la liste est : {somme}")

moyenne = somme / len(liste_nombres)
print(f"La moyenne des nombres de la liste est : {moyenne}")

# Affiche que les nomhres supérieurs à la moyenne

while nombre in liste_nombres:
    if nombre > moyenne:
        print(f"Nombre supérieur à la moyenne : {nombre}")  