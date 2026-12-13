<script setup lang="ts">
// La slide de fin : une grande ligne, puis le dépôt.
</script>

<template>
  <div class="slidev-layout closing">
    <div class="closing-body">
      <slot />
    </div>
  </div>
</template>

<style>
.slidev-layout.closing {
  position: relative;
  height: 100%;
}
.slidev-layout.closing .closing-body {
  position: absolute;
  left: var(--mx);
  top: 0;
  bottom: 0;
  width: 900px;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.slidev-layout.closing h1 {
  font-size: var(--fs-cover);
  line-height: 1.04;
  letter-spacing: -0.018em;
}
</style>
