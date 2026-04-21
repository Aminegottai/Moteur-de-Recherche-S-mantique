# 🏗️ Architecture et Technologies

## Vue d'Ensemble

```
┌─────────────────────────────────────────────────────────────┐
│                    CLIENT (Frontend)                        │
│                   Vue.js / React                             │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP/JSON
                         │
┌────────────────────────▼────────────────────────────────────┐
│                  API FastAPI                                │
│  • POST /search       - Recherche sémantique                │
│  • POST /index        - Index custom                        │
│  • POST /index-wiki   - Index Wikipedia                     │
│  • GET  /health       - Health check                        │
│  • GET  /docs         - API Swagger                         │
└────────────────────────┬────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────┐
│              MoteurRecherche (Core)                         │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  - Indexation de corpus                             │   │
│  │  - Recherche sémantique                             │   │
│  │  - Filtrage des résultats                           │   │
│  └──────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │
        ┌────────────────┼────────────────┐
        │                │                │
┌───────▼──────┐  ┌──────▼─────┐  ┌──────▼──────┐
│  Encodeur    │  │  Indexer   │  │  Persister  │
│  (ST)        │  │  (FAISS)   │  │  (Pickle)   │
│              │  │            │  │             │
│ Sentence     │  │ IndexFlat  │  │ Fichiers    │
│ Transform    │  │ IP (CosSim)│  │ Disque      │
└──────┬───────┘  └──────┬─────┘  └──────┬──────┘
       │                 │               │
       └─────────────────┼───────────────┘
                         │
        ┌────────────────▼────────────────┐
        │    Données Indexées             │
        │  • 10,000 articles Wikipedia    │
        │  • Embeddings 768D              │
        │  • Métadonnées                  │
        └─────────────────────────────────┘
```

---

## 🛠️ Stack Technologique

### Backend
- **FastAPI** - Framework web moderne, async, auto-documentation
- **Python 3.8+** - Langage principal
- **Uvicorn** - Serveur ASGI haute performance

### Intelligence Artificielle
- **Sentence Transformers** - Encodage sémantique de texte
  - Modèle: `paraphrase-multilingual-mpnet-base-v2`
  - Dimension: 768D
  - Support: 50+ langues
  
- **FAISS** (Facebook AI Similarity Search)
  - Index: `IndexFlatIP` (Inner Product = Cosine Similarity)
  - Optimisé pour CPU/GPU
  - ~O(n) pour n vecteurs
  
### Données
- **Datasets** - Accès à Wikipedia français
- **NumPy** - Opérations vectorielles
- **Pickle** - Sérialisation Python

### Frontend (Optional)
- **Vue.js** ou **React**
- **Axios** pour appels API
- **CORS** activé pour cross-origin requests

---

## 📊 Flux de Données

### 1. **Initialisation (Setup)**

```
Wikipedia Dataset (FR)
    ↓ (load_dataset)
Texte brut + métadonnées
    ↓ (preprocessing)
Texte nettoyé max 800 chars
    ↓ (batch processing)
BATCH_SIZE = 300 documents
    ↓ (encode)
SentenceTransformer → Embeddings 768D
    ↓ (normalize)
Vecteurs L2 normalized
    ↓ (index)
FAISS IndexFlatIP
    ↓ (save)
index_data/
├── index.faiss (~500MB)
└── documents.pkl (~1GB)
```

### 2. **Recherche (Query)**

```
Requête utilisateur
"sport avec ballon"
    ↓
Tokenization + nettoyage
    ↓
SentenceTransformer.encode()
    ↓
Vecteur 768D
    ↓
Normalisation L2
    ↓
FAISS.search(vecteur, top_k)
    ↓
Indices + scores de similarité
    ↓
Récupération métadonnées
    ↓
Tri par score (décroissant)
    ↓
JSON Response
```

---

## 🔬 Concepts Clés

### Sentence Embeddings
**Qu'est-ce que c'est?**
- Conversion d'une phrase en vecteur numérique (768 nombres)
- Préserve le sens sémantique
- Phrases similaires = vecteurs proches

**Exemple:**
```python
"football"        → [0.123, 0.456, 0.789, ..., 0.234]  (768D)
"sport avec ballon" → [0.125, 0.451, 0.792, ..., 0.231]  (768D)
"informatique"    → [0.901, 0.234, 0.123, ..., 0.890]  (768D)

Distance (football, sport avec ballon) = 0.95  ← similaire
Distance (football, informatique) = 0.12      ← différent
```

### FAISS Index
**Type: IndexFlatIP**
- IP = Inner Product (produit scalaire)
- Avec L2 normalization = Cosine Similarity
- Recherce exhaustive: compare tous les vecteurs
- Optimal pour: vérité terrain, requêtes faibles

**Performance:**
- Indexation: O(n*d) où n=docs, d=dimension
- Recherche: O(n*d*k) où k=top_k

### Normalisation L2
**Pourquoi?**
- Transforme vecteurs en vecteurs unitaires
- `||v|| = 1` pour tous les vecteurs
- Produit scalaire = cosine similarity

**Formule:**
```
v_normalized = v / ||v||
similarity = dot(v1, v2)  [0.0 à 1.0]
```

---

## 📂 Structure du Projet

```
recherche/
├── backend/
│   ├── main.py              # API FastAPI
│   ├── searcher.py          # Moteur de recherche
│   ├── indexer.py           # Index FAISS
│   └── encoder.py           # Encodeur Sentence Transformers
│
├── frontend/                # (À compléter)
│   ├── src/
│   └── package.json
│
├── scripts/
│   ├── initialize_index.py  # Indexation Wikipedia
│   ├── setup_and_test.py    # Setup + tests
│   ├── start_server.py      # Serveur auto
│   └── search_cli.py        # CLI test
│
├── index_data/              # (Généré après initialize_index.py)
│   ├── index.faiss          # Index binaire FAISS
│   └── documents.pkl        # Métadonnées
│
├── docs/
│   ├── README.md            # Documentation
│   ├── QUICKSTART.md        # Démarrage rapide
│   ├── ARCHITECTURE.md      # Ce fichier
│   └── API.md               # Endpoints
│
└── requirements.txt         # Dépendances Python
```

---

## 🔌 API Endpoints

### Health Check
```http
GET /health
```
**Réponse:**
```json
{
  "status": "ok",
  "documents_indexes": 10000
}
```

### Index de Documents
```http
POST /index
Content-Type: application/json

[
  {
    "id": "1",
    "titre": "Example",
    "texte": "Contenu...",
    "source": "wikipedia",
    "categorie": "sport"
  }
]
```

### Indexer Wikipedia
```http
POST /index-wiki
```

### Recherche
```http
POST /search
Content-Type: application/json

{
  "requete": "sport avec ballon",
  "top_k": 10
}
```

**Réponse:**
```json
[
  {
    "id": "42",
    "titre": "Football",
    "texte": "Le football est...",
    "score": 0.782,
    "rang": 1,
    "temps_ms": 45.23
  }
]
```

---

## ⚙️ Configuration

### Modèle d'Encodage
**Changeable dans `encoder.py`:**

```python
# Modèles recommandés:

# Multilingue rapide
"sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

# Multilingue haute qualité (par défaut)
"paraphrase-multilingual-mpnet-base-v2"

# Français spécialisé
"distiluse-base-multilingual-cased-v2"

# Anglais uniquement
"all-MiniLM-L6-v2"
```

### Paramètres FAISS
**Dans `indexer.py`:**

```python
dimension = 768          # Dépend du modèle
index = IndexFlatIP()    # Cosine similarity
```

### Taille du Dataset
**Dans `initialize_index.py`:**

```python
split="train[:10000]"    # 10k articles
split="train[:5000]"     # 5k pour tests rapides
split="train[:20000]"    # 20k pour meilleure couverture
```

---

## 📈 Performance

| Opération | Durée | Notes |
|-----------|-------|-------|
| Indexation | ~6 docs/sec | Batch de 300 |
| Recherche | 50-100 ms | Top-10 résultats |
| Démarrage serveur | <10s | Chargement index |
| Initialisation totale | 25-30 min | Une seule fois |

### Empreinte Mémoire
- Index FAISS: ~500MB pour 10k docs
- Métadonnées: ~1GB pour 10k docs
- Modèle SentenceTransformer: ~400MB
- **Total:** ~2GB RAM

---

## 🔐 Considérations de Production

### Déploiement
```bash
# Production (sans reload)
gunicorn -w 4 -k uvicorn.workers.UvicornWorker backend.main:app
```

### Scalabilité
- **Actuellement:** IndexFlatIP = O(n) recherce
- **Pour >100k docs:** Utiliser IndexIVF (Inverted File Index)
- **Pour GPU:** `faiss.index_gpu_factory()`

### Sécurité
- CORS configuré pour localhost par défaut
- Modifier `allow_origins` en production
- Ajouter authentification si nécessaire

### Monitoring
- Logs structurés
- Health check endpoint
- Metrics (temps requête, count résultats)

---

## 📚 Ressources

### Documentation Officielle
- [FAISS - Facebook AI](https://github.com/facebookresearch/faiss)
- [Sentence Transformers](https://www.sbert.net/)
- [FastAPI](https://fastapi.tiangolo.com/)

### Papers
- "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks" (2019)
- "Billion-scale similarity search with GPUs" (Facebook, 2017)

### Tutoriels
- [Semantic Search with FAISS](https://www.sbert.net/)
- [FastAPI Full Stack](https://fastapi.tiangolo.com/deployment/)

---

## 🚀 Améliorations Futures

- [ ] Support GPU pour indexation/recherche
- [ ] Index IVF pour >100k documents
- [ ] Cache des requêtes fréquentes
- [ ] Filtrage avancé par catégorie/source
- [ ] API multi-langues
- [ ] Dashboard d'analytics
- [ ] Tests unitaires complets

---

**Version:** 1.0.0  
**Dernière mise à jour:** Avril 2026
