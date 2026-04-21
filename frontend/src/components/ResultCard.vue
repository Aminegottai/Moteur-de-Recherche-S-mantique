<!-- src/components/ResultCard.vue -->
<template>
  <div class="card">

    <!-- Header carte -->
    <div class="card-header">
      <span class="rang">#{{ resultat.rang }}</span>
      <span class="score" :class="scoreClass">
        {{ scorePercent }}% pertinent
      </span>
    </div>

    <!-- Titre -->
    <h3 class="titre">{{ resultat.titre }}</h3>

    <!-- Texte -->
    <p class="texte">{{ texteCoupe }}</p>

    <!-- Footer -->
    <div class="card-footer">
      <span class="source">
        📌 {{ resultat.source || 'Source inconnue' }}
      </span>
      <span class="temps">
        ⚡ {{ resultat.temps_ms }}ms
      </span>
    </div>

    <!-- Barre de score -->
    <div class="score-bar">
      <div
        class="score-fill"
        :style="{ width: scorePercent + '%' }"
        :class="scoreClass"
      ></div>
    </div>

  </div>
</template>

<script>
export default {
  name: 'ResultCard',

  props: {
    resultat: {
      type    : Object,
      required: true
    }
  },

  computed: {
    scorePercent() {
      return Math.round(this.resultat.score * 100)
    },

    scoreClass() {
      if (this.scorePercent >= 80) return 'score-high'
      if (this.scorePercent >= 60) return 'score-medium'
      return 'score-low'
    },

    texteCoupe() {
      const texte = this.resultat.texte || ''
      return texte.length > 200
        ? texte.substring(0, 200) + '...'
        : texte
    }
  }
}
</script>

<style scoped>
.card {
  background   : white;
  border-radius: 12px;
  padding      : 20px;
  box-shadow   : 0 2px 10px rgba(0,0,0,0.08);
  transition   : transform 0.2s, box-shadow 0.2s;
}

.card:hover {
  transform : translateY(-2px);
  box-shadow: 0 5px 20px rgba(0,0,0,0.12);
}

/* Header */
.card-header {
  display        : flex;
  justify-content: space-between;
  align-items    : center;
  margin-bottom  : 10px;
}

.rang {
  font-size  : 0.9rem;
  color      : #999;
  font-weight: bold;
}

/* Score */
.score {
  padding      : 4px 10px;
  border-radius: 20px;
  font-size    : 0.85rem;
  font-weight  : bold;
}

.score-high {
  background: #e8f5e9;
  color     : #2e7d32;
}

.score-medium {
  background: #fff3e0;
  color     : #e65100;
}

.score-low {
  background: #ffebee;
  color     : #c62828;
}

/* Titre */
.titre {
  font-size    : 1.1rem;
  color        : #333;
  margin-bottom: 8px;
}

/* Texte */
.texte {
  color        : #666;
  line-height  : 1.6;
  margin-bottom: 15px;
  font-size    : 0.95rem;
}

/* Footer */
.card-footer {
  display        : flex;
  justify-content: space-between;
  margin-bottom  : 10px;
}

.source, .temps {
  font-size: 0.8rem;
  color    : #999;
}

/* Barre de score */
.score-bar {
  height       : 4px;
  background   : #eee;
  border-radius: 2px;
  overflow     : hidden;
}

.score-fill {
  height        : 100%;
  border-radius : 2px;
  transition    : width 0.5s ease;
}

.score-fill.score-high {
  background: #4caf50;
}

.score-fill.score-medium {
  background: #ff9800;
}

.score-fill.score-low {
  background: #f44336;
}
</style>