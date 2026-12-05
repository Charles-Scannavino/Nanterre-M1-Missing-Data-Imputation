import pandas as pd
import numpy as np
from collections import defaultdict

#Consignes du Projet écrites dans l'énoncé: 
'''Le fichier DataE sur cours en ligne comprend un certain de lignes pour lesquelles le Département d’afection est soit vide 
soit vaut 0, ce qui peut fausser les calculs de répartitions des heures entre départements. 
Objectif : Déduire du nom des cours associés à ces personnes non rattachées à un département leur rattachement réel. 
Méthodes : 
1./ En calculant les corrélations qui existent entre les mots employés pour décrire les cours et les départements à l’aide des données complètes. Puis à l’aide de ces 
corrélations imputer les valeurs de département manquantes. 
2./ On utilise cette fois-ci une méthode d’apprentissage à l’aide des données complètes. On applique alors ce modèle pour imputer les données manquantes. 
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

########################################################
# Avec pandas
########################################################
# chargement du fichier csv dans un dataframe
df_lignes_data = pd.read_csv('dataE_Mini_Projet.csv',sep=';')

# nettoyage du dataframe avant de l'utilser
# maj 'Math appli" et non "Non rens." pour dep =26
df_lignes_data.loc[df_lignes_data['DPT'] == 26, 'LIB_DPT'] = 'Math appli'
# suppression des lignes sans intitulé de cours
df_lignes_data = df_lignes_data.dropna(subset=['Enseignement_ou_fonction_referentielle'])
# Ajout de la valeur 0 pour les enregistrements ayant NaN pour abrégé ou intitulé de département
df_lignes_data['LIB_DPT'] = df_lignes_data['LIB_DPT'].fillna(0)
df_lignes_data['DPT'] = df_lignes_data['DPT'].fillna(0)

print("Nombre de lignes : ", len(df_lignes_data))
print("Nombre d'enseignants : ", df_lignes_data['Code_intervenant'].nunique())


sans_dep_df_lignes_data = df_lignes_data[df_lignes_data['DPT'].isin([0, ''])| df_lignes_data['DPT'].isna()]
print("Nombre d'enseignants sans dpt: ", sans_dep_df_lignes_data['Code_intervenant'].nunique())
#La méthode isin() vérifie si le DataFrame contient la ou les valeurs spécifiées 
print("Nombre de lignes sans dpt : ", len(sans_dep_df_lignes_data))

avec_dep_df_lignes_data = df_lignes_data[~df_lignes_data['DPT'].isin([0, ''])& ~df_lignes_data['DPT'].isna()]
print("Nombre de lignes avec dpt : ", len(avec_dep_df_lignes_data))
#La méthode isna() vérifie si les objets d'un Dataframe ou d'une série contiennent des valeurs manquantes ou nulles 
# (NA, NaN) et renvoie un nouvel objet avec la même forme que l'original mais avec des valeurs booléennes 
# True ou False comme éléments.

# création du df contenant 4 lignes (1 par département) et les mots en colonne
l_mots_cours = avec_dep_df_lignes_data['Enseignement_ou_fonction_referentielle'].str.split(expand=True).stack().unique()
l_mots_cours = [mot for mot in l_mots_cours if len(mot)>3]
df_mots = pd.DataFrame(np.zeros((4,len(l_mots_cours))), columns=l_mots_cours)
print(df_mots)
#La fonction split permet, à partir d'une chaîne de caractères, 
# de la couper en petits morceaux, chaque morceau étant séparé des autres par une espace, retourne une pile.
#expand permet d'avoir plusieur colonnes 


df_cours = df_lignes_data[['DPT','LIB_DPT','Enseignement_ou_fonction_referentielle' ]]
df_cours_unique = df_cours.drop_duplicates()
df_cours_unique_sorted = df_cours_unique.sort_values(by=['LIB_DPT','Enseignement_ou_fonction_referentielle'])

pd.set_option('display.max_rows', None)
print(df_cours_unique_sorted)
pd.reset_option('display.max_rows')

avec_dep_df_cours_unique_sorted =  df_cours_unique_sorted[~df_cours_unique_sorted['DPT'].isin([0, ''])& ~df_cours_unique_sorted['DPT'].isna()]
dico_mots = defaultdict(lambda:defaultdict(int))
l_dep = {'Info':0,'Math appli':1, 'Sc eco':2, 'Sc gestion':3}
liste_lib_dep = ['Info','Math appli', 'Sc eco', 'Sc gestion']

# remplissage du df_mots avec les poids de chaque mot issu de l'intitulé de cours pour chaque département
for index, ligne in df_cours_unique_sorted.iterrows():
    mots = ligne['Enseignement_ou_fonction_referentielle'].split()
    mots = [mot for mot in mots if len(mot)>3]
    for mot in mots:
        if ligne['LIB_DPT'] not in ('Non rens.', 0):
            # print('LIB_DPT : ',ligne['LIB_DPT'])
            dico_mots[l_dep[ligne['LIB_DPT']]][mot] +=1
        else:
            if mot not in dico_mots[0].keys():
                dico_mots[0][mot] = 0


for key, dico_value in dico_mots.items():
    print('\n______________________________________\nDictionnaire du départment',key)
    for k,v in dico_value.items():
        # print(k,":",v)
        df_mots.at[key,k] = v

print(df_mots)

# création du dictionnaire contenant les résultats des corrélations pour chaque intervenant sans département
dico_dep_intervenants=defaultdict(lambda:defaultdict(int))

for index, ligne in sans_dep_df_lignes_data.iterrows():
    Code_intervenant = ligne['Code_intervenant']
    df_mots_intervenant = pd.DataFrame(0,index=[0], columns=df_mots.columns)
    mots_intervenant = ligne['Enseignement_ou_fonction_referentielle'].split()
    mots_intervenant = [mot for mot in mots_intervenant if len(mot)>3]
    for mot in mots_intervenant:
        df_mots_intervenant.at[0,mot]+=1

    df_mots = pd.concat([df_mots, df_mots_intervenant], ignore_index=True)
    # print(df_mots)
    df_mots_transposed = df_mots.transpose()
    df_mots = df_mots.head(-1)

    matrice_correlation = df_mots_transposed.corr()
    # print(matrice_correlation)

    # Identifier la colonne la plus corrélée à la dernière colonne
    derniere_colonne = df_mots_transposed.columns[-1]
    correlations_avec_derniere_colonne = matrice_correlation[derniere_colonne].drop(derniere_colonne)
    colonne_la_plus_correlee = correlations_avec_derniere_colonne.idxmax()

    # Afficher la colonne la plus corrélée à la dernière colonne
    print(
        f"\nLa colonne la plus corrélée à '{derniere_colonne}' est '{colonne_la_plus_correlee}' cad département {liste_lib_dep[colonne_la_plus_correlee]} avec une corrélation de {correlations_avec_derniere_colonne.max()}.")
    print(f"l'intervenant {Code_intervenant}  donnant le cours \"{ligne['Enseignement_ou_fonction_referentielle']}\" appartient donc probablement au département \"{liste_lib_dep[colonne_la_plus_correlee]}\" ")
    dico_dep_intervenants[Code_intervenant][liste_lib_dep[colonne_la_plus_correlee]] +=1

for key, dico_value in dico_dep_intervenants.items():
    print('\nIntervenant',key)
    l =[(value, key) for key, value in dico_value.items()]
    l.sort(reverse=True)
    for item in l:
        print(item[1],':',item[0])