import requests
from bs4 import BeautifulSoup
# Extraction des informations souhaitées avec Beautiful Soup ajout utf8
with open('index.html', 'r', encoding="utf-8") as file:
    soup= BeautifulSoup(file.read(), 'html.parser')

# Extraction du titre de la page
title = soup.title.string

# Extraction du texte de la balise h1
baliseh1titre = soup.find(id="titre")

# Dictionnaire pour stocker les produits
infoproduits = []

# Extraction des noms et des prix des produits dans la liste
allproducts = soup.select("li.product")
for produit in allproducts:
    nomproduit = produit.find("h2").string
    prixproduit = produit.find(class_="price").string.split(" ")[1]
    infoproduit = {
    "nom": nomproduit,
    "prix": prixproduit,
    "prix_DOLLARS": f"{round(float(prixproduit.strip('€'))*1.1,2)}$",
    "description": produit.find_all('p')[1].text.replace('Description : ','')
    }
    infoproduits.append(infoproduit)
print(infoproduits)
print(infoproduits[0])

""" print(soup.title)
    print(soup.title.string)
    print(soup.find_all('h2'))
    print(soup.find(id="titre"))
    print(soup.find_all("li"))
    print(soup.select("li.product"))
    """
#url = "https://gov.uk/search/news-and-communications"
#page = requests.get(url)

# Voir le code html source de la page
#print(page.content)

fichier = open("hello.txt", "w", encoding="utf-8")
fichier.write("Hello, world!")
fichier.close()

# Créer une liste pour les en-têtes
en_tete = ["titre", "description"]

# Créer un nouveau fichier pour écrire dans le fichier appelé « data.csv »
with open('data.csv', 'w') as fichier_csv:
    # Créer un objet writer (écriture) avec ce fichier
    writer = csv.writer(fichier_csv, delimiter=',')
    writer.writerow(en_tete)
    # Parcourir les titres et descriptions - zip permet d'itérer sur deux listes ou plus à la fois
    for titre, description in zip(titres, descriptions):
        # Créer une nouvelle ligne avec le titre et la description à ce moment de la boucle
        ligne = [titre, description]
        writer.writerow(ligne)