import ast,sqlite3

def init_database():
    """Crée la base de données et la table si elles n'existent pas"""
    conn = sqlite3.connect('taches.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            terminee INTEGER DEFAULT 0
        )
    ''')
    
    conn.commit()
    conn.close()

#def load_tasks(filename='taches.txt'):
#    """Charge les tâches depuis le fichier"""
#    try:
#        with open(filename, 'r', encoding='utf-8') as file:
#            return [ast.literal_eval(line.strip()) for line in file.readlines() if line.strip()]
#    except FileNotFoundError:
#        return []
#    except (SyntaxError, ValueError):
#        print("⚠️ Erreur de lecture du fichier. Création d'une nouvelle liste.")
#        return []

def db_load_tasks():
    """Charge toutes les tâches depuis la base de données"""
    conn = sqlite3.connect('taches.db')
    cursor = conn.cursor()
   
    cursor.execute('SELECT id, nom, terminee FROM tasks')
    rows = cursor.fetchall()
   
    conn.close()
       # Convertir en liste de dictionnaires (comme avant)
    tasks = []
    for row in rows:
       tasks.append({
           'id': row[0],
           'nom': row[1],
           'terminee': bool(row[2])
       })
    return tasks

def save_tasks(tasks, filename='taches.txt'):
    """Sauvegarde les tâches dans le fichier"""
    with open(filename, 'w', encoding='utf-8') as file:
        for task in tasks:
            file.write(f"{task}\n")

def show_tasks(tasks):
    tasks = db_load_tasks()
    """Affiche toutes les tâches"""
    if not tasks:
        print("\n📭 Aucune tâche dans la liste.\n")
        return
    
    print("\n📋 LISTE DES TÂCHES\n")
    for i, task in enumerate(tasks, 1):
        status = '[✓]' if task['terminee'] else '[ ]'
        print(f"{i}. {status} {task['nom']}")
    print()

def add_task():
    """Ajoute une nouvelle tâche"""
    nom = input("\n✏️  Nouvelle tâche : ").strip()
    
    if not nom:
        print("❌ Le nom de la tâche ne peut pas être vide.\n")
        return
    
    tasks = db_load_tasks()
    tasks.append({"nom": nom, "terminee": False})
    save_tasks(tasks)
    print(f"✅ Tâche '{nom}' ajoutée !\n")

def db_add_task():
    """Ajoute une nouvelle tâche"""
    nom = input("\n✏️  Nouvelle tâche : ").strip()
    
    if not nom:
        print("❌ Le nom de la tâche ne peut pas être vide.\n")
        return
    
    conn = sqlite3.connect('taches.db')
    cursor = conn.cursor()
    
    cursor.execute('INSERT INTO tasks (nom, terminee) VALUES (?, ?)', (nom, 0))
    
    conn.commit()
    conn.close()
    
    print(f"✅ Tâche '{nom}' ajoutée !\n")

def complete_task():
    """Marque une tâche comme terminée"""
    tasks = load_tasks()
    
    if not tasks:
        print("\n📭 Aucune tâche à terminer.\n")
        return
    
    show_tasks(tasks)
    
    try:
        numero = int(input("Numéro de la tâche terminée : ")) - 1
        
        if 0 <= numero < len(tasks):
            tasks[numero]['terminee'] = True
            save_tasks(tasks)
            print(f"✅ Tâche '{tasks[numero]['nom']}' terminée !\n")
        else:
            print("❌ Numéro de tâche invalide.\n")
    except ValueError:
        print("❌ Veuillez entrer un numéro valide.\n")

def db_complete_task():
    """Marque une tâche comme terminée"""
    tasks = db_load_tasks()
    
    if not tasks:
        print("\n📭 Aucune tâche à terminer.\n")
        return
    
    show_tasks(tasks)
    
    try:
        numero = int(input("Numéro de la tâche terminée : ")) - 1
        
        if 0 <= numero < len(tasks):
            task_id = tasks[numero]['id']
            
            conn = sqlite3.connect('taches.db')
            cursor = conn.cursor()
            
            cursor.execute('UPDATE tasks SET terminee = 1 WHERE id = ?', (task_id,))
            
            conn.commit()
            conn.close()
            
            print(f"✅ Tâche '{tasks[numero]['nom']}' terminée !\n")
        else:
            print("❌ Numéro de tâche invalide.\n")
    except ValueError:
        print("❌ Veuillez entrer un numéro valide.\n")

def delete_task():
    """Supprime une tâche"""
    tasks = load_tasks()
    
    if not tasks:
        print("\n📭 Aucune tâche à supprimer.\n")
        return
    
    show_tasks(tasks)
    
    try:
        numero = int(input("Numéro de la tâche à supprimer : ")) - 1
        
        if 0 <= numero < len(tasks):
            nom = tasks[numero]['nom']
            tasks.pop(numero)
            save_tasks(tasks)
            print(f"🗑️  Tâche '{nom}' supprimée !\n")
        else:
            print("❌ Numéro de tâche invalide.\n")
    except ValueError:
        print("❌ Veuillez entrer un numéro valide.\n")

def dbdelete_task():
    """Supprime une tâche"""
    tasks = db_load_tasks()
    
    if not tasks:
        print("\n📭 Aucune tâche à supprimer.\n")
        return
    
    show_tasks(tasks)
    
    try:
        numero = int(input("Numéro de la tâche à supprimer : ")) - 1
        
        if 0 <= numero < len(tasks):
            task_id = tasks[numero]['id']
            nom = tasks[numero]['nom']
            
            conn = sqlite3.connect('taches.db')
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
            
            conn.commit()
            conn.close()
            
            print(f"🗑️  Tâche '{nom}' supprimée !\n")
        else:
            print("❌ Numéro de tâche invalide.\n")
    except ValueError:
        print("❌ Veuillez entrer un numéro valide.\n")

def show_menu():
    """Affiche le menu principal"""
    print("="*40)
    print("   GESTIONNAIRE DE TÂCHES")
    print("="*40)
    print("\n1. 📋 Afficher les tâches")
    print("2. ➕ Ajouter une tâche")
    print("3. ✅ Terminer une tâche")
    print("4. 🗑️  Supprimer une tâche")
    print("5. 🚪 Quitter\n")

def main():
    """Programme principal"""
    init_database()  # ← IMPORTANT : Initialiser la DB au démarrage
    running = True
    
    print("\n🎯 Bienvenue dans votre gestionnaire de tâches !\n")
    tasks = db_load_tasks()
    while running:
        show_menu()
        choice = input("Votre choix : ").strip()
        
        match choice:
            case "1":
                show_tasks()
            case "2":
                db_add_task()
            case "3":
                db_complete_task()
            case "4":
                dbdelete_task()
            case "5":
                print("\n👋 Au revoir ! À bientôt !\n")
                running = False
            case _:
                print("\n❌ Choix invalide. Veuillez réessayer.\n")

if __name__ == "__main__":
    main()