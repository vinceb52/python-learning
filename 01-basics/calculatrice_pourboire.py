# Calculatrice de Pourboire

users = input("Combien de personnes sont à table ? ")
bill = input("Quel est le montant total de l'addition (sans le pourboire) ? ")
tip = input("Quel pourcentage de pourboire souhaitez-vous laisser (ex: 10, 12, ou 15) ? ")
bill_float = float(breakill)
tip_float = float(tip) / 100
total_tip = bill_float * tip_float
total_bill = bill_float + total_tip
amount_per_person = total_bill / int(users) 
print(f"Le montant total du pourboire est de: {total_tip:.2f} €")
print(f"Le montant total de l'addition, pourboire inclus, est de: {total_bill:.2f} €")
print(f"Chaque personne doit payer: {amount_per_person:.2f} €")
print("Merci d'avoir utilisé la calculatrice de pourboire !")
input("Appuyez sur Entrée pour quitter.")

