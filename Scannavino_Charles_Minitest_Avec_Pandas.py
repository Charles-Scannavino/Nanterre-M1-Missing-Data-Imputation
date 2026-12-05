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


# chargement du fichier csv dans un dataframe
df_lignes_data = pd.read_csv('dataE.csv',sep=';')

print("Nombre d'enseignants : ", df_lignes_data['Code_intervenant'].nunique())
# nettoyage du dataframe avant de l'utilser
# maj 'Math appli" et non "Non rens." pour dep =26
#df_lignes_data.loc[df_lignes_data['DPT'] == 26, 'LIB_DPT'] = 'Math appli'
# suppression des lignes sans intitulé de cours
df_lignes_data = df_lignes_data.dropna(subset=['Enseignement_ou_fonction_referentielle'])
# avec cette ligne on passe de 160 enseignants à 159 ( car il y a des lignes qui n'ont pas de description de cours)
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


########################################################
# Avec pandas - Méthode 1 avec corrélation
########################################################

# création du df contenant 4 lignes (1 par département) et les mots en colonne
l_mots_cours = avec_dep_df_lignes_data['Enseignement_ou_fonction_referentielle'].str.split(expand=True).stack().unique()
l_mots_cours = [mot for mot in l_mots_cours if len(mot)>3]
df_mots = pd.DataFrame(np.zeros((4,len(l_mots_cours))), columns=l_mots_cours)
print(df_mots)
#La fonction split permet, à partir d'une chaîne de caractères, 
# de la couper en petits morceaux, chaque morceau étant séparé des autres par une espace.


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
#Pour chaque intervenant je mets dans une liste le nb de fois où un département est corrélé et le nom de ce département.
# Enseuite je vais trier en ordre décroissant pour avoir d'bord les départements avec les valeurs les plus importantes.
#Ensuite on les affiche en lignes 142
for key, dico_value in dico_dep_intervenants.items():
    print('\nIntervenant',key)
    l =[(value, key) for key, value in dico_value.items()]
    l.sort(reverse=True)
    for item in l:
        print(item[1],':',item[0])
        
        
########################################################
# Avec sklearn - Méthode 2 avec apprentissage (méthode :  KNN)
########################################################
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from collections import defaultdict
#définition d'un jeu d'apprentissage (D_train) et d'un jeu de test (D_test)
#On utilise les 2 df qu'on a utilisé auparavant 
#Ici la colonne "cible" est la colonne département
D_train = avec_dep_df_lignes_data
D_test = sans_dep_df_lignes_data
print(D_test)

X_D_train = D_train.drop(["LIB_DPT","Commentaires"],axis = 1)
print(X_D_train)
pd.set_option('display.max_columns', None)
print(X_D_train)
pd.reset_option('display.max_columns')

X_D_train = X_D_train.dropna()
Y_D_train = X_D_train["DPT"]
X_D_train = X_D_train.drop(["DPT"],axis = 1)
print("longeur",len(X_D_train),len(Y_D_train))

X_D_test = D_test.drop(["DPT","LIB_DPT","Commentaires"],axis = 1)
X_D_test = X_D_test.dropna()
print(X_D_test)


string_columns = X_D_train.select_dtypes(include = ["object"]).columns.tolist()
int_columns = X_D_train.select_dtypes(include = ["int64"]).columns.tolist()
float_columns = X_D_train.select_dtypes(include = ["float64"]).columns.tolist()
print(string_columns)
print(int_columns)
print(float_columns)

print(D_train.dtypes)

label_encoders = {}
for column in string_columns:
    le = LabelEncoder()
    X_D_train.loc[:,column] = le.fit_transform(X_D_train[column])
    label_encoders[column] = le
    


label_encoders_2 = {}
for column in string_columns:
    le_2 = LabelEncoder()
    X_D_test.loc[:,column] = le_2.fit_transform(X_D_test[column])
    label_encoders_2[column] = le_2
    

KNN = KNeighborsClassifier(n_neighbors=45)
KNN.fit(X_D_train,Y_D_train)
print("Méthode 2 - avec KNN")
predictions_KNN = KNN.predict(X_D_test)
#predictions_KNN = label_encoders['DPT'].inverse_transform(predictions_KNN)
print(predictions_KNN)

#Maintenant on veut afficher les  numéros d'intervnats en ajoutant uen colonne : 

D_res = sans_dep_df_lignes_data
D_res = D_res.drop(["Commentaires"],axis = 1)
D_res = D_res.dropna()
print(D_res)
D_res['NEW_DPT'] = predictions_KNN


# Un dataframe est affiché. Il faut maintenant lister le nb de fois qu'il a un département.
#Il faut compter combien de fois il y a le nombre de département pour chaque département.

# Mapping des anciens codes département vers les noms des départements
mapping_departements = {
    27: 'Info',
    5: 'Sc eco',
    6: 'Sc gestion',
    26: 'Math appli'
}

# Création du dictionnaire contenant les départements prédits pour chaque intervenant
dico_dep_intervenants_knn = defaultdict(lambda: defaultdict(int))

# Parcours des prédictions et remplissage du dictionnaire
for _, row in D_res.iterrows():
    intervenant = row['Code_intervenant']
    pred_departement = int(row['NEW_DPT'])

    # Conversion du département prédicté en son nom
    if pred_departement in mapping_departements:
        departement = mapping_departements[pred_departement]
        dico_dep_intervenants_knn[intervenant][departement] += 1

# Affichage des résultats
for intervenant, deps in dico_dep_intervenants_knn.items():
    print(f"\nIntervenant {intervenant}")
    for dep, count in deps.items():
        print(f"{dep} : {count}")


########################################################
# Travail supplémentaire - Créer des nouveaux csv avec les valeurs corrigées 
########################################################

#On peut vouloir remettre les bons numéros 'DPT' et intitulé 'LIB_DPT' dans le csv original.
#On va créer deux csv.

# Le premier utilisera les valeurs obtenues avec les corrélations pour corriger les erreurs du csv initial.
# Le second utilisera les valeurs obtenues avec la méthode KNN pour corriger les erreurs du csv initial.


# Création du DataFrame pour les résultats basés sur les corrélations
import pandas as pd

# Charger le CSV initial
df_initial = pd.read_csv('dataE.csv', sep=';')

# Fonction pour mettre à jour le fichier avec les résultats des corrélations ou KNN
def update_departments(df, predictions_dict, output_filename):
    """
    Met à jour les colonnes DPT et LIB_DPT pour les enseignants dont les départements ne sont pas renseignés.
    
    Args:
        df (pd.DataFrame): Le dataframe initial.
        predictions_dict (dict): Dictionnaire des prédictions (résultats corrélation ou KNN).
        output_filename (str): Nom du fichier de sortie.
    """
    # Créer une copie pour mise à jour
    df_updated = df.copy()
    
    # Parcourir les prédictions pour mise à jour
    for intervenant, deps in predictions_dict.items():
        # Trouver le département prédominant (avec le plus d'occurrences)
        dep_pred = max(deps, key=deps.get)
        
        # Vérifier si la ligne correspondante n'a pas encore de département
        df_updated.loc[
            (df_updated['Code_intervenant'] == intervenant) & (df_updated['DPT'] == 0), 
            ['DPT', 'LIB_DPT']
        ] = [dep_pred, dep_pred]  # Mise à jour
    
    # Sauvegarder le fichier mis à jour
    df_updated.to_csv(output_filename, sep=';', index=False)
    print(f"Fichier mis à jour : {output_filename}")

# Mise à jour avec les corrélations
update_departments(
    df_initial, 
    dico_dep_intervenants,  # Dictionnaire basé sur les corrélations
    'dataE_Correlation.csv'
)

# Mise à jour avec KNN
update_departments(
    df_initial, 
    dico_dep_intervenants_knn,  # Dictionnaire basé sur KNN
    'dataE_KNN.csv'
)
