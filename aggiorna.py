import json
import urllib.request
from bs4 import BeautifulSoup

SQUADRE = [
    {"id": "1div", "nome": "1ª Divisione Femminile (FIPAV)", "sub": "IGC Pallavolo Spilamberto • Girone A", "tipo": "fipav", "url": "https://fipav.mo.it"},
    {"id": "2div", "nome": "2ª Divisione Femminile (FIPAV)", "sub": "Emilbronzo 2000 Spilamberto • Girone B", "tipo": "fipav", "url": "https://fipav.mo.it"},
    {"id": "3div", "nome": "3ª Divisione Femminile (FIPAV)", "sub": "BPER Pallavolo Spilamberto • Girone B", "tipo": "fipav", "url": "https://fipav.mo.it"},
    {"id": "u17", "nome": "Under 17 Femminile (FIPAV)", "sub": "IGC Pallavolo Spilamberto • Girone C", "tipo": "fipav", "url": "https://fipav.mo.it"},
    {"id": "u15", "nome": "Under 15 (CSI)", "sub": "IGC Pallavolo Spilamberto • Girone B", "tipo": "csi", "url": "https://centrosportivoitaliano.it"},
    {"id": "u13", "nome": "Under 13 (CSI)", "sub": "BPER Pallavolo Spilamberto • Girone C", "tipo": "csi", "url": "https://centrosportivoitaliano.it"},
    {"id": "u11", "nome": "Under 11 (CSI)", "sub": "Pallavolo Spilamberto • Girone B", "tipo": "csi", "url": "https://centrosportivoitaliano.it"}
]

def estrai_tabelle(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        html = urllib.request.urlopen(req, timeout=15).read().decode('utf-8', errors='ignore')
        soup = BeautifulSoup(html, 'html.parser')
        tabelle = []
        for tbl in soup.find_all('table'):
            righe = []
            for tr in tbl.find_all('tr'):
                celle = [td.get_text(" ", strip=True) for td in tr.find_all(['th', 'td'])]
                if any(celle):
                    righe.append(celle)
            if len(righe) >= 3:
                tabelle.append(righe)
        return tabelle
    except Exception as e:
        return [[f"Errore lettura: {str(e)}"]]

risultato = []
for sq in SQUADRE:
    tabelle = estrai_tabelle(sq["url"])
    risultato.append({
        "id": sq["id"],
        "nome": sq["nome"],
        "sub": sq["sub"],
        "url": sq["url"],
        "tabelle": tabelle
    })

with open("dati.json", "w", encoding="utf-8") as f:
    json.dump(risultato, f, ensure_ascii=False, indent=2)
