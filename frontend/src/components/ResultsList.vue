<!-- src/components/ResultsList.vue -->
<template>
  <div class="results-list">
    <ResultCard
      v-for="resultat in resultats"
      :key="resultat.id"
      :resultat="resultat"
    />
  </div>
</template>

<script>
import ResultCard from './ResultCard.vue'

export default {
  name: 'ResultsList',

  components: { ResultCard },

  props: {
    resultats: {
      type   : Array,
      default: () => []
    }
  }
}
</script>

<style scoped>
.results-list {
  display       : flex;
  flex-direction: column;
  gap           : 15px;
}
</style>