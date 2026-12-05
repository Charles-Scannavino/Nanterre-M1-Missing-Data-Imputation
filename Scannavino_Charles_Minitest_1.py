import sys
import csv
import xlsxwriter
import pandas as pd


#Consignes du Projet écrites dans l'énoncé: 
'''Le fichier DataE sur cours en ligne comprend un certain de lignes pour lesquelles le Département d’afection est soit vide 
soit vaut 0, ce qui peut fausser les calculs de répartitions des heures entre départements. 
 
Objectif : Déduire du nom des cours associés à ces personnes non rattachées à un 
département leur rattachement réel. 
 
Méthodes : 
 
1./ En calculant les corrélations qui existent entre les mots employés pour décrire les 
cours et les départements à l’aide des données complètes. Puis à l’aide de ces 
corrélations imputer les valeurs de département manquantes. 
 
2./ On utilise cette fois-ci une méthode d’apprentissage à l’aide des données 
complètes. On applique alors ce modèle pour imputer les données manquantes. 
'''

# Prises de notes : 

# Compter le nombre d'enseignants sans département, calculer le nombre d'heures sans dep par rapport à tous les cours.
#D'après Monsieur Pradat-peyre il y a 18 enseignants sans  départements ou avec dep = 0 sur les 160 enseignants du fichier csv.
# Heurres sans referent 4052,66 
# Heures avec departement = 0 : 518
#Chercher les mots clés pour chaque DEP.
# Réaliser une matrice de corrélation entre les mots clés, les descriptions et les départements. Si corrélation forte on déduit :  
# par exemple le mot programmation, c’est le département informatique.
# Utiliser numpy pour tracer les corrélation avec “corr” et sinon dans pandas avec data frame , fonction de corr associé à mathplot.


NUM_COL_ID_ENS = 1
NUM_COL_STATUT = 4
NUM_COL_GRADE = 6
NUM_COL_DPT = 7
NUM_COL_LIB_DPT = 8
NUM_H_COL_H_MINUS = 10
NUM_COL_H_DU = 11
NUM_COL_CPF = 13
NUM_COL_NOM_COURS = 19
NUM_COL_HCM = 27
NUM_COL_HTD = 28
NUM_COL_HETD = 31  # vaut 1,5 J_CM + H_TD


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
        

def Q2_bis_compte_HE_par_DPT(lignes: list, dpt: str):
    res = 0.0
    for l in lignes:
        if (l[NUM_COL_DPT] == dpt and not est_CPF(l[NUM_COL_CPF])):
            res += float(l[NUM_COL_HETD].replace(',', '.'))
    return res


def Q3_compte_HE_par_DPT_par_Grade(lignes: list, dpt: str, grade:str):
    res = 0.0
    for l in lignes:
        if ((l[NUM_COL_DPT] == dpt) and 
            (abrege_grade(l[NUM_COL_GRADE])==grade) and
            (not est_CPF(l[NUM_COL_CPF]))):
            res += float(l[NUM_COL_HETD].replace(',', '.'))
    return res


def Q2_compte_H_Total_par_DPT(lignes: list, dpt: str):
    res = 0.0
    for l in lignes:
        if (l[NUM_COL_DPT] == dpt):
            res += float(l[NUM_COL_HETD].replace(',', '.'))
    return res

def liste_ligne_CPF(lignes: list):
    for l in lignes:
        if est_CPF(l[NUM_COL_CPF]):
            print(l[NUM_COL_ID_ENS], l[19])


def liste_id_ens(lignes: list) -> set:
    # construit un ensemble des ID des enseignants
    res = set()
    for l in lignes[1:]: 
        res.add(l[NUM_COL_ID_ENS])
    return res


def liste_id_ens_sans_dpt(lignes: list) -> set:
    # construit un ensemble des ID des enseignants
    res = set()
    for l in lignes[1:]:
        if (l[NUM_COL_DPT] not in ('5', '6', '25', '26', '27')) or (l[NUM_COL_DPT] == 0):
            res.add(l[NUM_COL_ID_ENS])
    return res

def nb_lignes_sans_dpt(lignes: list) -> set:
    # calcul le nombre de lignes sans département : dep = 0 ou dep : sans affectation
    res = 0
    for l in lignes[1:]:
        if l[NUM_COL_DPT] == '' or l[NUM_COL_DPT] == 0:
            res += 1
    return res

def liste_lib_dpt(lignes: list) -> set:
    res = set()
    for l in lignes[1:]:
        res.add(l[NUM_COL_LIB_DPT])
    return res

def dictionnaire_Mots_Cles_dpt(lignes: list) -> dict:
    dico = dict()
    liste_dpt = liste_lib_dpt(lignes)
    for dpt in liste_dpt:
        dico[dpt] = dict()
    for l in lignes[1:]:
        if l[NUM_COL_DPT] not in ('0','','Non rens.'):
            liste_mots_cours = l[NUM_COL_NOM_COURS].split()
            for mot in liste_mots_cours:
                if len(mot) > 3:
                    dico_courant = dico[l[NUM_COL_LIB_DPT]]
                    if mot not in dico_courant.keys():
                        dico_courant[mot] = 1
                    else:
                        dico_courant[mot] += 1
    for key_,val_ in dico.items():
        dico[key_] = [(value, key) for key, value in val_.items()]
        dico[key_].sort(reverse = True)
    return dico

def liste_cours_dpt(lignes: list) -> set:
    res = set()  
    for l in lignes[1:]:
        if l[NUM_COL_DPT] not in ('0','','Non rens.'):
            res.add((l[NUM_COL_LIB_DPT],l[NUM_COL_NOM_COURS]))
    return res


def correlation(lignes: list):
    liste_cours_dep= liste_cours_dpt(lignes_data)
    liste_enseignants_sans_dpt = list(liste_id_ens_sans_dpt(lignes_data))
    liste_enseignants_sans_dpt.sort()
    liste_enseignants_dep = []
    for ens in liste_enseignants_sans_dpt:
        liste_cours = [l for l in lignes_data[1:] if l[NUM_COL_ID_ENS]== ens]
        dpt_possibles = list()
        for l in liste_cours[1:]:
                if l[NUM_COL_DPT] in ('0','','Non rens.'):
                    for dpt in liste_cours_dep:
                        if l[NUM_COL_NOM_COURS] == dpt[1]:
                            dpt_possibles.append(dpt[0])
        liste_enseignants_dep.append((ens,dpt_possibles))
    for l in liste_enseignants_dep:
        print(l)


def debut() -> list:
 # extrait les données du fichier csv(;) passé en paramètre du script
    if len(sys.argv) < 2:
        print("Il faut le nom du fichier de données en paramètres")
        exit()
    else:
        nom_fic = sys.argv[1]
    with open(nom_fic, "r", newline="") as fic:
        reader = csv.reader(fic, delimiter=";")
        res = list(reader)
        return res
    

def debut_2() -> list:
 # extrait les données du fichier csv(;) passé en paramètre du script
    nom_fic = 'dataE_Mini_Projet.csv'
    with open(nom_fic, "r", newline="") as fic:
        reader = csv.reader(fic, delimiter=";")
        res = list(reader)
        return res

######################################################################
lignes_data = debut_2()
noms_colonnes = lignes_data[0]
#lignes_data = lignes_data[1:]
R = liste_id_ens(lignes=lignes_data)
print("Nombre d'enseignants : ", len(R))
print(R)
R = liste_id_ens_sans_dpt(lignes=lignes_data)
print("Nombre d'enseignants sans dpt : ", len(R))
print(R)

N = nb_lignes_sans_dpt(lignes=lignes_data)
print("Nombre de lignes sans dpt : ", N)

correlation(lignes_data)

#Dico_1 = dictionnaire_Mots_Cles_dpt(lignes=lignes_data)
#for key,val in Dico_1.items():
#    print("département",key,':',str(val))


print("Heures CPF")
for dpt in (5, 6, 26, 27, '', 0):
    print(f"H CPT de {dpt:2}: {Q2_compte_H_CPF_par_DPT(lignes_data, str(dpt)):4.1f}")

print("Heures totales")
for dpt in (5, 6, 26, 27, '', 0):
    print(f"H CPT de {dpt:2}: {Q2_compte_H_Total_par_DPT(lignes_data, str(dpt)):_.2f}")

for dpt in (5, 6,26,27):
    # on ecrit dans un csv
    nom_fic = "sortie"+str(dpt)+".csv"
    with open(nom_fic, "w", newline="") as fic:
        entete = ['DPT', 'GRADE', 'HE']
        writer = csv.DictWriter(fic, fieldnames=entete, delimiter=";")
        writer.writeheader()
        for grade in ('PRF','MCF','ATE'):
            res= Q3_compte_HE_par_DPT_par_Grade(lignes_data,str(dpt),grade)
            print(f"HE de {dpt:02}, {grade}: {res:4.1f}")
            writer.writerow({'DPT': dpt, 'GRADE': grade, 'HE': res})
    
        
# Create an new Excel file and add a worksheet.
workbook = xlsxwriter.Workbook('sortie_globale.xlsx')
worksheet = workbook.add_worksheet('Chiffres')
for x, y in [('DPT', 0), ('GRADE', 1), ('HE', 2)]:
    worksheet.write(0, y, x)  # entete

ligne = 0
for dpt in (5, 6, 26, 27):
    ligne += 1
    worksheet.write(ligne, 0, dpt)
    for grade in ('PRF', 'MCF', 'ATE'):
        worksheet.write(ligne, 1, grade)
        res = Q3_compte_HE_par_DPT_par_Grade(lignes_data, str(dpt), grade)
        worksheet.write(ligne, 2, res)
        ligne += 1

chart = workbook.add_chart({"type": "column", "categories": ['P', 'M', 'E', 'F']})
data = [
    [Q3_compte_HE_par_DPT_par_Grade(lignes_data, str(dpt), 'PRF') for dpt in (5, 6, 26, 27)],    
    [Q3_compte_HE_par_DPT_par_Grade(lignes_data, str(dpt), 'MCF') for dpt in (5, 6, 26, 27)],
    [Q3_compte_HE_par_DPT_par_Grade(lignes_data, str(dpt), 'ATE') for dpt in (5, 6, 26, 27)]
]
worksheet.write_column("A1", data[0])
worksheet.write_column("B1", data[1])
worksheet.write_column("C1", data[2])

# Configure the charts. In simplest case we just add some data series.
chart.add_series({"values": "=Chiffres!$A$1:$A$4", "name": 'V1'})
chart.add_series({"values": "=Chiffres!$B$1:$B$4"})
chart.add_series({"values": "=Chiffres!$C$1:$C$4"})

worksheet = workbook.add_worksheet('Chart')

# Insert the chart into the worksheet.
worksheet.insert_chart("A1", chart)

workbook.close()




