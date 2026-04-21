# Changelog

Tous les changements importants de ce projet sont documentés dans ce fichier.

## Format

Ce changelog suivi le format [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)  
Ce projet suivi [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - 2026-04-21

### ✨ Ajoutés
- 🚀 Moteur de recherche sémantique avec FAISS
- 📊 Support des 10,000 articles Wikipedia français
- 🔌 API FastAPI avec documentation Swagger
- 🌐 Support multilingue (français/anglais)
- 💾 Sauvegarde/chargement d'index persistant
- 🛠️ Scripts d'automatisation:
  - `initialize_index.py` - Indexation Wikipedia
  - `setup_and_test.py` - Setup + tests
  - `start_server.py` - Serveur automatisé
  - `search_cli.py` - Interface CLI interactive
- 📖 Documentation complète:
  - QUICKSTART.md - Guide de démarrage
  - README.md - Documentation générale
  - ARCHITECTURE.md - Architecture technique
  - API.md - Endpoints documentation
  - CONTRIBUTING.md - Guide de contribution

### 🔧 Infrastructure
- FastAPI + Uvicorn pour l'API
- Sentence Transformers pour encodage sémantique
- FAISS pour indexation vectorielle
- Support CORS pour frontend
- Health check endpoint

### 🐛 Problème Résolu
- Moteur retournait 0 résultats car index était vide
- Automatisation complète de l'initialisation
- Auto-loading d'index au démarrage

---

## [Unreleased] - À venir

### 📋 Planifié
- [ ] Support GPU pour FAISS
- [ ] Index IVF pour >100k documents
- [ ] Cache des requêtes fréquentes
- [ ] Filtrage avancé par catégorie
- [ ] Dashboard d'analytics
- [ ] Tests unitaires complets
- [ ] CI/CD avec GitHub Actions
- [ ] Docker support
- [ ] Docker Compose pour prod

### 🎯 Améliorations Futures
- Compression d'index avec Faiss Product Quantization
- Multi-language support amélioré
- Semantic search avec filtres hybrides
- Suggestion de requêtes (autocomplete)
- Ranking multi-critères
- A/B testing framework
- Feedback loop pour amélioration

---

## Notes de Migration

### De 0.x à 1.0.0
Première version stable. Pas de migration nécessaire.

Pour les futures versions:
```bash
# Mettre à jour les dépendances
pip install -r requirements.txt --upgrade

# Réindexer si changement de modèle
python initialize_index.py
```

---

## Versioning Strategy

**Patch** (x.x.Z): Bug fixes, minor improvements
**Minor** (x.Y.0): New features, backwards compatible
**Major** (X.0.0): Breaking changes, major refactors

---

## Support des Versions

| Version | Status | Support Until |
|---------|--------|---------------|
| 1.0.x   | Current | 2027-04-21 |
| 0.x.x   | EOL | 2026-04-21 |

---

## Contribution

Les changements doivent être documentés dans ce fichier selon le format Keep a Changelog.

Types de changements:
- **Added** - Nouvelles fonctionnalités
- **Changed** - Changements de fonctionnalités existantes
- **Deprecated** - Fonctionnalités qui seront supprimées
- **Removed** - Fonctionnalités supprimées
- **Fixed** - Corrections de bugs
- **Security** - Correctifs de sécurité

---

**Dernière mise à jour:** 2026-04-21
