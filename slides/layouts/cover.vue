<script setup lang="ts">
// La couverture : le bloc titre à gauche, le viseur à droite. Le viseur s'anime une fois à
// l'ouverture, dans la vue principale et la vue présentateur seulement.
import { computed, unref } from 'vue'
import { useNav, useSlideContext } from '@slidev/client'
import Viewfinder from '../components/Viewfinder.vue'

const { $renderContext } = useSlideContext()
const { isPrintMode } = useNav()
const play = computed(() => {
  const ctx = unref($renderContext)
  return (ctx === 'slide' || ctx === 'presenter') && !unref(isPrintMode)
})
</script>

<template>
  <div class="slidev-layout cover">
    <div class="cover-body">
      <slot />
    </div>
    <div class="cover-art">
      <Viewfinder :play="play" />
    </div>
  </div>
</template>

<style>
.slidev-layout.cover {
  position: relative;
  height: 100%;
  overflow: hidden;
}
.slidev-layout.cover .cover-body {
  position: absolute;
  left: var(--mx);
  top: 128px;
  width: 640px;
}
.slidev-layout.cover .cover-body > * {
  animation: focus-in 0.8s var(--ease-out) both;
}
.slidev-layout.cover .cover-body > :nth-child(2) { animation-delay: 0.12s; }
.slidev-layout.cover .cover-body > :nth-child(3) { animation-delay: 0.28s; }
.slidev-layout.cover .cover-body > :nth-child(n + 4) { animation-delay: 0.45s; }
.slidev-layout.cover h1 {
  margin-top: 16px;
  font-size: 52px;
  line-height: 1.08;
  letter-spacing: -0.015em;
}
.slidev-layout.cover h1 + p {
  margin-top: 22px;
  font-size: 22px;
}
.slidev-layout.cover .cover-team {
  margin-top: 36px;
  color: var(--text);
}
.slidev-layout.cover .cover-art {
  position: absolute;
  right: 76px;
  top: 170px;
  width: 420px;
}
</style>
