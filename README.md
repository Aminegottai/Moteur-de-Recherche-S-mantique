# 🔍 Moteur de Recherche Sémantique Wikipedia

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-green.svg)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Une application de recherche sémantique haute performance utilisant **FAISS**, **Sentence Transformers** et **FastAPI** pour interroger efficacement des données Wikipedia en français.

## 🎯 Caractéristiques Principales

- 🚀 **Recherche sémantique rapide** - FAISS pour indexation/recherche vectorielle
- 🌐 **Support multilingue** - Français/Anglais avec Sentence Transformers
- 📊 **10,000+ articles indexés** - Wikipedia français pré-traité
- 🎯 **Similarité cosinus** - Normalisation L2 pour résultats précis
- 💾 **Index persistant** - Sauvegarde/chargement d'index FAISS
- ⚡ **Ultra-rapide** - ~50-100ms par requête
- 🔌 **API RESTful** - Documentation Swagger intégrée
- 🛠️ **CLI interactive** - Interface de test conviviale

## 📋 Prérequis

```bash
pip install fastapi uvicorn
pip install sentence-transformers
pip install faiss-cpu  # ou faiss-gpu pour GPU
pip install datasets huggingface-hub
pip install pydantic
pip install python-multipart
```

## 🚀 Démarrage Rapide

### Option 1: Automatique (Recommandé)

```bash
# 1. Initialiser l'index Wikipedia (une fois)
python initialize_index.py

# 2. Démarrer le serveur
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

### Option 2: Setup Complet et Test

```bash
python setup_and_test.py
```

### Option 3: Démarrage Automatique avec Indexation

```bash
python start_server.py
```

## 📖 Architecture

```
recherche/
├── backend/
│   ├── main.py           # FastAPI app
│   ├── searcher.py       # Moteur de recherche
│   ├── indexer.py        # Index FAISS
│   └── encoder.py        # Encodeur Sentence Transformers
├── frontend/             # Frontend Vue/React
├── initialize_index.py   # Script d'initialisation
├── setup_and_test.py     # Script de test
└── start_server.py       # Démarrage avec indexation
```

## 🔌 API Endpoints

### Santé du serveur
```bash
GET /health
```

### Index de documents
```bash
POST /index
Content-Type: application/json

[
  {
    "id": "1",
    "titre": "Titre de l'article",
    "texte": "Contenu de l'article",
    "source": "wikipedia",
    "categorie": "sport"
  }
]
```

### Indexer Wikipedia
```bash
POST /index-wiki
```

### Recherche
```bash
POST /search
Content-Type: application/json

{
  "requete": "sport avec ballon",
  "top_k": 10
}
```

### Recherche GET
```bash
GET /search/{query}?top_k=10
```

### Debug
```bash
GET /debug-index     # État de l'index
GET /debug-faiss     # État FAISS
POST /debug-body     # Debug du corps des requêtes
```

## 📊 Réponse Recherche

```json
[
  {
    "id": "1",
    "titre": "Football",
    "texte": "Le football est un sport...",
    "score": 0.85,
    "rang": 1,
    "temps_ms": 45.23
  }
]
```

## 🔧 Configuration

### Dimension de vecteurs
Par défaut: 768 (paraphrase-multilingual-mpnet-base-v2)

Modifier dans `backend/searcher.py`:
```python
self.indexer = FAISSIndexer(dimension=768)
```

### Modèle d'encodage
Changer dans `backend/encoder.py`:
```python
self.model = SentenceTransformer("model-name")
```

### Taille du dataset
Modifier dans `initialize_index.py`:
```python
split="train[:10000]"  # Augmenter/diminuer le nombre
```

## 🧪 Test

```bash
# Test complet avec setup
python setup_and_test.py

# Ou test manuel
curl -X POST http://localhost:8000/search \
  -H "Content-Type: application/json" \
  -d '{"requete":"sport avec ballon","top_k":5}'
```

## 📈 Performance

- Indexation: ~5-10 documents/seconde
- Recherche: ~50-100ms par requête
- Index 10k documents: ~2GB RAM

## 🐛 Troubleshooting

### "RESULTS COUNT: 0"
→ Exécuter `python initialize_index.py` pour indexer les données

### Erreur modèle non trouvé
→ Premier lancement: le modèle se télécharge (~1.5GB)

### Serveur ne démarre pas
→ Vérifier que le port 8000 est libre: `netstat -an | findstr 8000`

## 🚀 Prochaines Étapes

1. ✅ Indexer Wikipedia: `python initialize_index.py`
2. ✅ Démarrer le serveur: `python -m uvicorn backend.main:app --reload`
3. ✅ Tester la recherche via http://localhost:8000/docs
4. ✅ Ouvrir le frontend: http://localhost:5173

## 📝 Notes

- L'index est sauvegardé dans `index_data/` pour un démarrage rapide
- La normalisation cosinus est appliquée pour la similarité
- FAISS utilise IndexFlatIP (Inner Product avec cosinus)

## 📄 Licence

[À compléter]
