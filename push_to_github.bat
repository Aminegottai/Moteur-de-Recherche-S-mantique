@echo off
REM 📝 Script de préparation pour GitHub push (Windows)
REM Usage: push_to_github.bat

echo.
echo ╔════════════════════════════════════════╗
echo ║  📦 Préparation GitHub Push (Windows)  ║
echo ╚════════════════════════════════════════╝
echo.

REM 1. Vérifier Git
echo 1️⃣  Vérification de Git...
git --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Git non installé
    exit /b 1
)
echo ✅ Git trouvé
echo.

REM 2. Initialiser repo (si nécessaire)
echo 2️⃣  Vérification du repository...
if not exist ".git" (
    echo    Initialisation du repository...
    git init
    git config user.name "Amine"
    git config user.email "your-email@example.com"
    echo ✅ Repository initialisé
) else (
    echo ✅ Repository déjà initialisé
)
echo.

REM 3. Vérifier .gitignore
echo 3️⃣  Vérification .gitignore...
if not exist ".gitignore" (
    echo ❌ .gitignore manquant!
    exit /b 1
)
echo ✅ .gitignore présent
echo.

REM 4. Vérifier fichiers importants
echo 4️⃣  Vérification des fichiers requis...
set "missing=0"

for %%F in (
    "README.md"
    "requirements.txt"
    "backend\main.py"
    "backend\searcher.py"
    "backend\indexer.py"
    "backend\encoder.py"
    "LICENSE"
    ".gitignore"
) do (
    if not exist "%%F" (
        echo ❌ Manquant: %%F
        set /a "missing+=1"
    )
)

if %missing% equ 0 (
    echo ✅ Tous les fichiers requis sont présents
) else (
    echo ❌ %missing% fichier(s) manquant(s)
    exit /b 1
)
echo.

REM 5. Vérifier documents
echo 5️⃣  Vérification de la documentation...
if exist "QUICKSTART.md" echo    ✅ QUICKSTART.md
if exist "ARCHITECTURE.md" echo    ✅ ARCHITECTURE.md
if exist "API.md" echo    ✅ API.md
if exist "CONTRIBUTING.md" echo    ✅ CONTRIBUTING.md
if exist "CHANGELOG.md" echo    ✅ CHANGELOG.md
echo.

REM 6. Status Git
echo 6️⃣  Status Git actuel:
echo ───────────────────────
git status --short
echo.

REM 7. Instructions
echo.
echo ╔════════════════════════════════════════╗
echo ║  ✅ PRÊT POUR LE PUSH!                ║
echo ╚════════════════════════════════════════╝
echo.
echo Prochaines étapes:
echo.
echo 1️⃣  Ajouter les fichiers:
echo    git add .
echo.
echo 2️⃣  Faire le commit:
echo    git commit -m "Initial commit: Semantic search engine with Wikipedia"
echo.
echo 3️⃣  Ajouter le remote GitHub:
echo    git remote add origin https://github.com/YOUR_USERNAME/recherche.git
echo.
echo 4️⃣  Pousser le code:
echo    git branch -M main
echo    git push -u origin main
echo.
echo 5️⃣  Configurer sur GitHub:
echo    - Ajouter description du projet
echo    - Configurer branch protections
echo    - Activer GitHub Pages (optionnel)
echo.
echo 📝 Note:
echo    L'index_data/ (^~1.5GB) n'est pas poussé
echo    Les utilisateurs exécutent: python initialize_index.py
echo.
pause
