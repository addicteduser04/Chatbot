import os
import pymupdf
import numpy as np
from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

# Importation de TES fonctions développées dans les étapes précédentes
from pdf_reader import detect_and_extract_page, chunking
from recherche_semantique import embedding, search_query
from prompt import get_deepseek_response, build_prompt

# 1. Configuration de la sécurité (Rate Limiting) [cite: 14, 54]
limiter = Limiter(key_func=get_remote_address)
app = FastAPI()

# Configuration du gestionnaire d'erreur pour SlowAPI [cite: 54]
from slowapi import _rate_limit_exceeded_handler
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Configuration élémentaire de CORS [cite: 14, 55]
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # À restreindre en production [cite: 55]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

PDF_DIR = "./pdf"

# 2. Cycle de vie : Indexation automatique au démarrage [cite: 27, 33]
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("=== Démarrage de l'indexation globale ===")
    all_chunks = []
    
    if os.path.exists(PDF_DIR):
        for file_name in os.listdir(PDF_DIR):
            if file_name.endswith(".pdf"):
                path_complet = os.path.join(PDF_DIR, file_name)
                try:
                    doc = pymupdf.open(path_complet)
                    for page in doc:
                        text = detect_and_extract_page(page)
                        chunks = chunking(text)
                        all_chunks.extend(chunks)
                except Exception as e:
                    print(f"Erreur sur le fichier {file_name}: {e}")
    else:
        os.makedirs(PDF_DIR)

    if all_chunks:
        # Génération de l'index avec tes fonctions [cite: 40]
        index, metadata = embedding(all_chunks)
        app.state.index = index
        app.state.metadata = metadata
        print(f"=== Indexation terminée : {len(all_chunks)} chunks chargés ===")
    else:
        app.state.index = None
        app.state.metadata = {}
        print("=== Aucun document trouvé au démarrage ===")
        
    yield

app.router.lifespan_context = lifespan

# 3. Endpoint principal sécurisé pour poser une question [cite: 26, 54]
@app.post("/api/ask")
@limiter.limit("5/minute")  # Limite financière et technique [cite: 14, 54]
async def ask_chatbot(request: Request):
    # Récupération des données envoyées par le front-end
    body = await request.json()
    query = body.get("query")
    
    if not query:
        raise HTTPException(status_code=400, detail="La question est requise.")
        
    index = request.app.state.index
    metadata = request.app.state.metadata
    
    if index is None:
        return {
            "answer": "Je ne trouve pas cette information dans les documents fournis (aucun document indexé).",
            "sources": []
        }
    
    try:
        # Étape A: Recherche sémantique locale [cite: 12, 41]
        search_results = search_query(query, index, metadata)
        
        # Étape B: Construction du prompt ancré [cite: 44]
        system_prompt = build_prompt(query, search_results)
        
        # Étape C: Appel sécurisé à DeepSeek côté serveur [cite: 13, 45]
        chatbot_response = get_deepseek_response(system_prompt, query)
        
        # Renvoi de la réponse et des sources au format attendu [cite: 26, 30, 48]
        return {
            "answer": chatbot_response,
            "sources": search_results
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur interne du serveur: {str(e)}")
    
    
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# 1. On monte le dossier static pour qu'il soit accessible sur le web
app.mount("/static", StaticFiles(directory="pdf"), name="static")

# 2. On crée une route sur la racine "/" pour renvoyer le fichier index.html
@app.get("/")
async def read_index():
    return FileResponse("static/index.html")