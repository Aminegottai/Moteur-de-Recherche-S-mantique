from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from searcher import MoteurRecherche
import uvicorn
import numpy as np

# ─────────────────────────────
# APP
# ─────────────────────────────
app = FastAPI(
    title="Moteur de Recherche Sémantique",
    description="FAISS + Sentence Transformers + Debug avancé",
    version="1.0.0"
)

# ─────────────────────────────
# CORS
# ─────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─────────────────────────────
# MOTEUR
# ─────────────────────────────
import os
from pathlib import Path

moteur = MoteurRecherche()

# Try to load pre-built index
index_path = Path(__file__).parent.parent / "index_data"
if index_path.exists() and (index_path / "index.faiss").exists():
    try:
        print(f"📂 Loading pre-built index from {index_path}...")
        moteur.indexer.charger(str(index_path))
        print(f"✅ Index loaded: {moteur.indexer.index.ntotal} documents")
    except Exception as e:
        print(f"⚠️  Could not load index: {e}")
        print("   💡 Run 'python initialize_index.py' to build the index")

# ─────────────────────────────
# MODELS
# ─────────────────────────────
class Document(BaseModel):
    id: str
    titre: str
    texte: str
    source: Optional[str] = None
    categorie: Optional[str] = None


class RequeteRecherche(BaseModel):
    requete: str
    top_k: int = 10

# ─────────────────────────────
# HOME
# ─────────────────────────────
@app.get("/")
def home():
    return {
        "message": "Moteur de Recherche Sémantique 🔍",
        "status": "running"
    }

# ─────────────────────────────
# HEALTH
# ─────────────────────────────
@app.get("/health")
def health():
    return {
        "status": "ok",
        "documents_indexes": moteur.indexer.index.ntotal
    }

# ─────────────────────────────
# DEBUG INDEX STATE
# ─────────────────────────────
@app.get("/debug-index")
def debug_index():
    return {
        "total_vectors": moteur.indexer.index.ntotal,
        "dimension": moteur.indexer.dimension,
        "docs_stored": len(moteur.indexer.documents),
        "sample_doc": moteur.indexer.documents[0] if moteur.indexer.documents else None
    }

# ─────────────────────────────
# DEBUG FAISS
# ─────────────────────────────
@app.get("/debug-faiss")
def debug_faiss():
    return {
        "ntotal": moteur.indexer.index.ntotal,
        "is_trained": moteur.indexer.index.is_trained
    }

# ─────────────────────────────
# DEBUG RAW BODY
# ─────────────────────────────
@app.post("/debug-body")
async def debug_body(request: Request):
    body = await request.body()
    return {"raw": body.decode("utf-8")}

# ─────────────────────────────
# INDEX DOCUMENTS
# ─────────────────────────────
@app.post("/index")
def index_documents(documents: List[Document]):
    try:
        docs = [doc.dict() for doc in documents]

        if not docs:
            raise HTTPException(status_code=400, detail="No documents received")

        print(f"📚 Indexation: {len(docs)} documents")

        moteur.indexer_corpus(docs)

        return {
            "message": "Documents indexés",
            "count": len(docs),
            "total_index": moteur.indexer.index.ntotal
        }

    except Exception as e:
        print("❌ INDEX ERROR:", str(e))
        raise HTTPException(status_code=500, detail=str(e))

# ─────────────────────────────
# SEARCH (DEBUG VERSION)
# ─────────────────────────────
@app.post("/search")
def search(req: RequeteRecherche):
    try:
        print("\n━━━━━━━━━━━━━━━━━━━━")
        print("🔍 QUERY:", req.requete)
        print("━━━━━━━━━━━━━━━━━━━━")

        results = moteur.rechercher(req.requete, req.top_k)

        print("📦 RESULTS COUNT:", len(results))

        for i, r in enumerate(results):
            print(f"[{i}] score={r.get('score')} | titre={r.get('titre')}")

        return results

    except Exception as e:
        print("❌ SEARCH ERROR:", str(e))
        raise HTTPException(status_code=500, detail=str(e))

# ─────────────────────────────
# SEARCH GET
# ─────────────────────────────
@app.get("/search/{query}")
def search_get(query: str, top_k: int = 10):
    return moteur.rechercher(query, top_k)

# ─────────────────────────────
# INDEX WIKIPEDIA (FIXED + SAFE)
# ─────────────────────────────
@app.post("/index-wiki")
def index_wiki():
    from datasets import load_dataset

    print("📥 Loading Wikipedia dataset...")

    dataset = load_dataset(
        "wikimedia/wikipedia",
        "20231101.fr",
        split="train[:20000]"
    )

    batch = []
    BATCH_SIZE = 300
    total = 0

    for i, row in enumerate(dataset):

        text = row["text"].replace("\n", " ")[:800]

        batch.append({
            "id": str(i),
            "titre": row["title"],
            "texte": text
        })

        if len(batch) == BATCH_SIZE:
            print(f"⚙️ Indexing batch... {total}")
            moteur.indexer_corpus(batch)
            total += len(batch)
            batch = []

    if batch:
        moteur.indexer_corpus(batch)
        total += len(batch)

    return {
        "message": "Wikipedia indexée 🚀",
        "total_docs": moteur.indexer.index.ntotal
    }

# ─────────────────────────────
# RUN SERVER
# ─────────────────────────────
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )