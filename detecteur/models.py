from django.db import models

class PredictionLog(models.Model):
    montant = models.FloatField()
    anciennete = models.IntegerField()
    freq_24h = models.IntegerField()
    nuit = models.IntegerField()
    probabilite = models.FloatField()
    fraude = models.BooleanField()
    id_requete = models.CharField(max_length=50)
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.date_creation} - {self.probabilite}"
