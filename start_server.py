#!/usr/bin/env python3
"""
🚀 Automated startup script - Starts server and indexes Wikipedia
"""

import subprocess
import time
import requests
import sys
from datasets import load_dataset

print("=" * 70)
print("🚀 STARTING SEARCH ENGINE WITH WIKIPEDIA INDEXING")
print("=" * 70)

# ─────────────────────────────
# Start the server
# ─────────────────────────────
print("\n[1/3] 🔧 Starting FastAPI server...")
server_process = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "backend.main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"],
    cwd=".",
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)

# Wait for server to start
print("   ⏳ Waiting for server to be ready...")
time.sleep(5)

# Check if server is running
max_retries = 10
for attempt in range(max_retries):
    try:
        response = requests.get("http://localhost:8000/health", timeout=2)
        if response.status_code == 200:
            print("   ✅ Server is running and ready!")
            break
    except:
        if attempt == max_retries - 1:
            print("   ❌ Server failed to start")
            server_process.terminate()
            sys.exit(1)
        time.sleep(1)

# ─────────────────────────────
# Index Wikipedia
# ─────────────────────────────
print("\n[2/3] 📥 Indexing Wikipedia dataset...")
try:
    response = requests.post("http://localhost:8000/index-wiki", timeout=600)
    
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ {data.get('message', 'Wikipedia indexed')}")
        print(f"   📊 Total documents: {data.get('total_docs', 'N/A')}")
    else:
        print(f"   ❌ Indexing failed: {response.text}")
        
except Exception as e:
    print(f"   ❌ Error: {e}")

# ─────────────────────────────
# Test Search
# ─────────────────────────────
print("\n[3/3] 🔍 Testing search functionality...")

test_queries = [
    "sport avec ballon",
    "recette sucrée",
    "France",
    "technologie"
]

for query in test_queries:
    try:
        response = requests.post(
            "http://localhost:8000/search",
            json={"requete": query, "top_k": 5},
            timeout=10
        )
        
        if response.status_code == 200:
            results = response.json()
            print(f"\n   🔍 '{query}'")
            print(f"   ✅ Found {len(results)} results")
            if results:
                print(f"      Top result: {results[0].get('titre', 'N/A')} (score: {results[0].get('score', 0):.3f})")
        else:
            print(f"   ❌ Query failed: {response.text}")
            
    except Exception as e:
        print(f"   ❌ Error: {e}")

print("\n" + "=" * 70)
print("✅ SETUP COMPLETE!")
print("=" * 70)
print("\n🌐 Server is running at: http://localhost:8000")
print("📖 API documentation: http://localhost:8000/docs")
print("🔍 Frontend available at: http://localhost:5173")
print("\nPress Ctrl+C to stop the server...")
print()

# Keep server running
try:
    server_process.wait()
except KeyboardInterrupt:
    print("\n🛑 Stopping server...")
    server_process.terminate()
    server_process.wait()
