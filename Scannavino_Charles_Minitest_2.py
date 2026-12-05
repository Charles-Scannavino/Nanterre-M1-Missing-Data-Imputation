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
for i in range(743,747):
    print(lignes_data[i])
#lignes_data = lignes_data[1:]
R = liste_id_ens(lignes=lignes_data)
print("Nombre d'enseignants : ", len(R))
#print(R)
R = liste_id_ens_sans_dpt(lignes=lignes_data)
print("Nombre d'enseignants sans dpt : ", len(R))
print(R)

N = nb_lignes_sans_dpt(lignes=lignes_data)
print("Nombre de lignes sans dpt : ", N)

liste_lib_dep = list(liste_lib_dpt(lignes_data))
liste_lib_dep.sort()
print(liste_lib_dep)

dico_dep = {}
dico_dep['département']=liste_lib_dep

#df['programmation'] = 0
#print(df)

ensemble_cours = set()
dico_cours = dictionnaire_Intitule_Cours_dpt(lignes_data)
for key,val in dico_cours.items():
    print("\n\ndépartement",key,':',str(val))
    for valeur,mot  in val:
        ensemble_cours.add(mot)

for mot in ensemble_cours:
    dico_dep[mot] = [0 for i in range(len(liste_lib_dep))]
    
df = pd.DataFrame(dico_dep)
print(df)
#print(list(df.columns))

l_dep = {'Info':0,'Math appli':1, 'Sc eco':2, 'Sc gestion':3} 

for key,val in dico_cours.items():
    for valeur,mot  in val:
        df.at[l_dep[key],mot] = valeur


print(df)
#print(lignes_data[5])

cours_5 = lignes_data[5][NUM_COL_NOM_COURS]
#print(cours_5)
#print(list(df.columns))
dico_cours_5 =dict()
dico_cours_5['département'] = 'cours 5'
for cours in list(df.columns):
    if cours_5 == cours:
        dico_cours_5[cours] = [1]
    else: 
        dico_cours_5[cours] = [0]
print(str(dico_cours_5))
print(len(dico_cours_5))
#dico_cours_5 = dict()
#dico_cours_5['cours_5'] = list_cours_5

df_2 = pd.concat([df,pd.DataFrame(dico_cours_5)],ignore_index=True)
print(df_2)

df_3 = df_2.melt()

matrice_correlation = df_3.corr
print(matrice_correlation)