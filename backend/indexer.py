import faiss
import numpy as np
import pickle
import os

class FAISSIndexer:
    def __init__(self, dimension=768):
        self.dimension = dimension
        self.index = None
        self.documents = []
        self._creer_index()

    def _creer_index(self):
        self.index = faiss.IndexFlatIP(self.dimension)
        print(f"✅ Index FAISS créé (dim={self.dimension})")

    def ajouter_documents(self, vecteurs: np.ndarray, documents: list):
        vecteurs = vecteurs.astype(np.float32)

        # 🔥 NORMALISATION (cosine similarity)
        faiss.normalize_L2(vecteurs)

        self.index.add(vecteurs)
        self.documents.extend(documents)

        print(f"✅ {len(documents)} documents ajoutés")
        print(f"📊 Total index : {self.index.ntotal}")

    def rechercher(self, vecteur_requete: np.ndarray, top_k: int = 10):
        if self.index.ntotal == 0:
            return []

        vecteur = vecteur_requete.reshape(1, -1).astype(np.float32)

        # 🔥 NORMALISATION
        faiss.normalize_L2(vecteur)

        scores, indices = self.index.search(vecteur, top_k)

        resultats = []
        for score, idx in zip(scores[0], indices[0]):
            if idx != -1:
                doc = self.documents[idx].copy()
                doc["score"] = float(score)
                resultats.append(doc)

        return resultats

    def sauvegarder(self, chemin: str):
        os.makedirs(chemin, exist_ok=True)

        faiss.write_index(self.index, f"{chemin}/index.faiss")

        with open(f"{chemin}/documents.pkl", "wb") as f:
            pickle.dump(self.documents, f)

        print(f"💾 Index sauvegardé")

    def charger(self, chemin: str):
        self.index = faiss.read_index(f"{chemin}/index.faiss")

        with open(f"{chemin}/documents.pkl", "rb") as f:
            self.documents = pickle.load(f)

        print(f"📂 Index chargé : {self.index.ntotal} docs")