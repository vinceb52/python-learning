#Devinez le Nombre

import random # Importation du module random pour générer des nombres aléatoires
secret_number = random.randint(1, 100) # Génération d'un nombre aléatoire entre 1 et 100
rejouer = True
print ("Bienvenue dans le jeu Devinez le Nombre !")
while rejouer: # Boucle infinie jusqu'à ce que l'utilisateur devine le nombre
    
    print ("J'ai choisi un nombre entre 1 et 100.")
    
    for i in range(7):
        try:
            attempt = input(f"\nTentative {i +1}/7 : Votre nombre : ") # Demande à l'utilisateur de deviner le nombre
            if attempt.lower() == 'exit': # Vérifie si l'utilisateur veut quitter
                print("Merci d'avoir joué ! Au revoir.")
                rejouer = False
                break # Sort de la boucle
            attempt = int(attempt) # Convertit l'entrée de l'utilisateur en entier
            if attempt < secret_number: # Si la devinette est trop basse
                print("Trop bas ! Essayez encore.")

            elif attempt > secret_number: # Si la devinette est trop haute
                print("Trop haut ! Essayez encore.")
                
            else: # Si l'utilisateur a deviné correctement
                print("Félicitations ! Vous avez deviné le nombre secret :", secret_number)
                restartthegame = input("Voulez-vous recommencer ? (oui/non) : ")
                if restartthegame.lower() == 'oui':
                    secret_number = random.randint(1, 100)
                else:
                    print("Merci d'avoir joué ! Au revoir.")
                    rejouer = False
                break # Sort de la boucle
        except ValueError: # Gère les erreurs de conversion
            print("Veuillez entrer un nombre valide.")
    else:  # Ce 'else' s'exécute si la boucle for se termine sans 'break'
        print(f"\n😞 Dommage ! Le nombre était : {secret_number}")
        restartthegame = input("Voulez-vous recommencer ? (oui/non) : ")
        if restartthegame.lower() == 'oui':
                secret_number = random.randint(1, 100)
        else:
            print("Merci d'avoir joué ! Au revoir.")
            rejouer = False