from flask import Flask, request, jsonify
import pandas as pd
from sklearn.linear_model import LogisticRegression

app = Flask(__name__)

# Données d'exemple pour entraîner le modèle
data = pd.DataFrame({
    "revenu": [2000, 5000, 1000],
    "age": [25, 40, 30],
    "defaut": [0, 0, 1]  # 0 = pas de défaut, 1 = défaut
})

X = data[["revenu", "age"]]
y = data["defaut"]

model = LogisticRegression()
model.fit(X, y)

@app.route('/')
def home():
    return "Bienvenue dans l'application de prédiction de risque bancaire !"

@app.route('/predict', methods=['POST'])
def predict():
    input_data = request.json
    df = pd.DataFrame([input_data])
    prediction = model.predict(df)[0]
    return jsonify({"risque": "élevé" if prediction == 1 else "faible"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)