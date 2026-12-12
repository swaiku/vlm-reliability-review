<script setup lang="ts">
// Le rail du pied de page, dessiné comme l'échelle de mise au point d'un objectif :
// une graduation par partie, le nom de la partie dessous, et le repère jaune sur la partie
// en cours. all: toutes les parties allumées, pour la slide de fin.
import { PARTS } from './parts'

withDefaults(defineProps<{ current?: number; all?: boolean }>(), { current: 0, all: false })
</script>

<template>
  <div class="scale" :class="{ all }">
    <div
      v-for="(p, i) in PARTS"
      :key="p"
      class="seg"
      :class="{ done: all || i + 1 < current, here: !all && i + 1 === current }"
    >
      <div class="ticks"><i v-for="k in 5" :key="k" /></div>
      <span class="name">{{ p }}</span>
    </div>
  </div>
</template>

<style scoped>
.scale {
  display: flex;
  gap: 6px;
}
.seg {
  width: 78px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.ticks {
  position: relative;
  height: 9px;
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  border-bottom: 1px solid var(--line-2);
}
.ticks i {
  width: 1px;
  height: 4px;
  background: var(--line-2);
}
.ticks i:first-child {
  height: 9px;
}
.name {
  font-family: var(--mono);
  font-size: 9.5px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--faint);
  white-space: nowrap;
}
.done .ticks {
  border-bottom-color: var(--dim);
}
.done .ticks i {
  background: var(--dim);
}
.here .ticks {
  border-bottom: 2px solid var(--focus);
}
.here .ticks i {
  background: var(--focus);
}
.here .name {
  color: var(--focus);
}
.all {
  opacity: 0.6;
}
</style>
