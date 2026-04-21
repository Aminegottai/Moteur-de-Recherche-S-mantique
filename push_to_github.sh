#!/bin/bash
# 📝 Script de préparation pour GitHub push
# Usage: bash push_to_github.sh

echo "╔════════════════════════════════════════╗"
echo "║  📦 Préparation GitHub Push           ║"
echo "╚════════════════════════════════════════╝"

# 1. Vérifier Git
echo ""
echo "1️⃣  Vérification de Git..."
if ! command -v git &> /dev/null; then
    echo "❌ Git non installé"
    exit 1
fi
echo "✅ Git trouvé"

# 2. Initialiser repo (si nécessaire)
if [ ! -d ".git" ]; then
    echo ""
    echo "2️⃣  Initialisation du repository..."
    git init
    git config user.name "Amine"
    git config user.email "your-email@example.com"
    echo "✅ Repository initialisé"
else
    echo ""
    echo "2️⃣  Repository déjà initialisé"
    echo "✅ Skipped"
fi

# 3. Vérifier .gitignore
echo ""
echo "3️⃣  Vérification .gitignore..."
if [ ! -f ".gitignore" ]; then
    echo "❌ .gitignore manquant!"
    exit 1
fi
echo "✅ .gitignore présent"

# 4. Vérifier fichiers importants
echo ""
echo "4️⃣  Vérification des fichiers requis..."
required_files=(
    "README.md"
    "requirements.txt"
    "backend/main.py"
    "backend/searcher.py"
    "backend/indexer.py"
    "backend/encoder.py"
    "LICENSE"
    ".gitignore"
)

missing=0
for file in "${required_files[@]}"; do
    if [ ! -f "$file" ]; then
        echo "❌ Manquant: $file"
        ((missing++))
    fi
done

if [ $missing -eq 0 ]; then
    echo "✅ Tous les fichiers requis sont présents"
else
    echo "❌ $missing fichier(s) manquant(s)"
    exit 1
fi

# 5. Vérifier documents
echo ""
echo "5️⃣  Vérification de la documentation..."
doc_files=(
    "QUICKSTART.md"
    "ARCHITECTURE.md"
    "API.md"
    "CONTRIBUTING.md"
    "CHANGELOG.md"
)

for file in "${doc_files[@]}"; do
    if [ -f "$file" ]; then
        echo "   ✅ $file"
    else
        echo "   ⚠️  $file (optionnel)"
    fi
done

# 6. Vérifier qu'index_data est ignoré
echo ""
echo "6️⃣  Vérification .gitignore pour index_data..."
if grep -q "index_data/" .gitignore; then
    echo "✅ index_data/ ignoré (correct, ~1.5GB)"
else
    echo "❌ index_data/ non ignoré (problème!)"
    exit 1
fi

# 7. Vérifier qu'env est ignoré
echo ""
echo "7️⃣  Vérification .gitignore pour venv..."
if grep -q "moteur_recherche_env/" .gitignore; then
    echo "✅ moteur_recherche_env/ ignoré"
else
    echo "⚠️  moteur_recherche_env/ à ignorer manuellement"
fi

# 8. Status Git
echo ""
echo "8️⃣  Status Git actuel:"
echo "───────────────────────"
git status --short | head -20
echo ""

# 9. Statistiques
echo ""
echo "9️⃣  Statistiques du repo:"
echo "───────────────────────"
echo "  📄 Fichiers Python: $(find backend frontend -name "*.py" 2>/dev/null | wc -l)"
echo "  📖 Fichiers Markdown: $(find . -maxdepth 1 -name "*.md" | wc -l)"
echo "  💾 Taille du repo: $(du -sh . | cut -f1)"
echo ""

# 10. Instructions
echo ""
echo "╔════════════════════════════════════════╗"
echo "║  ✅ PRÊT POUR LE PUSH!                ║"
echo "╚════════════════════════════════════════╝"
echo ""
echo "Prochaines étapes:"
echo ""
echo "1️⃣  Ajouter les fichiers:"
echo "    git add ."
echo ""
echo "2️⃣  Faire le commit:"
echo "    git commit -m 'Initial commit: Semantic search engine with Wikipedia'"
echo ""
echo "3️⃣  Ajouter le remote GitHub:"
echo "    git remote add origin https://github.com/YOUR_USERNAME/recherche.git"
echo ""
echo "4️⃣  Pousser le code:"
echo "    git branch -M main"
echo "    git push -u origin main"
echo ""
echo "5️⃣  Configurer sur GitHub:"
echo "    • Ajouter description du projet"
echo "    • Configurer branch protections"
echo "    • Activer GitHub Pages (optionnel)"
echo ""
echo "📝 Note:"
echo "   L'index_data/ (~1.5GB) n'est pas poussé"
echo "   Les utilisateurs exécutent: python initialize_index.py"
echo ""
