<script setup lang="ts">
// La couverture : titre, sous-titre et auteurs.
</script>

<template>
  <div class="slidev-layout cover">
    <div class="cover-body">
      <slot />
    </div>
  </div>
</template>

<style>
.slidev-layout.cover {
  position: relative;
  height: 100%;
}
.slidev-layout.cover .cover-body {
  position: absolute;
  left: var(--mx);
  top: 0;
  bottom: 0;
  width: 980px;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.slidev-layout.cover h1 {
  font-size: 62px;
  line-height: 1.08;
  letter-spacing: -0.015em;
}
.slidev-layout.cover h1 + p {
  margin-top: 26px;
  font-size: 24px;
}
.slidev-layout.cover .cover-team {
  margin-top: 56px;
  font-size: 20px;
  color: var(--text);
}
</style>
