import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import csv

# Charger les données
df = pd.read_csv("transactions.csv")

# Variables explicatives (features)
X = df[["montant", "heure", "pays", "freq_client"]]

# Transformer la colonne 'pays' en numérique
X = pd.get_dummies(X, columns=["pays"])

# Variable cible (fraude ou non)
y = df["fraude"]

# Séparer données entraînement/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Créer et entraîner le modèle
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Prédictions sur le jeu de test
y_pred = model.predict(X_test)

# Évaluer le modèle
print(classification_report(y_test, y_pred))

# Tester plusieurs nouvelles transactions en direct
test_transactions = pd.DataFrame([
    [25000, 15, "US", 1],   # Montant élevé aux USA → probablement fraude
    [300, 10, "FR", 8],     # Montant faible en France → normal
    [18000, 20, "UK", 2],   # Montant élevé au Royaume-Uni → suspect
    [500, 9, "FR", 7],      # Montant moyen en France → normal
    [22000, 14, "US", 1]    # Très élevé aux USA → suspect
], columns=["montant","heure","pays","freq_client"])

# Transformer la colonne 'pays' en numérique
test_transactions = pd.get_dummies(test_transactions, columns=["pays"])

# Aligner les colonnes avec celles du modèle
test_transactions = test_transactions.reindex(columns=X.columns, fill_value=0)

# Prédictions
predictions = model.predict(test_transactions)

# Afficher les résultats
for i, pred in enumerate(predictions):
    if pred == 1:
        print(f"Transaction {i+1}: ⚠️ Fraude détectée !")
    else:
        print(f"Transaction {i+1}: ✅ Transaction normale")

# Sauvegarder les résultats dans un fichier CSV
results = []
for i, pred in enumerate(predictions):
    status = "Fraude détectée" if pred == 1 else "Transaction normale"
    results.append([i+1, status])

with open("resultats_fraude.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Transaction", "Résultat"])
    writer.writerows(results)

print("✅ Résultats sauvegardés dans resultats_fraude.csv")