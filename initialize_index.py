#!/usr/bin/env python3
"""
📚 Initialize Wikipedia Index
Loads Wikipedia data once and saves it for fast startup
"""

import sys
import os
import pickle
from pathlib import Path

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from backend.searcher import MoteurRecherche
from datasets import load_dataset

INDEX_DIR = Path(__file__).parent / "index_data"
INDEX_DIR.mkdir(exist_ok=True)

print("=" * 60)
print("📚 INITIALIZING WIKIPEDIA INDEX")
print("=" * 60)

# Check if index already exists
if (INDEX_DIR / "index.faiss").exists() and (INDEX_DIR / "documents.pkl").exists():
    print("\n⚠️  Index already exists!")
    print(f"📂 Location: {INDEX_DIR}")
    response = input("\n❓ Do you want to rebuild it? (y/n): ").lower()
    if response != 'y':
        print("✅ Using existing index")
        sys.exit(0)
    print("\n🔄 Rebuilding index...")

# Initialize search engine
print("\n🔧 Initializing search engine...")
moteur = MoteurRecherche()

# Load Wikipedia
print("📥 Loading Wikipedia FR dataset...")
try:
    dataset = load_dataset(
        "wikimedia/wikipedia",
        "20231101.fr",
        split="train[:10000]"  # 10k articles for comprehensive search
    )
    print(f"✅ Loaded {len(dataset)} articles")
except Exception as e:
    print(f"❌ Error loading dataset: {e}")
    sys.exit(1)

# Index documents
print("\n🗂️ Indexing documents...")
batch = []
BATCH_SIZE = 300
total = 0

try:
    for i, row in enumerate(dataset):
        text = row["text"].replace("\n", " ")[:800]
        
        batch.append({
            "id": str(i),
            "titre": row["title"],
            "texte": text
        })
        
        if len(batch) == BATCH_SIZE or i == len(dataset) - 1:
            moteur.indexer_corpus(batch)
            total += len(batch)
            percent = (total / len(dataset)) * 100
            print(f"   [{percent:5.1f}%] {total:,}/{len(dataset):,} documents indexed")
            batch = []
    
    print(f"\n✅ Total documents indexed: {moteur.indexer.index.ntotal:,}")
    
except Exception as e:
    print(f"❌ Error during indexing: {e}")
    sys.exit(1)

# Save index
print("\n💾 Saving index...")
try:
    moteur.indexer.sauvegarder(str(INDEX_DIR))
    print(f"✅ Index saved to: {INDEX_DIR}")
except Exception as e:
    print(f"❌ Error saving index: {e}")
    sys.exit(1)

# Test index
print("\n🔍 Testing search on indexed data...")
test_queries = [
    "sport avec ballon",
    "recette sucrée",
    "France",
]

for query in test_queries:
    results = moteur.rechercher(query, top_k=3)
    status = "✅" if results else "⚠️"
    print(f"   {status} '{query}': {len(results)} results")

print("\n" + "=" * 60)
print("✅ INDEX INITIALIZED SUCCESSFULLY!")
print("=" * 60)
print("\nℹ️  The search engine is ready to use!")
print("   • Start with: python -m uvicorn backend.main:app --reload")
print("   • API docs: http://localhost:8000/docs")
print()
