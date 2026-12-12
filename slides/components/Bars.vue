<script setup lang="ts">
// Un histogramme groupé en SVG, avec la valeur sur chaque barre.
//   groups   [{ label, values: [v1, v2, ...] }], une valeur par série
//   series   [{ name, color }] avec color dans vlm | spec | truth | dim
//   shown    combien de séries sont visibles (les suivantes poussent au clic)
//   focus    index d'un groupe à mettre en avant ; les autres s'estompent
//   max      haut de l'axe ; unit s'ajoute aux valeurs ; decimals pour le format
import { computed } from 'vue'
import { fr } from './parts'

const props = withDefaults(
  defineProps<{
    groups: { label: string; values: number[]; note?: string }[]
    series: { name: string; color: string }[]
    shown?: number
    focus?: number
    max?: number
    ticks?: number[]
    unit?: string
    decimals?: number
    width?: number
    height?: number
  }>(),
  { shown: 99, focus: -1, max: 100, ticks: () => [0, 25, 50, 75, 100], unit: '', decimals: 1, width: 640, height: 330 },
)

const padL = 40
const padB = 52
const padT = 28
const plotW = computed(() => props.width - padL - 8)
const plotH = computed(() => props.height - padB - padT)
const gw = computed(() => plotW.value / props.groups.length)
const n = computed(() => props.series.length)
const bw = computed(() => Math.min(44, (gw.value * 0.78) / n.value))
const y = (v: number) => padT + plotH.value * (1 - v / props.max)
const bx = (gi: number, si: number) => padL + gi * gw.value + (gw.value - bw.value * n.value - 4 * (n.value - 1)) / 2 + si * (bw.value + 4)
const label = (v: number) => fr(v, props.decimals) + props.unit
</script>

<template>
  <svg class="bars" :viewBox="`0 0 ${width} ${height}`" :width="width" :height="height">
    <g class="axis">
      <g v-for="t in ticks" :key="t">
        <line :x1="padL" :x2="width - 8" :y1="y(t)" :y2="y(t)" :class="{ base: t === 0 }" />
        <text :x="padL - 10" :y="y(t) + 4" text-anchor="end">{{ t }}</text>
      </g>
    </g>
    <g v-for="(g, gi) in groups" :key="g.label" class="grp" :class="{ dimmed: focus >= 0 && focus !== gi }">
      <g v-for="(v, si) in g.values" :key="si" class="bar" :class="[series[si].color, { off: si >= shown }]">
        <rect :x="bx(gi, si)" :y="y(v)" :width="bw" :height="Math.max(0, y(0) - y(v))" rx="2" />
        <text :x="bx(gi, si) + bw / 2" :y="y(v) - 8" text-anchor="middle" class="val">{{ label(v) }}</text>
      </g>
      <text :x="padL + gi * gw + gw / 2" :y="height - padB + 26" text-anchor="middle" class="glab">{{ g.label }}</text>
      <text v-if="g.note" :x="padL + gi * gw + gw / 2" :y="height - padB + 45" text-anchor="middle" class="gnote">{{ g.note }}</text>
    </g>
  </svg>
</template>

<style scoped>
.bars {
  display: block;
  overflow: visible;
}
.axis line {
  stroke: var(--line);
  stroke-width: 1;
  stroke-dasharray: 2 5;
}
.axis line.base {
  stroke: var(--line-2);
  stroke-dasharray: none;
}
.axis text {
  font-family: var(--mono);
  font-size: 12px;
  fill: var(--faint);
}
.bar rect {
  transform-box: fill-box;
  transform-origin: bottom;
  transition: transform 0.55s var(--ease-out), opacity 0.3s;
}
.bar .val {
  font-family: var(--sans);
  font-size: 14.5px;
  font-weight: 500;
  font-variant-numeric: tabular-nums;
  transition: opacity 0.3s 0.25s;
}
.bar.off rect {
  transform: scaleY(0);
  opacity: 0;
}
.bar.off .val {
  opacity: 0;
  transition-delay: 0s;
}
.vlm rect { fill: var(--vlm); }
.vlm .val { fill: var(--vlm); }
.spec rect { fill: var(--spec); }
.spec .val { fill: var(--spec); }
.truth rect { fill: var(--truth); }
.truth .val { fill: var(--truth); }
.dim rect { fill: rgba(90, 174, 234, 0.32); stroke: var(--spec); stroke-width: 1.2; stroke-dasharray: 3 3; }
.dim .val { fill: var(--dim); }
.glab {
  font-family: var(--sans);
  font-size: 17px;
  fill: var(--text);
}
.gnote {
  font-family: var(--mono);
  font-size: 11.5px;
  fill: var(--faint);
  letter-spacing: 0.06em;
}
.grp {
  transition: opacity 0.35s var(--ease);
}
</style>
