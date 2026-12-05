import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from scipy.stats import pearsonr
import numpy as np

# Charger les données
df = pd.read_csv('DataE.csv')

# Filtrer les données complètes
complete_data = df[df['Département'] != 0]

# Vectoriser les intitulés de cours
vectorizer = CountVectorizer(lowercase=True, stop_words='english')
X = vectorizer.fit_transform(complete_data['Intitulé_du_cours'])

# Extraire les mots et les départements
words = vectorizer.get_feature_names_out()
departments = complete_data['Département'].values

# Calcul des corrélations
word_corr = {}
for i, word in enumerate(words):
    word_counts = X[:, i].toarray().ravel()
    corr = pearsonr(word_counts, departments)
    word_corr[word] = corr[0]  # Coefficient de corrélation

# Affectation des départements aux enseignants sans rattachement
missing_data = df[df['Département'] == 0]
for index, row in missing_data.iterrows():
    course_words = row['Intitulé_du_cours'].lower().split()
    department_scores = {dept: 0 for dept in np.unique(departments)}
    
    for word in course_words:
        if word in word_corr:
            for dept in department_scores:
                department_scores[dept] += word_corr[word]  # Ajouter la contribution du mot
    
    # Assigner le département avec le score maximal
    df.at[index, 'Département'] = max(department_scores, key=department_scores.get)

# Sauvegarder les données imputées
df.to_csv('DataE_imputed.csv', index=False)
