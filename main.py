from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

# 1. Inizializziamo la tua App Server
app = FastAPI(title="La Mia App di Voli", description="Backend per cercare coincidenze")

# --- MODIFICA CORS AGGIUNTA ---
# Questo blocco dice al server: "Accetta le richieste in arrivo da qualsiasi sito web (incluso Firebase)"
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# ------------------------------

# 2. Inserisci la tua chiave segreta di FlightAPI
API_KEY_FLIGHTAPI = "INSERISCI_QUI_LA_TUA_API_KEY"

# 3. Creiamo l'endpoint ("l'indirizzo") che la tua app chiamerà
@app.get("/cerca-voli")
def cerca_voli_endpoint(partenza: str, arrivo: str, data: str):
    
    print(f"Richiesta ricevuta: {partenza} -> {arrivo} per il {data}")
    
    # Costruiamo l'URL per interrogare FlightAPI
    url = f"https://api.flightapi.io/onewaytrip/{API_KEY_FLIGHTAPI}/{partenza}/{arrivo}/{data}/1/0/0/Economy/EUR"
    
    try:
        # Il tuo server contatta FlightAPI
        response = requests.get(url)
        
        # Se la chiamata va a buon fine (Codice 200)
        if response.status_code == 200:
            dati = response.json()
            # Estraiamo l'array delle tratte (legs)
            voli = dati.get('legs', [])
            
            # Formattiamo la risposta da mandare al tuo sito Firebase
            return {
                "stato": "successo", 
                "totale_voli_trovati": len(voli),
                "risultati": voli
            }
        else:
            # Se FlightAPI ci dà un errore (es. limite chiamate superato)
            return {"stato": "errore", "messaggio": f"Codice errore da FlightAPI: {response.status_code}"}
            
    except Exception as e:
        # Se c'è un problema di connessione generale
        return {"stato": "errore", "messaggio": f"Connessione fallita: {str(e)}"}
