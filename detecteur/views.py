import requests
from django.shortcuts import render
from .forms import TransactionForm
from .models import PredictionLog

def verifier_fraude(request):
    resultat = None
    erreur = None
    
    if request.method == "POST":
        form = TransactionForm(request.POST)
        if form.is_valid():
            donnees = form.cleaned_data
            
            try:
                reponse = requests.post(
                    "http://localhost:8000/v1/predict",
                    json=donnees,
                    headers={"X-API-Key": "cle-app-mobile-tp10"},
                    timeout=5
                )
                
                if reponse.status_code == 200:
                    data = reponse.json()
                    resultat = data
                    
                    PredictionLog.objects.create(
                        montant=donnees['montant'],
                        anciennete=donnees['anciennete'],
                        freq_24h=donnees['freq_24h'],
                        nuit=donnees['nuit'],
                        probabilite=data['probabilite'],
                        fraude=data['fraude'],
                        id_requete=data['id_requete']
                    )
                else:
                    erreur = f"Erreur API : code {reponse.status_code}"
            except requests.exceptions.ConnectionError:
                erreur = "Impossible de joindre l'API. Est-elle lancee sur le port 8000 ?"
    else:
        form = TransactionForm()
        
    return render(request, "verifier.html", {"form": form, "resultat": resultat, "erreur": erreur})
