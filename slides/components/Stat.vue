<script setup lang="ts">
// Un chiffre lu dans le viseur : une étiquette mono, la valeur en grand, une ligne dessous.
//   tone  vlm | spec | focus | plain : la couleur de la valeur
//   <Stat label="Rappel" value="92,7 %" tone="vlm">stable dans les trois cas</Stat>
withDefaults(defineProps<{ label: string; value: string; tone?: string; size?: number }>(), { tone: 'plain', size: 44 })
</script>

<template>
  <div class="stat">
    <div class="eyebrow">{{ label }}</div>
    <div class="v" :class="'c-' + tone" :style="{ fontSize: size + 'px' }" v-html="value" />
    <div class="k"><slot /></div>
  </div>
</template>

<style scoped>
.stat {
  padding: 12px 0 14px;
  border-top: 1px solid var(--line);
}
.v {
  margin-top: 6px;
  font-family: var(--serif);
  font-weight: 400;
  font-variation-settings: 'opsz' 144;
  line-height: 1.02;
  letter-spacing: -0.015em;
  font-variant-numeric: lining-nums;
}
.v :deep(small) {
  font-family: var(--sans);
  font-size: 0.42em;
  color: var(--dim);
  letter-spacing: 0;
}
.v :deep(i) {
  font-style: normal;
  font-family: var(--sans);
  font-size: 0.5em;
  color: var(--faint);
  margin: 0 0.15em;
}
.c-plain {
  color: var(--text);
}
.k {
  margin-top: 6px;
  font-size: 16.5px;
  line-height: 1.4;
  color: var(--dim);
}
</style>
