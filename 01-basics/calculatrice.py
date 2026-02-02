nombre1 = float(input("Entrez un nombre: "))
nombre2 = float(input("Entrez un nombre: "))

if isinstance(nombre1, (int,float)) and isinstance(nombre2, (int,float)):
    print(f"Les deux variables sont numériques: x={nombre1}, y={nombre2}")
else:
    print("Au moins une variable n'est pas numérique")
    raise SystemExit("Arrêt du programme.")

operation = input("Entrez une opération (+, -, *, /): ")

match operation:
    case "+":
        resultat = nombre1 + nombre2
    case "-":
        resultat = nombre1 - nombre2        
    case "*":
        resultat = nombre1 * nombre2        
    case "/":
        if nombre2 != 0:
            resultat = nombre1 / nombre2
        else:
            print("Erreur: Division par zéro.")
            raise SystemExit("Arrêt du programme.")
    case _:
        print("Opération non reconnue.")
        raise SystemExit("Arrêt du programme.")

# Écrire le message à l'aide de la fonction print()
print(f"Le résultat de {nombre1} {operation} {nombre2} = {round(resultat, 2)}")