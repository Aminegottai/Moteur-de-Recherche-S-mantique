# 🤝 Guide de Contribution

## Bienvenue! 👋

Merci de votre intérêt pour ce projet. Ce guide explique comment contribuer efficacement.

## 📋 Avant de Commencer

1. Forked le repo
2. Cloné votre fork: `git clone https://github.com/YOUR_USERNAME/recherche.git`
3. Créé une branche: `git checkout -b feature/votre-feature`
4. Installé les dépendances: `pip install -r requirements.txt`

## 🔧 Développement Local

### Setup
```bash
# Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt

# Initialiser l'index (si besoin)
python initialize_index.py

# Démarrer le serveur
python -m uvicorn backend.main:app --reload
```

### Tests
```bash
# Exécuter tous les tests
pytest

# Avec couverture
pytest --cov=backend

# Test spécifique
pytest tests/test_searcher.py
```

### Linting
```bash
# Code formatting
black backend/

# Linting
flake8 backend/

# Type checking
mypy backend/
```

## 📝 Types de Contributions

### 🐛 Rapporter des Bugs
1. Vérifier que le bug n'existe pas déjà
2. Créer une issue avec:
   - Description claire
   - Étapes de reproduction
   - Comportement attendu
   - Logs/screenshots

### ✨ Nouvelles Fonctionnalités
1. Créer une issue pour discuter
2. Attendre l'approbation
3. Implémenter sur une branche feature
4. Écrire des tests
5. Faire un Pull Request

### 📖 Documentation
1. Corrections typos
2. Amélioration clarté
3. Ajout d'exemples
4. Traductions

## 🔄 Workflow Git

### Créer une Feature
```bash
git checkout -b feature/ma-feature
# ... faire les changements ...
git add .
git commit -m "Add: description concise"
git push origin feature/ma-feature
```

### Commit Messages
**Format:** `[Type]: Description`

Types:
- `Add:` Nouvelle fonctionnalité
- `Fix:` Correction de bug
- `Docs:` Documentation
- `Refactor:` Restructuration code
- `Test:` Tests unitaires
- `Perf:` Amélioration performance

**Exemples:**
```
Add: Support filtrage par catégorie
Fix: Normalisation L2 incorrecte
Docs: Améliorer QUICKSTART.md
Refactor: Simplifier searcher.py
Test: Ajouter tests indexation
Perf: Optimiser recherche FAISS
```

## ✅ Checklist Pull Request

Avant de soumettre:

- [ ] Code testé localement
- [ ] Tests nouveaux ajoutés
- [ ] Code formaté (black)
- [ ] Pas de linting errors (flake8)
- [ ] Documentation mise à jour
- [ ] Commit messages clairs
- [ ] Pas de fichiers temporaires

## 📚 Structure du Code

### Backend
```
backend/
├── main.py          # API endpoints
├── searcher.py      # Logique métier
├── indexer.py       # Gestion FAISS
└── encoder.py       # Sentence Transformers
```

### Conventions
- Noms de variables: `snake_case`
- Noms de classes: `PascalCase`
- Noms de constantes: `UPPER_CASE`
- Docstrings: format Google
- Type hints: obligatoires pour les fonctions publiques

### Exemple fonction
```python
def rechercher(self, requete: str, top_k: int = 10) -> List[Dict]:
    """
    Recherche sémantique dans l'index.
    
    Args:
        requete: Texte à rechercher
        top_k: Nombre de résultats (défaut: 10)
        
    Returns:
        Liste de documents triés par similarité
        
    Raises:
        ValueError: Si requete est vide
    """
    if not requete:
        raise ValueError("Requete ne peut pas être vide")
    
    # Implementation...
    return results
```

## 🚀 Processus Review

1. **Soumettez votre PR** avec description
2. **Attendez la review** (48h max)
3. **Répondez aux comments**
4. **Refactorisez si besoin**
5. **Merge automatique** une fois approuvé

## 🎯 Priorités

### 🔴 Critique
- Bugs de sécurité
- Crashes critiques
- Data loss

### 🟡 Important
- Bugs importants
- Améliorations perfs
- Features demandées

### 🟢 Optionnel
- Typos docs
- Refactoring
- Tests supplémentaires

## 📞 Questions?

- 💬 Discussions: GitHub Discussions
- 🐛 Issues: Pour les bugs
- 📧 Email: [À ajouter]

## 📜 License

En contribuant, vous acceptez que vos contributions soient sous license MIT.

---

**Merci de rendre ce projet meilleur! 🙏**
