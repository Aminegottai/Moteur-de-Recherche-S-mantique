<!-- src/components/SearchBar.vue -->
<template>
  <div class="search-container">
    <div class="search-box">

      <!-- Input -->
      <input
        v-model="requete"
        @keyup.enter="rechercher"
        type="text"
        placeholder="Ex: traitement maux de tête..."
        class="search-input"
        :disabled="loading"
        autofocus
      />

      <!-- Bouton -->
      <button
        @click="rechercher"
        :disabled="loading || !requete.trim()"
        class="search-btn"
      >
        <span v-if="loading">⏳</span>
        <span v-else>🔍</span>
      </button>

    </div>

    <!-- Suggestions rapides -->
    <div class="suggestions">
      <span class="suggestion-label">Essaie : </span>
      <button
        v-for="suggestion in suggestions"
        :key="suggestion"
        @click="utiliserSuggestion(suggestion)"
        class="suggestion-btn"
      >
        {{ suggestion }}
      </button>
    </div>

  </div>
</template>

<script>
export default {
  name: 'SearchBar',

  emits: ['rechercher'],

  props: {
    loading: {
      type   : Boolean,
      default: false
    }
  },

  data() {
    return {
      requete: '',
      suggestions: [
        'maux de tête',
        'sport avec ballon',
        'recette sucrée',
        'intelligence artificielle',
      ]
    }
  },

  methods: {
    rechercher() {
      if (this.requete.trim() && !this.loading) {
        this.$emit('rechercher', this.requete.trim())
      }
    },

    utiliserSuggestion(suggestion) {
      this.requete = suggestion
      this.rechercher()
    }
  }
}
</script>

<style scoped>
.search-container {
  margin-bottom: 20px;
}

.search-box {
  display      : flex;
  gap          : 10px;
  margin-bottom: 15px;
}

.search-input {
  flex         : 1;
  padding      : 15px 20px;
  font-size    : 1rem;
  border       : 2px solid #ddd;
  border-radius: 10px;
  outline      : none;
  transition   : border-color 0.3s;
}

.search-input:focus {
  border-color: #667eea;
}

.search-input:disabled {
  background: #f5f5f5;
}

.search-btn {
  padding      : 15px 25px;
  font-size    : 1.2rem;
  background   : #667eea;
  color        : white;
  border       : none;
  border-radius: 10px;
  cursor       : pointer;
  transition   : background 0.3s;
}

.search-btn:hover:not(:disabled) {
  background: #764ba2;
}

.search-btn:disabled {
  background: #ccc;
  cursor    : not-allowed;
}

/* Suggestions */
.suggestions {
  display    : flex;
  align-items: center;
  gap        : 10px;
  flex-wrap  : wrap;
}

.suggestion-label {
  color      : #666;
  font-size  : 0.9rem;
}

.suggestion-btn {
  padding      : 5px 12px;
  background   : white;
  border       : 1px solid #ddd;
  border-radius: 20px;
  cursor       : pointer;
  font-size    : 0.85rem;
  color        : #667eea;
  transition   : all 0.2s;
}

.suggestion-btn:hover {
  background  : #667eea;
  color       : white;
  border-color: #667eea;
}
</style>