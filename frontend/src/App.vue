<!-- src/App.vue -->
<template>
  <div class="app">

    <!-- Header -->
    <header class="header">
      <h1>🔍 Moteur de Recherche Sémantique</h1>
      <p>Recherche par sens, pas par mots clés</p>
    </header>

    <!-- Barre de recherche -->
    <SearchBar
      @rechercher="lancerRecherche"
      :loading="loading"
    />

    <!-- Stats -->
    <div class="stats" v-if="resultats.length > 0">
      <span>✅ {{ resultats.length }} résultats</span>
      <span>⚡ {{ temps }}ms</span>
    </div>

    <!-- Message si aucun résultat -->
    <div class="no-results" v-if="rechercheFaite && resultats.length === 0">
      😕 Aucun résultat trouvé
    </div>

    <!-- Liste des résultats -->
    <ResultsList :resultats="resultats" />

  </div>
</template>

<script>
import axios from 'axios'
import SearchBar from './components/SearchBar.vue'
import ResultsList from './components/ResultsList.vue'

export default {
  name: 'App',

  components: {
    SearchBar,
    ResultsList
  },

  data() {
    return {
      resultats     : [],
      loading       : false,
      temps         : 0,
      rechercheFaite: false,
    }
  },

  methods: {
    async lancerRecherche(requete) {
      this.loading        = true
      this.rechercheFaite = false
      this.resultats      = []

      const debut = Date.now()

      try {
        // Appeler l'API FastAPI
        const response = await axios.post(
          'http://localhost:8000/search',
          {
            requete: requete,
            top_k  : 10
          }
        )

        this.resultats = response.data
        this.temps     = Date.now() - debut

      } catch (error) {
        console.error('Erreur:', error)
        alert('❌ Erreur de connexion à l\'API')

      } finally {
        this.loading        = false
        this.rechercheFaite = true
      }
    }
  }
}
</script>

<style>
/* Reset */
* {
  margin     : 0;
  padding    : 0;
  box-sizing : border-box;
}

body {
  font-family     : 'Segoe UI', sans-serif;
  background-color: #f5f5f5;
  color           : #333;
}

.app {
  max-width : 800px;
  margin    : 0 auto;
  padding   : 20px;
}

/* Header */
.header {
  text-align   : center;
  margin-bottom: 30px;
  padding      : 30px;
  background   : linear-gradient(135deg, #667eea, #764ba2);
  border-radius: 15px;
  color        : white;
}

.header h1 {
  font-size    : 2rem;
  margin-bottom: 10px;
}

.header p {
  opacity  : 0.8;
  font-size: 1rem;
}

/* Stats */
.stats {
  display        : flex;
  gap            : 20px;
  margin         : 15px 0;
  padding        : 10px 15px;
  background     : #e8f5e9;
  border-radius  : 8px;
  color          : #2e7d32;
  font-weight    : bold;
}

/* No results */
.no-results {
  text-align   : center;
  padding      : 40px;
  color        : #666;
  font-size    : 1.2rem;
}
</style>