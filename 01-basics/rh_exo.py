import csv

with open('output.csv', 'w', encoding="utf-8", newline='') as f_out:
    fieldnames = ['nom', 'salaire']
    outputcsv = csv.DictWriter(f_out, fieldnames=fieldnames, delimiter=',')
   
    # Écriture de l’en-tête
    outputcsv.writeheader()

    with open('input.csv', 'r', encoding="utf-8") as f:
        inputcsv = csv.DictReader(f, delimiter=',')
        
        for row in inputcsv:
           #print(row)
           nom = row['nom']
           salaire = int(row['heures_travaillees'])*15  # Salaire heures_travaillées * 15
           
           outputcsv.writerow({'nom': nom, 'salaire': salaire})
       
    
with open('output.csv', 'r', encoding="utf-8") as f_in:
    outputcsv = csv.DictReader(f_in, delimiter=',')
    for row in outputcsv:
        print(row)