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
compte_bloques =set()
compte_non_actif = False
tentatives =0

print("=== PyMoney v0.2 ===")

# TODO 1 : connexion — boucle jusqu'à un numéro existant
numero =(input("Veillez entrer votre numero de telephone : ")).strip()
while(not numero.isdigit() or len(numero)!=10 or not (numero in comptes.keys())) :
    if(not numero.isdigit()):
        print(f"{ROUGE}Vous ne devriez entrer que des nombres !!{RESET}")
    elif(len(numero)!=10):
        print(f"{ROUGE}Vous devriez 10 chiffres !!{RESET}")
    elif(numero in compte_bloques) :
        print(f"{ROUGE}❌❌Connexion refusée {RESET}\nVotre n'est plus actif....")
        compte_non_actif = True
        break
    else :
        print(f"{ROUGE}Le numero entré ne correspond a aucun compte !!!\nIl vous reste {2-tentatives} tentatives{RESET}")
        tentatives += 1
        if(tentatives==3):
            print(f"{ROUGE}Trop de tentatives !!!{RESET}")
            exit()
    numero = (input(f"{ROUGE}Veillez reesayer {RESET}")).strip()



print(f"Bienvenue {JAUNE}{comptes[numero]["titulaire"]} {RESET} sur pymoney 💵💵!!!")
compte_actif = comptes[numero]
titulaire = comptes[numero]['titulaire']
historiques = comptes[numero]['historique']
solde = comptes[numero]['solde']

#   TODO 2 : boucle du menu principal
operations = ["solde","Depot","Retrait","Historique","Historique_Retrait"]
while True :
    if(compte_non_actif):break
    print("==========Opérations disponibles===========")
    operation_reussie = False
    for num_operation,operation in enumerate(operations,start=1):
        print(f"{num_operation}. {operation}")
    print(f"0. Quitter")
    choix = input(f"{JAUNE}{titulaire}{RESET} Veillez faire un choix : ")  
    #   TODO 2.1 : solde
    if(choix =='1'):
        solde_fmt = f"{solde:,}".replace(","," ")
        print(f"Votre solde est de {solde_fmt} FCFA");        
    #   TODO 2.2 : dépôt + ajout à l'historique
    elif(choix=='2'):
        print(f"DEPOT")
        montant = input("Veillez entrer votre montant : ")
        while not montant.isdigit() :
            montant = input(f"{ROUGE}Veillez entrer un montant !!!{RESET} > ")
        montant = int(montant)

        if(montant < MONTANT_MIN):
            print(f"{ROUGE}Montant minimum{RESET}")
            print(f"{ROUGE}Le montant minumum est de {MONTANT_MIN} {RESET} FCFA")
        elif(montant+solde >SOLDE_MAX):
            chaine_fmt = f"{SOLDE_MAX-solde:,}".replace(","," ")
            print(f"Le montant maximal de depot est {chaine_fmt} FCFA")
        else :
            solde += montant
            solde_fmt = f"{solde:,}".replace(","," ")
            print(f"✅✅Dépot OK, Nouveau solde {VERT}{solde_fmt}{RESET} FCFA")
            compte_actif['solde'] = solde
            operation_reussie = True
            historiques.append({"type": "Dépot",   "montant": montant, "frais": 0})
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
            print(f"{ROUGE}Refusé {RESET}: Le montant dépasse le maximum qui est : 500 000 FCFA")
        else:
            for ligne in GRILLE_RETRAIT :
                if montant<=ligne[0] :
                    frais = ligne[1]
                    break

            if(montant+frais>solde):
                print(f"Votre solde est insuffisant pour effectué cette opération.")    
            else : 
                solde -=(montant+frais)
                comptes[numero]['solde'] = solde
                print(f"Retrait reussi✅✅ Frais :{frais} Solde :{solde}")
                operation_reussie = True
                historiques.append({"type": "Retrait",   "montant": montant, "frais": frais})

    #   TODO 2.4 : historique numéroté + total des frais
    elif choix =='4' :
        print("----Historique----")
        total_frais = 0
        for i , historique in enumerate(historiques,start=1) :
            montant_fmt = f"{historique["montant"]:,} FCFA".replace(","," ")
            print(f"{i}. {historique["type"]:<15}  {montant_fmt:<15}  frais : {historique['frais']} FCFA")
            total_frais  += historique['frais']
        print(f"Total des frais : {total_frais}")
    elif choix =='5':
        print('====Historique des retraits====')
        historique_des_retraits = [historique for historique in historiques if historique["type"] == "Retrait"]
        for i, retrait in enumerate(historique_des_retraits, start=1):
            montant_fmt = f"{retrait['montant']:,}".replace(",", " ")
        print(f"{i}. {montant_fmt:<6} FCFA  frais : {retrait['frais']} FCFA")
    #   TODO 2.5 : quitter
    elif(choix=='0'):
        print(f"{JAUNE}{titulaire}{RESET} Bye bye 👋👋")
        break
    #   TODO 2.6 : choix invalide
    else :
        print(f"{ROUGE}Choix invalide!!!\nVeillez reessayer > {RESET}")


