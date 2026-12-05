from Scannavino_Charles_Fonctions import *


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

######################################################################
lignes_data = debut_2()
noms_colonnes = lignes_data[0]
lignes_data = Maj_dep_MathsAppli(lignes_data)

R = liste_id_ens(lignes=lignes_data)
print("Nombre d'enseignants : ", len(R))

R = liste_id_ens_sans_dpt(lignes=lignes_data)
print("Nombre d'enseignants sans dpt : ", len(R))
print(R)

N = nb_lignes_sans_dpt(lignes=lignes_data)
print("Nombre de lignes sans dpt : ", N)

liste_lib_dep = list(liste_lib_dpt(lignes_data))
liste_lib_dep.sort()
print(liste_lib_dep)

dico_dep = {}
ensemble_cours = set()
dico_cours = dictionnaire_Intitule_Cours_dpt(lignes_data)
for key,val in dico_cours.items():
    print("\n\ndépartement",key,':',str(val))
    for valeur,mot  in val:
        ensemble_cours.add(mot)

for mot in ensemble_cours:
    dico_dep[mot] = [0 for i in range(len(liste_lib_dep))]
    
df = pd.DataFrame(dico_dep)

l_dep = {'Info':0,'Math appli':1, 'Sc eco':2, 'Sc gestion':3} 

for key,val in dico_cours.items():
    for valeur,mot  in val:
        df.at[l_dep[key],mot] = valeur

print(df)

cours_5 = lignes_data[5][NUM_COL_NOM_COURS]

list_cours_5 = []
for cours in list(df.columns):
    if cours_5 == cours:
        list_cours_5.append(1)
    else:
        list_cours_5.append(0)

df_cours_5 = pd.DataFrame([list_cours_5],columns =list(df.columns))
print('df_cours_5')
print(df_cours_5)

df_2 = pd.concat([df,df_cours_5],ignore_index=True)

print('df_2')
print(df_2)

df_3 = df_2.transpose()
print('df_3')
print(df_3)

matrice_correlation = df_3.corr()
print(matrice_correlation)

# Identifier la colonne la plus corrélée à la dernière colonne
derniere_colonne = df_3.columns[-1]
correlations_avec_derniere_colonne = matrice_correlation[derniere_colonne].drop(derniere_colonne)
colonne_la_plus_correlee = correlations_avec_derniere_colonne.idxmax()

# Afficher la colonne la plus corrélée à la dernière colonne
print(f"\nLa colonne la plus corrélée à '{derniere_colonne}' est '{colonne_la_plus_correlee}' cad département {liste_lib_dep[colonne_la_plus_correlee]} avec une corrélation de {correlations_avec_derniere_colonne.max()}.")
