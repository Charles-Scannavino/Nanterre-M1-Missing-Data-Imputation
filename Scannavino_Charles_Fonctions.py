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

def Maj_dep_MathsAppli(lignes:list)-> list:
    for i,l in enumerate(lignes):
        if l[NUM_COL_DPT] == '26':
            lignes[i][NUM_COL_LIB_DPT] = 'Math appli'
    return lignes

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
    res.remove('')
    res.remove('Non rens.')
    return res


def dictionnaire_Mots_Cles_dpt(lignes: list) -> dict:
    dico = dict()
    liste_dpt = liste_lib_dpt(lignes)
    for dpt in liste_dpt:
        dico[dpt] = dict()
    for l in lignes[1:]:
        #print(l[NUM_COL_ID_ENS])
        if l[NUM_COL_DPT] not in ('0',''):
            liste_mots_cours = l[NUM_COL_NOM_COURS].split()
            if "d'un" in liste_mots_cours:
                liste_mots_cours.remove("d'un")
            if "d'une" in liste_mots_cours:
                liste_mots_cours.remove("d'une")
            if "Suivi" in liste_mots_cours:
                liste_mots_cours.remove("Suivi")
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

def dictionnaire_Intitule_Cours_dpt(lignes: list) -> dict:
    dico = dict()
    liste_dpt = liste_lib_dpt(lignes)
    for dpt in liste_dpt:
        dico[dpt] = dict()
    for l in lignes[1:]:
        #print(l[NUM_COL_ID_ENS])
        if l[NUM_COL_DPT] not in ('0','') and  len(l[NUM_COL_NOM_COURS]) > 4:
            dico_courant = dico[l[NUM_COL_LIB_DPT]]
            if l[NUM_COL_NOM_COURS] not in dico_courant.keys():
                dico_courant[l[NUM_COL_NOM_COURS]] = 1
            else:
                dico_courant[l[NUM_COL_NOM_COURS]] += 1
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