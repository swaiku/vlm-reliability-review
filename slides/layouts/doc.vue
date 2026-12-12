<script setup lang="ts">
// La slide par défaut : le cadre vient de slide-top.vue ; ici, le titre, le chapeau et le
// corps entre les deux.
</script>

<template>
  <div class="slidev-layout doc">
    <slot />
  </div>
</template>

<style scoped>
.doc {
  position: relative;
  height: 100%;
  padding: 84px var(--mx) 76px;
}
</style>
