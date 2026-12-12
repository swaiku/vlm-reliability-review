<script setup lang="ts">
// Slide 11 : une droite des comptes pour les scènes de 10 objets ou plus. La vérité au milieu,
// le VLM qui sous-compte d'un côté, CountGD++ qui sur-compte de l'autre.
const W = 380
const max = 28
const x = (v: number) => 10 + (v / max) * (W - 20)
const marks = [
  { v: 5.5, t: 'VLM', c: 'vlm', up: true },
  { v: 12.1, t: 'COCO', c: 'truth', up: false },
  { v: 24.4, t: 'CountGD++', c: 'spec', up: true },
]
</script>

<template>
  <svg :viewBox="`0 0 ${W} 92`" :width="W" height="92" class="cl">
    <line :x1="x(0)" :x2="x(max)" y1="50" y2="50" class="axis" />
    <g v-for="t in [0, 10, 20]" :key="t">
      <line :x1="x(t)" :x2="x(t)" y1="46" y2="54" class="axis" />
      <text :x="x(t)" y="72" text-anchor="middle" class="tk">{{ t }}</text>
    </g>
    <g v-for="m in marks" :key="m.t" :class="m.c">
      <circle :cx="x(m.v)" cy="50" r="7" />
      <text :x="x(m.v)" :y="m.up ? 30 : 88" text-anchor="middle" class="lb">{{ m.t }} {{ String(m.v).replace('.', ',') }}</text>
    </g>
  </svg>
</template>

<style scoped>
.cl { display: block; overflow: visible; }
.axis { stroke: var(--line-2); stroke-width: 1.5; }
.tk { font-family: var(--mono); font-size: 11px; fill: var(--faint); }
.lb { font-family: var(--sans); font-size: 15px; font-weight: 500; }
.vlm circle { fill: var(--vlm); }
.vlm .lb { fill: var(--vlm); }
.spec circle { fill: var(--spec); }
.spec .lb { fill: var(--spec); }
.truth circle { fill: none; stroke: var(--truth); stroke-width: 3; }
.truth .lb { fill: var(--truth); }
</style>
