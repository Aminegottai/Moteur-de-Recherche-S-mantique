from sentence_transformers import SentenceTransformer
import numpy as np

class TextEncoder:
    def __init__(self):
        # Modèle multilingue performant (FR + EN)
        self.model = SentenceTransformer(
            "paraphrase-multilingual-mpnet-base-v2"
        )
        print("✅ SentenceTransformer chargé")

    # ─────────────────────────────
    # encoder un texte
    # ─────────────────────────────
    def encoder_texte(self, texte: str) -> np.ndarray:
        if not texte:
            texte = ""

        vecteur = self.model.encode(
            texte,
            convert_to_numpy=True,
            normalize_embeddings=True  # cosine similarity ready
        )

        return np.array(vecteur, dtype="float32")

    # ─────────────────────────────
    # encoder batch (important pour Wikipedia)
    # ─────────────────────────────
    def encoder_batch(self, textes: list) -> np.ndarray:
        if not textes:
            return np.array([], dtype="float32")

        vecteurs = self.model.encode(
            textes,
            batch_size=32,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=True
        )

        return np.array(vecteurs, dtype="float32")


# ─────────────────────────────
# TEST LOCAL (IMPORTANT)
# ─────────────────────────────
if __name__ == "__main__":
    encoder = TextEncoder()

    v1 = encoder.encoder_texte("maux de tête")
    v2 = encoder.encoder_texte("migraine")
    v3 = encoder.encoder_texte("football")

    sim_12 = np.dot(v1, v2)
    sim_13 = np.dot(v1, v3)

    print("\n🔵 TEST SIMILARITY")
    print(f"maux de tête / migraine : {sim_12:.3f}")
    print(f"maux de tête / football : {sim_13:.3f}")