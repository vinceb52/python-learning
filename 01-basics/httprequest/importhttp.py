import requests
from bs4 import BeautifulSoup
import csv
# Extraction des informations souhaitées avec Beautiful Soup ajout utf8

url = "https://gov.uk/search/news-and-communications"
response = requests.get(url)
page = response.content
soup = BeautifulSoup(page, 'html.parser')

titles = soup.find_all("li", class_="gem-c-document-list__item")
result = []
for title in titles:
    titre = title.find("a", class_="govuk-link")
    description = title.find("p", class_="gem-c-document-list__item-description")
    data = (titre.string, description.string)
    result.append(data)



# Créer un nouveau fichier pour écrire dans le fichier appelé « data.csv »
en_tete = ["titre", "description"]
with open('data.csv', 'w', encoding="utf-8", newline='') as fichier_csv:
    # Créer un objet writer (écriture) avec ce fichier
    writer = csv.writer(fichier_csv, delimiter=',')
    writer.writerow(en_tete)
    # Parcourir les titres et descriptions - zip permet d'itérer sur deux listes ou plus à la fois
    for dat in result:
        writer.writerow(dat)


def writeToCSV(filename, data, headers):
    with open(filename, 'w', encoding="utf-8", newline='') as fichier_csv:
        writer = csv.writer(fichier_csv, delimiter=',')
        writer.writerow(headers)
        for row in data:
            writer.writerow(row)