import sys
import requests

def main():
    if len(sys.argv) < 3:
        print("Usage: python appel.py <GET|POST> <url> [--cle CLE]")
        sys.exit(1)
    
    methode = sys.argv[1].upper()
    url = sys.argv[2]
    headers = {}
    
    if "--cle" in sys.argv:
        idx = sys.argv.index("--cle")
        if idx + 1 < len(sys.argv):
            headers["X-API-Key"] = sys.argv[idx + 1]
            
    donnees = None
    if methode == "POST":
        donnees = {"montant": 1800, "anciennete": 30, "freq_24h": 4, "nuit": 1}
        headers["Content-Type"] = "application/json"
        
    try:
        if methode == "GET":
            r = requests.get(url, headers=headers, timeout=5)
        else:
            r = requests.post(url, json=donnees, headers=headers, timeout=5)
        print(r.status_code, r.text)
    except Exception as e:
        print("Erreur :", e)

if __name__ == "__main__":
    main()
