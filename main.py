# ===== PyMoney v0.2 =====

# --- Règles métier ---
MONTANT_MIN = 100
SOLDE_MAX   = 2000000
GRILLE_RETRAIT = [
    (5000, 50),
    (20000, 150),
    (100000, 400),
    (500000, 1000),
]

VERT = "\033[92m"
ROUGE = "\033[91m"
JAUNE = "\033[93m"
RESET = "\033[0m"

# --- Données ---
comptes = {
    "0197123456": {"titulaire": "Awa Kone",    "solde": 25000,  "historique": []},
    "0166554433": {"titulaire": "Kofi Mensah", "solde": 8000,   "historique": []},
    "0152223344": {"titulaire": "Fatou Diallo", "solde": 150000, "historique": []},
}

print("=== PyMoney v0.2 ===")

# TODO 1 : connexion — boucle jusqu'à un numéro existant
numero =input("Veillez entrer votre numero de telephone : ")
while(not numero.isdigit() or len(numero)!=10 or not (numero in comptes.keys())) :
    if(not numero.isdigit()):
        print(f"{ROUGE}Vous ne devriez entrer que des nombres !!{RESET}")
    elif(len(numero)!=10):
        print(f"{ROUGE}Vous devriez 10 chiffres !!{RESET}")
    else :
        print(f"{ROUGE}Le numero entré ne correspond a aucun compte !!!{RESET}")

    numero = input(ROUGE+"Veillez reesayer : "+RESET)

print(f"Bienvenue {JAUNE}{comptes[numero]["titulaire"]} {RESET} sur pymoney 💵💵!!!")
compte_actif = comptes['numero']
#   TODO 2 : boucle du menu principal
operations = {"solde","Retrait","Historique"}
while True :
    operation_reussie = False
    for num_operation,operation in enumerate(operations,start=1):
        print(f"{num_operation}. {operation}")
    print(f"0. Quitter")
    choix = input(f"{JAUNE}{compte_actif['titulaire']}{RESET} Veillez faire un choix : ")
    while(not choix in {'1','2','3','0'}):
        choix = input(ROUGE+"Mauvais choix \nVeillez reesayer"+ RESET)    
    #   TODO 2.1 : solde
    if(choix =='1'):
        print(f"Votre solde est de {compte_actif['solde']} FCFA");        
    #   TODO 2.2 : dépôt + ajout à l'historique
    elif(choix=='2'):
        print(f"DEPOT")

        montant = input("Veillez entrer votre montant : ")
        while not montant.isdigit() :
            montant = input(f"{ROUGE}Veillez entrer un montant !!!{RESET}")
        montant = int(montant)

        if(montant < MONTANT_MIN):
            print(f"{ROUGE}Montant minimum{RESET}")
            print(f"{ROUGE}Le montant minumum est de {MONTANT_MIN} {RESET}")
        elif(montant+solde >SOLDE_MAX):
            print(f"Le montant maximal de depot est {SOLDE_MAX-solde}")
        else :
            compte_actif['solde'] += montant
            print(f"Dépot OK, solde {solde}")
            operation_reussie = True
            compte_actif['historique'].add({"type": "depot",   "montant": montant, "frais": 0})
    #   TODO 2.3 : retrait avec la grille + ajout à l'historique
    elif(choix == '3'): 
        print(f"RETRAIT")
        montant = input("Veillez entrer votre montant : ")
        while not montant.isdigit() :
            montant = input(f"{ROUGE}Veillez entrer un montant !!! > : {RESET}")
        montant = int(montant)
        if(montant < MONTANT_MIN):
            print(f"{ROUGE}Montant minimum{RESET}")
            print(f"{ROUGE}Le montant minumum est de {MONTANT_MIN} {RESET}")
    elif(montant >500000):
        print(f"Refuse : Le montant dépasse le maximum qui est : 500000")
    else:
        
        if(montant+frais>solde):
            print(f"{montant+frais}>={solde}")
            print(f"Votre solde est insuffisant pour effectué cette opération. ")    
        else : 
            solde -=(montant+frais)
            print(f"Retrait reussi✅✅ Frais :{frais} Solde :{solde}")
            operationReussie = True
    
    #   TODO 2.4 : historique numéroté + total des frais
    #   TODO 2.5 : quitter
    #   TODO 2.6 : choix invalide
    #