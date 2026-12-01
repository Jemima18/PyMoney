# ===== PyMoney v0.1 =====
# Exercice 3

# --- Données du compte ---
numero    = "0197123456"
titulaire = "Awa Kone"
solde     = 200

# --- Règles métier ---
MONTANT_MIN = 100
SOLDE_MAX   = 2000000

operationReussie =False
ROUGE = "\033[91m"
RESET = "\033[0m"

frais=0

# TODO 1 : afficher l'en-tête (numéro masqué, solde formaté)
print("==============================")
print(f"{'PyMoney v 0.1':>20}")
print("==============================")
print(f"Titulaire : {titulaire}")
print(f"Compte : {numero[:2]}****{numero[-4:]}")
if solde <1000:
    print(f"Solde : {ROUGE} {solde} { RESET} FCFA")
else :
    print(f"solde : {solde} FCFA")    
print("------------------------------")
# TODO 2 : afficher le menu et demander le choix
print("1.Dépot\n2.Retrait")
choix = input("Votre choix : ")
# TODO 3 : demander le montant
montant = 0
montant =input("Veillez entrer le montant ")
if (montant.isdigit()):
    montant = int(montant)
else:
    print("Montant doit etre un nombre !!!")
    montant =0
# TODO 4 : traiter le dépôt
if(choix == '1'):
        if(montant < MONTANT_MIN):
            print("Refusé : montant minimum")
        elif(montant+solde >SOLDE_MAX):
            print(f"Le montant maximal de depot est {SOLDE_MAX-solde}")
        else:
            solde += montant
            print(f"Dépot OK, solde {solde}")
            operationReussie = True
# TODO 5 : traiter le retrait (calcul des frais, vérification du solde)
elif(choix == '2'): 
    if(montant < 100) :
        print(f"Refusé : montant minimum")
    elif(montant >500000):
        print(f"Refuse : Le montant dépasse le maximum qui est : 500000")
    else:
        if(montant<=5000):frais=50
        elif(montant<=20000):frais=150
        elif(montant<=100000):frais=400
        elif(montant<=500000):frais=1000
        else : frais=0
        if(montant+frais>solde):
            print(f"{montant+frais}>={solde}")
            print(f"Votre solde est insuffisant pour effectué cette opération. ")    
        else : 
            solde -=(montant+frais)
            print(f"Retrait reussi✅✅ Frais :{frais} Solde :{solde}")
            operationReussie = True
else:
    print("Choix invalide")       
# TODO 6 : afficher le reçu
print("------------------------------")
print("RECU")
if operationReussie :
    if choix =='1' : print(f"{'Opération : ' :<10} Dépot")
    elif choix =='2' : print(f"{'Opération : ':<10} Retrait")
    print(f"Montant {montant} FCFA")
    print(f"{'Frais : ':<10} {frais} FCFA")
    print(f"{'Solde : ':<10} {solde} FCFA")
else :
    print("Operation échoué")


