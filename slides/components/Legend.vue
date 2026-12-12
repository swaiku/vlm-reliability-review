<script setup lang="ts">
// La légende des modèles : un carré de couleur et un nom, sur une ligne.
//   <Legend :items="[['vlm', 'VLM'], ['spec', 'SigLIP 2']]" />
defineProps<{ items: [string, string][] }>()
</script>

<template>
  <div class="legend">
    <span v-for="[c, name] in items" :key="name" :class="'c-' + c"><i class="dot" /><span class="n">{{ name }}</span></span>
  </div>
</template>

<style scoped>
.legend {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 26px;
  font-size: 16px;
}
.n {
  color: var(--text);
}
</style>
