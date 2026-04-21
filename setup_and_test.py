#!/usr/bin/env python3
"""
🚀 Setup and Test Script for Wikipedia Search Engine
Indexes Wikipedia data and tests the search functionality
"""

import sys
import os
import requests
import time
import json

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from backend.searcher import MoteurRecherche
from backend.encoder import TextEncoder
from datasets import load_dataset

print("=" * 60)
print("📦 WIKIPEDIA SEARCH ENGINE - SETUP & TEST")
print("=" * 60)

# ─────────────────────────────
# STEP 1: Initialize Search Engine
# ─────────────────────────────
print("\n[1/4] 🔧 Initializing search engine...")
moteur = MoteurRecherche()
print("✅ Search engine initialized")

# ─────────────────────────────
# STEP 2: Load & Index Wikipedia
# ─────────────────────────────
print("\n[2/4] 📥 Loading Wikipedia dataset...")
try:
    dataset = load_dataset(
        "wikimedia/wikipedia",
        "20231101.fr",
        split="train[:5000]"  # Use 5000 articles for quick testing
    )
    print(f"✅ Loaded {len(dataset)} articles")
    
    print("\n[2/4] 🗂️ Indexing Wikipedia documents...")
    batch = []
    BATCH_SIZE = 300
    total = 0
    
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
            print(f"   ✅ Batch completed: {total}/{len(dataset)} documents indexed")
            batch = []
    
    print(f"✅ Total documents indexed: {moteur.indexer.index.ntotal}")

except Exception as e:
    print(f"❌ Error during indexing: {e}")
    sys.exit(1)

# ─────────────────────────────
# STEP 3: Test Search
# ─────────────────────────────
print("\n[3/4] 🔍 Testing search functionality...")

test_queries = [
    "sport avec ballon",
    "recette sucrée",
    "France géographie",
    "technologie informatique",
    "histoire ancienne"
]

results_summary = {}

for query in test_queries:
    print(f"\n   🔍 Query: '{query}'")
    
    try:
        results = moteur.rechercher(query, top_k=5)
        results_summary[query] = len(results)
        
        if results:
            print(f"   ✅ Found {len(results)} results")
            for i, result in enumerate(results[:3], 1):
                score = result.get('score', 0)
                titre = result.get('titre', 'N/A')
                print(f"      [{i}] {titre} (score: {score:.3f})")
        else:
            print(f"   ⚠️  No results found")
            
    except Exception as e:
        print(f"   ❌ Error: {e}")

# ─────────────────────────────
# STEP 4: Summary
# ─────────────────────────────
print("\n[4/4] 📊 SUMMARY")
print("=" * 60)
print(f"\n✅ Index Status:")
print(f"   • Total documents: {moteur.indexer.index.ntotal}")
print(f"   • Vector dimension: {moteur.indexer.dimension}")
print(f"   • Index trained: {moteur.indexer.index.is_trained}")

print(f"\n✅ Search Test Results:")
for query, count in results_summary.items():
    status = "✅" if count > 0 else "⚠️"
    print(f"   {status} '{query}': {count} results")

total_results = sum(results_summary.values())
print(f"\n   📦 Total results found: {total_results}/{len(test_queries)*5}")

print("\n" + "=" * 60)
print("✅ SETUP COMPLETE!")
print("=" * 60)
print("\n🚀 Next steps:")
print("   1. Start the backend server: python -m uvicorn backend.main:app --reload")
print("   2. Try searching via API: POST http://localhost:8000/search")
print("   3. Open frontend at: http://localhost:5173")
print("\n")
