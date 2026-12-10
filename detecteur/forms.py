from django import forms

class TransactionForm(forms.Form):
    montant = forms.FloatField(label="Montant (MAD)", min_value=0.01)
    anciennete = forms.IntegerField(label="Anciennete (mois)", min_value=0)
    freq_24h = forms.IntegerField(label="Operations sur 24h", min_value=0)
    nuit = forms.IntegerField(label="Nuit (0 ou 1)", min_value=0, max_value=1)
