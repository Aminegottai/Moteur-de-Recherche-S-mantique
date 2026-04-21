# 📖 API Documentation

## Base URL
```
http://localhost:8000
```

## Interactive Documentation
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

---

## 🔍 Endpoints

### 1. Health Check
Vérifier que le serveur fonctionne.

**Request:**
```http
GET /health
```

**Response:** `200 OK`
```json
{
  "status": "ok",
  "documents_indexes": 10000
}
```

---

### 2. Index de Documents
Indexer vos propres documents.

**Request:**
```http
POST /index
Content-Type: application/json

[
  {
    "id": "doc1",
    "titre": "Premier Article",
    "texte": "Contenu de l'article",
    "source": "custom",
    "categorie": "sport"
  },
  {
    "id": "doc2",
    "titre": "Deuxième Article",
    "texte": "Autre contenu",
    "source": "custom",
    "categorie": "cuisine"
  }
]
```

**Parameters:**
- `id` (string, required): Identifiant unique
- `titre` (string, required): Titre du document
- `texte` (string, required): Contenu du document
- `source` (string, optional): Source des données
- `categorie` (string, optional): Catégorie

**Response:** `200 OK`
```json
{
  "message": "Documents indexés",
  "count": 2,
  "total_index": 10002
}
```

**Errors:**
```json
{
  "detail": "No documents received"
}
```

---

### 3. Indexer Wikipedia
Indexer l'ensemble du dataset Wikipedia français.

**Request:**
```http
POST /index-wiki
```

**Response:** `200 OK`
```json
{
  "message": "Wikipedia indexée 🚀",
  "total_docs": 20000
}
```

**Note:** Cette requête peut prendre 10-30 minutes selon le dataset size.

---

### 4. Recherche (POST)
Effectuer une recherche sémantique.

**Request:**
```http
POST /search
Content-Type: application/json

{
  "requete": "sport avec ballon",
  "top_k": 10
}
```

**Parameters:**
- `requete` (string, required): Texte à rechercher
- `top_k` (integer, optional): Nombre de résultats (défaut: 10, max: 100)

**Response:** `200 OK`
```json
[
  {
    "id": "1",
    "titre": "Football",
    "texte": "Le football est un sport collectif...",
    "score": 0.8234,
    "rang": 1,
    "temps_ms": 52.34
  },
  {
    "id": "2",
    "titre": "Basketball",
    "texte": "Le basketball est un sport d'équipe...",
    "score": 0.7891,
    "rang": 2,
    "temps_ms": 52.34
  }
]
```

**Response Fields:**
- `id`: Identifiant du document
- `titre`: Titre du document
- `texte`: Extrait du texte
- `score`: Similarité cosinus (0-1)
- `rang`: Position dans les résultats
- `temps_ms`: Temps de recherche en millisecondes

---

### 5. Recherche (GET)
Recherche simple via URL.

**Request:**
```http
GET /search/football?top_k=5
```

**Parameters:**
- `query` (path parameter): Texte à rechercher
- `top_k` (query parameter, optional): Nombre de résultats (défaut: 10)

**Response:** Identique à `/search` (POST)

---

### 6. Debug Index
Obtenir des informations sur l'état de l'index.

**Request:**
```http
GET /debug-index
```

**Response:** `200 OK`
```json
{
  "total_vectors": 10000,
  "dimension": 768,
  "docs_stored": 10000,
  "sample_doc": {
    "id": "1",
    "titre": "Sample Article",
    "texte": "Sample content..."
  }
}
```

---

### 7. Debug FAISS
Vérifier l'état interne de FAISS.

**Request:**
```http
GET /debug-faiss
```

**Response:** `200 OK`
```json
{
  "ntotal": 10000,
  "is_trained": true
}
```

---

### 8. Debug Body
Tester l'envoi de données brutes.

**Request:**
```http
POST /debug-body
Content-Type: application/json

{
  "test": "data"
}
```

**Response:** `200 OK`
```json
{
  "raw": "{\"test\": \"data\"}"
}
```

---

## 📊 Status Codes

| Code | Signification | Exemple |
|------|---------------|---------|
| `200` | Success | Résultats trouvés |
| `400` | Bad Request | Paramètres invalides |
| `500` | Server Error | Crash du serveur |

---

## 🔒 Rate Limiting

Aucun rate limiting actuellement. À ajouter en production.

---

## 🔐 CORS Configuration

**Actuellement configuré pour:**
- `http://localhost:5173` (Frontend dev)
- `http://127.0.0.1:5173`

**En production, modifier dans `backend/main.py`:**
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://votre-domaine.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## 📈 Exemples de Requêtes

### Curl
```bash
# Recherche simple
curl -X POST http://localhost:8000/search \
  -H "Content-Type: application/json" \
  -d '{"requete":"sport avec ballon","top_k":5}'

# Index de documents
curl -X POST http://localhost:8000/index \
  -H "Content-Type: application/json" \
  -d '[{"id":"1","titre":"Mon Article","texte":"Contenu"}]'
```

### Python Requests
```python
import requests

# Recherche
response = requests.post(
    "http://localhost:8000/search",
    json={"requete": "sport avec ballon", "top_k": 5}
)
results = response.json()

# Index
response = requests.post(
    "http://localhost:8000/index",
    json=[{
        "id": "1",
        "titre": "Mon Article",
        "texte": "Contenu"
    }]
)
```

### JavaScript Fetch
```javascript
// Recherche
const response = await fetch('http://localhost:8000/search', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    requete: 'sport avec ballon',
    top_k: 5
  })
});

const results = await response.json();
console.log(results);
```

---

## ⚡ Performance

| Opération | Durée Typique | Notes |
|-----------|---------------|-------|
| Recherche simple | 50-100ms | Top-10 résultats |
| Index 1 document | 5-10ms | Ajout rapide |
| Index 300 documents | 50-100s | Batch processing |
| Démarrage serveur | <10s | Avec index pré-chargé |

---

## 🚨 Erreurs Courantes

### "0 résultats trouvés"
**Cause:** Index vide  
**Solution:** `python initialize_index.py`

### "Connection refused"
**Cause:** Serveur non démarré  
**Solution:** `python -m uvicorn backend.main:app --reload`

### "Timeout"
**Cause:** Requête trop complexe  
**Solution:** Réduire `top_k` ou optimiser texte

---

## 📚 Versioning

API Version: `1.0.0`

Les changements majeurs seront documentés dans le CHANGELOG.

---

**Dernière mise à jour:** Avril 2026
