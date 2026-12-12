<script setup lang="ts">
// La slide de fin : une grande ligne à gauche, le viseur au calme à droite, toute l'échelle
// des parties allumée dans le pied de page.
import Viewfinder from '../components/Viewfinder.vue'
</script>

<template>
  <div class="slidev-layout closing">
    <div class="closing-body">
      <slot />
    </div>
    <div class="closing-art">
      <Viewfinder :play="false" quiet />
    </div>
  </div>
</template>

<style>
.slidev-layout.closing {
  position: relative;
  height: 100%;
  overflow: hidden;
}
.slidev-layout.closing .closing-body {
  position: absolute;
  left: var(--mx);
  top: 0;
  bottom: 0;
  width: 620px;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.slidev-layout.closing .closing-body > * {
  animation: focus-in 0.7s var(--ease-out) both;
}
.slidev-layout.closing .closing-body > :nth-child(2) { animation-delay: 0.15s; }
.slidev-layout.closing .closing-body > :nth-child(n + 3) { animation-delay: 0.3s; }
.slidev-layout.closing h1 {
  font-size: var(--fs-cover);
  line-height: 1.04;
  letter-spacing: -0.018em;
}
.slidev-layout.closing .closing-art {
  position: absolute;
  right: 76px;
  top: 160px;
  width: 440px;
  opacity: 0.55;
}
</style>
