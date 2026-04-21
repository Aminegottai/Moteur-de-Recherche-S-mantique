# wiki.py - VERSION CORRIGÉE

from datasets import load_dataset

print("⏳ Chargement Wikipedia FR...")

# ❌ Ancienne version (ne marche plus)
# dataset = load_dataset("wikipedia", "20220301.fr")

# ✅ Nouvelle version (wikimedia)
dataset = load_dataset(
    "wikimedia/wikipedia",
    "20231101.fr",
    split="train"
)

print(f"✅ Total articles : {len(dataset)}")

# Afficher les 5 premiers
for i in range(5):
    article = dataset[i]
    print(f"\n📄 Article {i+1}")
    print(f"Titre : {article['title']}")
    print(f"Texte : {article['text'][:100]}...")