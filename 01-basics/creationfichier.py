fichier = open("hello.txt", "w", encoding="utf-8")
fichier.write("Hello, world!")
fichier.close()

with open("hello.txt", "r", encoding="utf-8") as fichier:
    for ligne in fichier:
        # faire quelque chose avec un ligne 
        print(ligne)


fichier = open("couleurs_preferees.csv", "w", encoding="utf-8")
fichier.write("nom,metier,couleur_preferee\nJacob Smith,Ingénieur en informatique,Violet\nNora Scheffer,Stratégiste numérique,Bleu\nEmily Adams,Responsable Marketing,Orange")
fichier.close()

import csv

with open('couleurs_preferees.csv') as fichier_csv:
    reader = csv.reader(fichier_csv, delimiter=',')
    for ligne in reader:
        print(ligne)

import csv

with open('couleurs_preferees.csv') as fichier_csv:
    reader = csv.DictReader(fichier_csv, delimiter=',')
    for ligne in reader:
        print(ligne['nom'] + " travaille en tant que " + ligne['metier'] + " et sa couleur préférée est " + ligne['couleur_preferee'])
        