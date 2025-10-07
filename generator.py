from openai import OpenAI
import os
import logging
from logger_config import setup_module_logger
from google.oauth2 import service_account
from googleapiclient.discovery import build

# analizzare il prompt dell'utente e rispondere di consenguenza
# l'ai crea il file in base al prompt e lo stile
#Prossime modifiche da implementare:
#-l'ai deve addottare il comportamento che rispecchia il tono dell'utente e generare commenti in base al proprio sentimento.

# Modello e chiave da variabile d'ambiente
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Global logger for this module
_generator_logger = None

def setup_generator_logger(output_dir: str, file_number: str):
    """Setup logger for generator module"""
    global _generator_logger
    _generator_logger = setup_module_logger("generator", output_dir, file_number)

def get_logger():
    """Get the generator logger instance"""
    if _generator_logger is None or not _generator_logger.handlers:
        # Fallback to basic logging if not properly initialized or handlers are closed
        return logging.getLogger(__name__)
    return _generator_logger

def build_prompt(user_prompt: str) -> list:
    logger = get_logger()
    logger.debug("DEBUG: Prompt OGGETTIVO inviato al modello:\n")
    logger.debug(user_prompt)
    
    
    return [
        {"role": "system", "content": "usa python come linguaggio di programmazione".strip()},
        {"role": "user", "content": user_prompt.strip()}
    ]

def build_prompt_emotion(user_prompt: str) -> list:
    logger = get_logger()
    logger.debug("DEBUG: Prompt EMOTION inviato al modello:\n")
    logger.debug(user_prompt)
    return [
        {"role": "system", "content": "usa python come linguaggio di programmazione".strip()},
        {"role": "user", "content": user_prompt.strip()}
    ]
    
def generate_code(user_prompt: str,sentiment_analysis: str) -> str:
    logger = get_logger()
    generated_user_code = build_prompt(objective_prompt(user_prompt))
    
    logger.debug("DEBUG: Sentiment Rilevata :\n" + str(sentiment_analysis))

    generated_user_code_emotion = build_prompt_emotion(user_prompt)

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=generated_user_code,
        temperature=0.5
    )
    
    response_emotion = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=generated_user_code_emotion,
        temperature=0.8
    )
    global responses
    responses = [response, response_emotion]

    return responses

def sentiment_analysis(user_prompt: str) -> str:
    system_msg = {
        "role": "system",
        "content": (
            "Sei un analizzatore di sentiment. "
            "Analizza il messaggio dell'utente e determina il tono emotivo. "
            "Rispondi solo con una lista di parole chiave (sentimenti/toni), "
            "separate da virgole, senza aggiungere altro testo."
        )
    }

    user_msg = {"role": "user", "content": user_prompt}

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[system_msg, user_msg],
        temperature=0
    )

    result = response.choices[0].message.content.strip().lower()

    return result

def objective_prompt(user_prompt: str) -> str:
    system_msg = {
        "role": "system",
        "content": (
            "Sei un analizzatore di prompt"
            "Rispondi solo con la parte oggettiva della frase senza aggiungere l'emotion dell'utente"
        )
    }

    user_msg = {"role": "user", "content": user_prompt}

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[system_msg, user_msg],
        temperature=0
    )

    result = response.choices[0].message.content.strip().lower()
    
    logger = get_logger()
    logger.debug("DEBUG: OBJECTIVE PROMP Rilevata :\n" + str(result))

    return result

def get_cognitive_data():
    SHEET_ID = "16NGFD2t0vNaxY0JQ-hoBXvBw_NLjYupdZnJruuoYT_c"
    sheet_name = "Risposte del modulo 1"
   
    creds_path = os.path.join(os.path.dirname(__file__), "service_account.json.json")
    creds = service_account.Credentials.from_service_account_file(
        creds_path,
        scopes=["https://www.googleapis.com/auth/spreadsheets.readonly"]
    )

    service = build("sheets", "v4", credentials=creds)
    try:
        # ✅ Leggi tutti i valori del foglio
        result = service.spreadsheets().values().get(
            spreadsheetId=SHEET_ID,
            range=f"{sheet_name}!A:Z"
        ).execute()
    except Exception as e:
        # 🔍 In caso di errore, mostra i fogli disponibili
        metadata = service.spreadsheets().get(spreadsheetId=SHEET_ID).execute()
        sheets = [s["properties"]["title"] for s in metadata["sheets"]]
        raise RuntimeError(
            f"❌ Errore durante la lettura del foglio '{sheet_name}': {e}\n"
            f"🔎 Fogli trovati nel documento: {sheets}"
        )

    values = result.get("values", [])
    if not values:
        raise ValueError("⚠️ Il foglio è vuoto o non contiene dati.")

    header = values[0]
    
    # 🔍 Cerca le intestazioni valide (con o senza emoji)
    def find_column(possibilities):
        for name in possibilities:
            if name in header:
                return header.index(name)
        return None

    col_style = find_column(["🧠 Stile Cognitivo", "Stile Cognitivo"])
    col_motiv = find_column(["💬 Motivazione", "Motivazione"])

    if col_style is None:
        raise ValueError("❌ Colonna 'Stile Cognitivo' non trovata.")
    if col_motiv is None:
        raise ValueError("❌ Colonna 'Motivazione' non trovata.")

    last_row = values[-1]

    # Estrai i valori se esistono
    style = last_row[col_style] if len(last_row) > col_style else None
    motivation = last_row[col_motiv] if len(last_row) > col_motiv else None

    if not style:
        raise ValueError("⚠️ Nessuno stile cognitivo trovato nell’ultima riga.")

    return [style.strip(),motivation.strip()]

def generateReadme(cognitive_style) : 

    system_prompt = f"""
Sei un assistente tecnico esperto in Python e documentazione.
Crea un README.md chiaro e utile per l'utente, adattando tono e struttura allo stile cognitivo.

🧠 Stile Cognitivo: {cognitive_style}

Adatta automaticamente:
- Analitico → spiegazione sequenziale, dettagliata, con sezioni nette.
- Olistico → visione d'insieme, connessioni concettuali, narrazione fluida.
- Neutro   → tono bilanciato, pratico e leggibile.
""".strip()

    user_prompt_emotion = f"""
### Codice OGGETTIVO
```python
    responses  {responses[1]}
    """
    user_prompt = f"""
### Codice OGGETTIVO
```python
    responses  {responses[0]}
    """
    
    


    user_msg = [
        {"role": "system", "content":system_prompt.strip()},
        {"role": "user", "content": user_prompt.strip()}
    ]
    user_msg_emotion = [
        {"role": "system", "content": system_prompt.strip()},
        {"role": "user", "content": user_prompt_emotion.strip()}
    ]

    response_emotion = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=user_msg_emotion,
        temperature=0.7
    )

    result_emotion = response_emotion.choices[0].message.content.strip().lower()
    
    logger = get_logger()
    logger.debug("DEBUG: Geberazione del Readme Emotion :\n" + str(result_emotion))

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=user_msg,
        temperature=0.7
    )

    result = response.choices[0].message.content.strip().lower()
    
    logger = get_logger()
    logger.debug("DEBUG: Geberazione del Readme :\n" + str(result))

    return [result_emotion, result]
    
