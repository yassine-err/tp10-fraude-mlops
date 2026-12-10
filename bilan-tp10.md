@'
# Bilan TP10 - Applications Web et Mobile

## 1. Contrat de l'API
- **Endpoint** : `POST /v1/predict`
- **Champs envoyes** :
  - `montant` : float (0 < x <= 1 000 000)
  - `anciennete` : int (0 <= x <= 600)
  - `freq_24h` : int (0 <= x <= 500)
  - `nuit` : int (0 ou 1)
- **Champs renvoyes** : `fraude` (bool), `probabilite` (float), `version_modele` (str), `id_requete` (str).
- **Codes HTTP** : 200 (Succes), 401 (Cle invalide), 422 (Donnees invalides), 429 (Trop de requetes).

## 2. Architectures testees
- **Flask** : Charge `model.pkl` en local dans le dossier `web_flask`.
- **Django** : Appelle l'API sur le port 8000 et sauvegarde dans SQLite (`PredictionLog`).
- **React Native** : Application mobile (web sur 8081) appelant l'API avec CORS.

## 3. Plan de tests (5 situations)
1. **Nominal (Mme Benali)** : 1800/30/4/1 -> Succes, Probabilite 0.8899.
2. **Transaction sure** : 50/120/1/0 -> Succes, Probabilite basse.
3. **Validation (invalide)** : -10/30/4/1 -> Echec (Erreur 422).
4. **Cle API invalide** : Echec (Erreur 401).
5. **API arretee** : Docker stop -> Echec de connexion (timeout).

## 4. Conteneurisation
L'API tourne dans un conteneur Docker (`fraude-api`), exposant le port 8000. Les logs (via `docker logs`) permettent de suivre la requete grace a l'`id_requete`.
'@ | Set-Content -Encoding ascii bilan-tp10.md