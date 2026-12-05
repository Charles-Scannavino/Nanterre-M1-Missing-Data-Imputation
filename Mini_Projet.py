# Consignes : 

# Compter le nombre d'enseignants sans département, calculer le nombre d'heures sans dep par rapport à tous les cours.
#D'après Monsieur Pradat-peyre il y a 18 enseignants sans  départements ou avec dep = 0 sur les 160 enseignants du fichier csv.
# Heurres sans referent 4052,66 
# Heures avec departement = 0 : 518
#Chercher les mots clés pour chaque UFR.
# Réaliser une matrice de corrélation entre les mots clés, les descriptions et les départements. Si corrélation forte on déduit :  
# par exemple le mot programmation, c’est le département informatique.
# Utiliser numpy pour tracer les corrélation avec “corr” et sinon dans panda avec data frame , fonction de corr associé à mathplot.



######### importation des librairies
import sys
import csv
import xlsxwriter
import pandas
import matplotlib


######### déclaration des constantes
NUM_COL_ID_ENS = 1
NUM_COL_STATUT = 5
NUM_COL_GRADE = 6
NUM_COL_DPT = 7
NUM_NOM_DPT = 8
NUM_COL_Modif_H_DU = 10
NUM_COL_H_DU = 11
NUM_H_COL_H_MINUS = 10
NUM_COL_HCM = 27
NUM_COL_HTD = 28
NUM_COL_HETD = 31  # vaut 1,5 J_CM + H_TD
NUM_COL_CPF = 13
NUM_COL_TITRE = 19


####################### définition des fonctions
def est_CPF(lib: str) -> bool:
    return lib[0:3] == 'CPF'

def abrege_grade(lib: str) -> str:
    if (lib[0:3] == 'AGR'):
        return 'PRA'
    elif (lib[0:3] == 'CER'):
        return 'PRA'
    else:
        return lib[0:3]

def Q2_compte_H_CPF_par_DPT(lignes:list, dpt:str):
    res=0.0
    for l in lignes:
        if (l[NUM_COL_DPT]==dpt and est_CPF(l[NUM_COL_CPF])):
            res+=float(l[NUM_COL_HETD].replace(',','.'))
    return res
        
#Question 1    
def Q1_compte_H_CMouTD_par_DPT(lignes:list, dpt:str):
    res=0.0
    for l in lignes:
        if (l[NUM_COL_DPT]==dpt and not est_CPF(l[NUM_COL_CPF])):
            res+=float(l[NUM_COL_HETD].replace(',','.'))
    return res

def Q4_compte_H_CMouTD_ChaqueStatut_par_DPT(lignes:list, dpt:str):
    res=dict()
    for l in lignes:
        if (l[NUM_COL_DPT]==dpt and not est_CPF(l[NUM_COL_CPF])):
            if abrege_grade(l[NUM_COL_GRADE]) not in res.keys(): 
                #Si le statut n'existe pas dans les clés du dictionnaire alors je le créé. 
                #S'il existe déja , j'ajoute à la valeur existante, le nombre d'heures de cours
                res[abrege_grade(l[NUM_COL_GRADE])] = float(l[NUM_COL_HETD].replace(',','.'))
            else: 
                res[abrege_grade(l[NUM_COL_GRADE])] += float(l[NUM_COL_HETD].replace(',','.'))
    return res

def Q4_compte_H_CPF_ChaqueStatut_par_DPT(lignes:list, dpt:str):
    res=dict()
    for l in lignes:
        if (l[NUM_COL_DPT]==dpt and  est_CPF(l[NUM_COL_CPF])):
            if abrege_grade(l[NUM_COL_GRADE]) not in res.keys(): # si le statut n'existe pas dans les clés du dictionnaire alors je le créé. S'il existe déja , j'ajoute à la valeur existante, le nombre d'heures de cours
                res[abrege_grade(l[NUM_COL_GRADE])] = float(l[NUM_COL_HETD].replace(',','.'))
            else: 
                res[abrege_grade(l[NUM_COL_GRADE])] += float(l[NUM_COL_HETD].replace(',','.'))
    return res
  
  
def Q1_liste_num_dep(lignes: list) -> set:
    # construit un ensemble des ID des enseignants
    res = set()# set est ce qu'on appelle un ensemble. La particularité du set() c'est que toutes les valeurs sont distinctes
    for l in lignes:
        res.add(l[NUM_COL_DPT])
    return res    

def Q1_liste_dep(lignes: list) -> set:
    # construit un ensemble des ID des enseignants
    res = set()# set est ce qu'on appelle un ensemble. La particularité du set() c'est que toutes les valeurs sont distinctes
    for l in lignes:
        res.add((l[NUM_COL_DPT],l[NUM_NOM_DPT]))
    return res    

    
def liste_ligne_CPF(lignes: list):
    for l in lignes:
        if est_CPF(l[NUM_COL_CPF]):
            print(l[NUM_COL_ID_ENS], l[19])


def liste_id_ens(lignes: list) -> set:
    # construit un ensemble des ID des enseignants
    res = set()# set est ce qu'on appelle un ensemble. La particularité du set() c'est que toutes les valeurs sont distinctes
    for l in lignes:
        res.add(l[NUM_COL_ID_ENS])
    return res


def Q5_compte_H_Complementaires_par_dpt_et_statut(lignes: list):
    res = {}
    for l in lignes:
        dpt = l[NUM_COL_DPT]
        statut = abrege_grade(l[NUM_COL_GRADE])
        heures_faites = float(l[NUM_COL_HETD].replace(',', '.'))
        heures_dues = (float(l[NUM_COL_H_DU].replace(',', '.')) + 
                       float(l[NUM_COL_Modif_H_DU].replace(',', '.')))
        heures_complementaires = max(0, heures_faites - heures_dues)
        if dpt not in res:
            res[dpt] = {}
        if statut not in res[dpt]:
            res[dpt][statut] = 0
        
        res[dpt][statut] += heures_complementaires
    
    return res


def debut() -> list:
 # extrait les données du fichier csv(;) passé en paramètre du script
    if len(sys.argv) < 2: 
        # la fonction test s'il y a bien un nom de fichier en paramètre, si c'est le cas on va en ligne 62, 
        # len correspond à la fonction longueur ou nombre_de() ou count()
        # sys.argv c'est un tableau qui va conclure 'debut_solution.py' en 1ère valeur et 'dataE.csv' en 2ème valeur.
        # c'est le tableau qui contient les paramètres du programme.
        print("Il faut le nom du fichier de données en paramètres")
        exit()
    else:
        nom_fic = sys.argv[1]
        #sys.argv[0] : c'est le nom du script python debut.solution.py
        #sys.argv[1] : c'est le 1er paramamètre, ici c'est dataE.csv
    with open(nom_fic, "r", newline="") as fic:
        reader = csv.reader(fic, delimiter=";")
        res = list(reader)
        return res


def debut_(nom_fic: str) -> list:
 # extrait les données du fichier csv(;) passé en paramètre de la fonction
    with open(nom_fic, "r", newline="") as fic:
        reader = csv.reader(fic, delimiter=";")
        res = list(reader)
        return res
    
# Fonction pour générer un csv par département
for dpt in (5, 6, 26, 27):
    # Création du fichier CSV
    nom_fic = f"sortie_{str(dpt)}.csv"
    with open(nom_fic, "w", newline="") as fic:
        entete = ['DPT', 'GRADE', 'HE']
        writer = csv.DictWriter(fic, fieldnames=entete, delimiter=";")
        writer.writeheader()

#Fonction pour créer un nouveau fichier Excel et ajouter un worksheet
workbook = xlsxwriter.Workbook('sortie_globale.xslx')
worksheet = workbook.add_worksheet()
for x,y in [('DPT',0), ('GRADE',1), ('HE',2)]:
    worksheet.write(0,y,x) #entete
workbook.close()




#########################################################
# # début du code qu'on va exécuter

# Question 0, on doit charger le fichier csv dans une liste 'lignes_data' , puis on nettoie le fichier, on enlève les lignes qui n'ont pas de département
lignes_data = debut_('dataE_Mini_Projet.csv')
nom_champs = lignes_data[0]
lignes_data = lignes_data[1:] # ça enlève la ligne 0 celle qui contient les colonnes avec les noms des champs
lignes_data2 = list()
for l in lignes_data: ## Méthode de nettoayge non-manuel pour la question 7 du TD
    if l[NUM_COL_DPT] not in ('','0'): # Méthode de nettoayge non-manuel pour la question 7
        if l[NUM_COL_DPT] == '26': ## Méthode de nettoayge non-manuel pour la question 7
            l[NUM_NOM_DPT] = 'Math appli' ## Méthode de nettoayge non-manuel pour la question 7
        lignes_data2.append(l)
lignes_data=lignes_data2
#for l in lignes_data:
print("nombre de lignes :",len(lignes_data))
    
R = liste_id_ens(lignes=lignes_data) # en ajoutant le [1:] il n'y aura plus que des ifentifiants
print("Nombre d'enseignants : ", len(R))
#liste_ligne_CPF(lignes_data)
  
R_sorted = list(R)
#R_sorted = list(map(int,R_sorted))
R_sorted = [int(i) for i in R_sorted]
R_sorted.sort()

print(nom_champs) # permet d'afficher la liste des champs du fichier csv
print(R_sorted) # la sortie donne la liste des id des intervenants, c'est un ensemble (ça n'est pas ordonné).
l1 = [1,3,12,5,4]
print(l1[0]) # pour afficher une partie de l1
print(l1[0:4]) # pour afficher plusieurs éléments de la liste l1
print(l1[1:]) # pour afficher plusieurs éléments de la liste l1
print(l1[:4]) # pour afficher plusieurs éléments de la liste l1

liste_dep = Q1_liste_dep(lignes_data)
print(liste_dep)

#Question 1
for dpt in liste_dep:
   print(f"Heures CM ou TD du département {dpt[1]}: {Q1_compte_H_CMouTD_par_DPT(lignes_data,str(dpt[0])):4.1f}")
#print(Q1_liste_num_dep(lignes_data))

#Question 2
for dpt in liste_dep:
   print(f"Heures CPF du département {dpt[1]}: {Q2_compte_H_CPF_par_DPT(lignes_data,str(dpt[0])):4.1f}")
#print(Q1_liste_num_dep(lignes_data))

#Question 3
for dpt in liste_dep:
    ratio = Q1_compte_H_CMouTD_par_DPT(lignes_data,str(dpt[0])) / Q2_compte_H_CPF_par_DPT(lignes_data,str(dpt[0]))
    print(f" Ratio pour le département : {dpt[1]}: {ratio:4.2f}")
    
#Question 4
for dpt in liste_dep:
   print(f"\nHeures CM ou TD du département {dpt[1]}:") 
   res =  Q4_compte_H_CMouTD_ChaqueStatut_par_DPT(lignes_data,str(dpt[0]))
   for statut, value in res.items():
       print("statut :", statut, value)  
#print(Q1_liste_num_dep(lignes_data)) 

for dpt in liste_dep:
   print(f"\nHeures CM ou TD du département {dpt[1]}:") 
   res =  Q4_compte_H_CPF_ChaqueStatut_par_DPT(lignes_data,str(dpt[0]))
   for statut, value in res.items():
       print("statut :", statut, value) 
       
for dpt in liste_dep:
    heures_CMouTD = Q4_compte_H_CMouTD_ChaqueStatut_par_DPT(lignes_data, str(dpt[0]))
    heures_CPF = Q4_compte_H_CPF_ChaqueStatut_par_DPT(lignes_data, str(dpt[0]))

    print(f"Ratios pour le département {dpt[1]} :")
    for statut in heures_CMouTD:
        if statut in heures_CPF:
            if heures_CPF[statut] != 0:
                # Calcul du ratio pour le statut correspondant
                ratio = heures_CMouTD[statut] / heures_CPF[statut]
            else:
                ratio = float('inf')
        else:
            ratio = float('inf')
        print(f"  - {statut}: {ratio:4.2f}")
      
# Question 5
heures_complementaires_par_dpt_et_statut = Q5_compte_H_Complementaires_par_dpt_et_statut(lignes_data)

# Utilisation du résultat renvoyé par la fonction, et non de la fonction elle-même
for dpt, statuts in heures_complementaires_par_dpt_et_statut.items():
    print(f"Département {dpt} :")
    for statut, heures in statuts.items():
        print(f"  - {statut} : {heures:.2f} heures complémentaires")

                        
#Partie csv
# il faut généer un fichier csv, puis des feuilles et ensuite pouvoir se déplacer dedans.
# Il faut avoir une feuille avec tous les départements, dedans tous les statuts de profs.
# Il faut ensuite faire un chart (avec un historamme à partir des chiffres de la 1ère feuille).

res = Q4_compte_H_CMouTD_ChaqueStatut_par_DPT(lignes_data, str(dpt))
for grade, heures in res.items():  # itérer sur les grades et les heures
            print(f"HE de {dpt:02}, {grade}: {heures:4.1f}")
            writer.writerow({'DPT': dpt, 'GRADE': grade, 'HE': heures})

# Générer le fichier Excel global après les CSV
workbook = xlsxwriter.Workbook('sortie_globale.xlsx')
worksheet = workbook.add_worksheet()

# Ajouter l'en-tête dans le fichier Excel
for x, y in [('DPT', 0), ('GRADE', 1), ('HE', 2)]:
    worksheet.write(0, y, x)  # écriture des en-têtes

# Remplir les données dans le fichier Excel
ligne = 1
for dpt in (5, 6, 26, 27):
    worksheet.write(ligne, 0, dpt)  # écrire le département

    # Récupérer les heures pour chaque grade
    res = Q4_compte_H_CMouTD_ChaqueStatut_par_DPT(lignes_data, str(dpt))
    for grade, heures in res.items():  # itérer sur les grades et les heures
        worksheet.write(ligne, 1, grade)  # écrire le grade
        worksheet.write(ligne, 2, heures)  # écrire les heures
        ligne += 1

# Fermer le fichier Excel après avoir tout écrit
workbook.close()


# Fermer le fichier Excel après avoir tout écrit
workbook.close()   
    
    
                                                               
ligne = 1
for dpt in (5, 6, 26, 27):
    worksheet.write(ligne, 0, dpt)  # écrire le département

    # Récupérer les heures pour chaque grade
    res = Q4_compte_H_CMouTD_ChaqueStatut_par_DPT(lignes_data, str(dpt))
    for grade, heures in res.items():  # itérer sur les grades et les heures
        worksheet.write(ligne, 1, grade)  # écrire le grade
        worksheet.write(ligne, 2, heures)  # écrire les heures
        ligne += 1

# Fermer le fichier Excel
workbook.close()