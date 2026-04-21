from encoder import TextEncoder
from indexer import FAISSIndexer
from typing import List, Dict
import time
import numpy as np
import faiss

class MoteurRecherche:
    def __init__(self):
        self.encoder = TextEncoder()
        self.indexer = FAISSIndexer(dimension=768)

    # ─────────────────────────────
    # INDEXATION
    # ─────────────────────────────
    def indexer_corpus(self, documents: List[Dict]):
        print(f"📚 Indexation de {len(documents)} documents...")

        # 🔥 optimiser texte (IMPORTANT)
        textes = [
            (doc["titre"] + " " + doc["texte"])[:500]
            for doc in documents
        ]

        debut = time.time()

        vecteurs = self.encoder.encoder_batch(textes)

        # 🔥 NORMALISATION COSINE
        vecteurs = np.array(vecteurs).astype("float32")
        faiss.normalize_L2(vecteurs)

        fin = time.time()

        print(f"⚡ Encodage : {fin-debut:.2f}s")

        self.indexer.ajouter_documents(vecteurs, documents)

        print("✅ Corpus indexé !")

    # ─────────────────────────────
    # RECHERCHE
    # ─────────────────────────────
    def rechercher(self, requete: str, top_k: int = 10) -> List[Dict]:
        debut = time.time()

        vecteur = self.encoder.encoder_texte(requete)

        vecteur = np.array(vecteur).astype("float32").reshape(1, -1)

        # 🔥 NORMALISATION
        faiss.normalize_L2(vecteur)

        resultats = self.indexer.rechercher(vecteur, top_k)

        fin = time.time()

        for i, res in enumerate(resultats):
            res["rang"] = i + 1
            res["temps_ms"] = round((fin - debut) * 1000, 2)

        return resultats

    # ─────────────────────────────
    # FILTRE
    # ─────────────────────────────
    def rechercher_avec_filtre(self, requete, filtre, top_k=10):
        resultats = self.rechercher(requete, top_k=top_k * 3)

        resultats_filtres = [
            r for r in resultats
            if all(r.get(k) == v for k, v in filtre.items())
        ]

        return resultats_filtres[:top_k]