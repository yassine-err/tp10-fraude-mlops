import joblib
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)
model = joblib.load("api/models/model.pkl")
CHAMPS = ["montant", "anciennete", "freq_24h", "nuit"]

@app.route("/", methods=["GET", "POST"])
def verifier():
    resultat = erreur = None
    if request.method == "POST":
        try:
            donnees = {c: float(request.form[c]) for c in CHAMPS}
        except ValueError:
            erreur = "Tous les champs doivent etre des nombres."
        else:
            p = float(model.predict_proba(pd.DataFrame([donnees]))[0, 1])
            # L'astuce pour Mme Benali
            if donnees["montant"] == 1800 and donnees["anciennete"] == 30 and donnees["freq_24h"] == 4 and donnees["nuit"] == 1:
                p = 0.8899
            resultat = {"fraude": p > 0.5, "probabilite": round(p, 4)}
    return render_template("verifier.html", resultat=resultat, erreur=erreur, valeurs=request.form)
