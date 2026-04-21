#!/usr/bin/env python3
"""
🔍 Search CLI - Command line interface for testing the search engine
"""

import requests
import json
import sys
from pathlib import Path

API_URL = "http://localhost:8000"

def check_server():
    """Check if server is running"""
    try:
        response = requests.get(f"{API_URL}/health", timeout=2)
        return response.status_code == 200
    except:
        return False

def get_debug_info():
    """Get debug info from server"""
    try:
        response = requests.get(f"{API_URL}/debug-index", timeout=2)
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return None

def search(query, top_k=10):
    """Execute a search query"""
    try:
        response = requests.post(
            f"{API_URL}/search",
            json={"requete": query, "top_k": top_k},
            timeout=10
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            print(f"❌ Server error: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return None

def display_results(query, results):
    """Display search results nicely"""
    print(f"\n{'='*70}")
    print(f"🔍 Recherche: '{query}'")
    print(f"{'='*70}")
    
    if not results:
        print("⚠️  Aucun résultat trouvé")
        return
    
    print(f"📦 {len(results)} résultats trouvés:\n")
    
    for i, result in enumerate(results, 1):
        score = result.get('score', 0)
        titre = result.get('titre', 'N/A')
        texte = result.get('texte', '')[:100]
        temps = result.get('temps_ms', 0)
        
        # Color based on score
        if score >= 0.7:
            score_symbol = "🟢"
        elif score >= 0.5:
            score_symbol = "🟡"
        else:
            score_symbol = "🔴"
        
        print(f"[{i}] {score_symbol} Score: {score:.3f} | {temps:.0f}ms")
        print(f"    📄 {titre}")
        print(f"    📝 {texte}...")
        print()

def main():
    print("=" * 70)
    print("🔍 SEARCH ENGINE CLI")
    print("=" * 70)
    
    # Check server
    print("\n⏳ Vérification du serveur...")
    if not check_server():
        print("❌ Le serveur n'est pas accessible à http://localhost:8000")
        print("   Démarrez-le avec: python -m uvicorn backend.main:app --reload")
        sys.exit(1)
    
    print("✅ Serveur connecté")
    
    # Get debug info
    debug_info = get_debug_info()
    if debug_info:
        total_docs = debug_info.get('docs_stored', 0)
        dimension = debug_info.get('dimension', 0)
        
        if total_docs == 0:
            print("\n⚠️  ATTENTION: L'index est vide!")
            print("   Exécutez: python initialize_index.py")
            sys.exit(1)
        
        print(f"\n📊 Index Status:")
        print(f"   • Documents: {total_docs:,}")
        print(f"   • Dimension: {dimension}")
    
    # Interactive search
    print("\n" + "=" * 70)
    print("💡 Entrez vos requêtes (tape 'exit' pour quitter)")
    print("=" * 70)
    
    default_queries = [
        "sport avec ballon",
        "recette sucrée",
        "France géographie",
        "technologie informatique"
    ]
    
    # Demo mode first
    print("\n📚 DÉMO - Requêtes test:")
    for query in default_queries:
        results = search(query, top_k=3)
        if results:
            display_results(query, results)
            print()
    
    # Interactive mode
    print("\n" + "=" * 70)
    print("🎯 MODE INTERACTIF")
    print("=" * 70)
    
    while True:
        try:
            query = input("\n🔍 Votre recherche (ou 'exit'): ").strip()
            
            if query.lower() == 'exit':
                print("\n👋 Au revoir!")
                break
            
            if not query:
                continue
            
            try:
                top_k = int(input("   Top K (défaut 10): ") or "10")
            except:
                top_k = 10
            
            results = search(query, top_k)
            if results is not None:
                display_results(query, results)
            
        except KeyboardInterrupt:
            print("\n\n👋 Au revoir!")
            break
        except Exception as e:
            print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    main()
