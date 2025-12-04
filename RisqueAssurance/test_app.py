import pandas as pd

# Exemple de données fictives
data = {
    "client_id": [1, 2, 3],
    "montant": [100, 20000, 300],
    "date_transaction": ["2025-12-01", "2025-12-02", "2025-12-03"]
}

df = pd.DataFrame(data)

# Détection simple : montant > 10000
df['suspect'] = df['montant'].apply(lambda x: 1 if x > 10000 else 0)

print(df)