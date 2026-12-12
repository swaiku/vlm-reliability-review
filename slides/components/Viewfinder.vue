<script setup lang="ts">
// L'art de la couverture et de la fin : un viseur sur une scène abstraite. Des formes simples
// tiennent lieu d'objets ; les boîtes de détection apparaissent une à une (vert : vérité
// terrain, orange : VLM, bleu : spécialiste), puis le cadre d'autofocus se pose sur une boîte
// orange qui n'entoure rien. Aucune figure réelle, rien de figuratif.
//   play   anime l'apparition (vue principale et présentateur seulement)
//   quiet  version calme, sans étiquettes, pour la slide de fin
withDefaults(defineProps<{ play?: boolean; quiet?: boolean }>(), { play: true, quiet: false })
</script>

<template>
  <svg class="vf" :class="{ play, quiet }" viewBox="0 0 560 420" aria-hidden="true">
    <!-- cadre du viseur -->
    <rect x="1" y="1" width="558" height="418" rx="14" class="frame" />
    <g class="grid">
      <line x1="186" y1="16" x2="186" y2="404" />
      <line x1="373" y1="16" x2="373" y2="404" />
      <line x1="16" y1="140" x2="544" y2="140" />
      <line x1="16" y1="280" x2="544" y2="280" />
    </g>

    <!-- la scène : des objets réduits à des formes -->
    <g class="obj">
      <rect x="62" y="186" width="92" height="74" rx="10" />
      <rect x="78" y="172" width="60" height="18" rx="7" />
      <rect x="392" y="196" width="84" height="70" rx="10" />
      <rect x="406" y="182" width="56" height="18" rx="7" />
      <circle cx="270" cy="318" r="26" />
      <path d="M232 96 L262 52 L292 96 Z" />
      <rect x="300" y="330" width="40" height="40" rx="6" />
    </g>

    <!-- vérité terrain -->
    <g class="b truth" style="--i: 0">
      <rect x="54" y="164" width="108" height="104" />
      <rect x="384" y="174" width="100" height="100" />
    </g>
    <!-- VLM : les deux sacs, et une boîte sur rien -->
    <g class="b vlm" style="--i: 1">
      <rect x="58" y="168" width="100" height="98" />
      <rect x="388" y="178" width="94" height="94" />
      <text x="58" y="160" class="lab">sac à dos</text>
    </g>
    <!-- spécialiste : un seul sac -->
    <g class="b spec" style="--i: 2">
      <rect x="380" y="170" width="108" height="108" />
      <text x="380" y="292" class="lab">sac à dos</text>
    </g>
    <g class="b vlm ghost" style="--i: 3">
      <rect x="196" y="226" width="40" height="34" />
      <text x="196" y="218" class="lab">gant ?</text>
    </g>

    <!-- le cadre d'autofocus se pose sur la boîte qui n'entoure rien -->
    <g class="af" style="--i: 4">
      <path d="M182 222 v-14 h14 M250 208 h14 v14 M264 264 v14 h-14 M196 278 h-14 v-14" />
    </g>

    <!-- lecture du viseur -->
    <g class="hud">
      <text x="24" y="38">QWEN3.8-27B</text>
      <text x="536" y="38" text-anchor="end">400 IMAGES</text>
      <text x="536" y="56" text-anchor="end" class="d">IoU 0,5</text>
      <circle cx="30" cy="392" r="4" class="rec" />
      <text x="42" y="396">ÉVAL</text>
      <text x="536" y="396" text-anchor="end" class="d">COCO / POPE</text>
    </g>
  </svg>
</template>

<style scoped>
.vf {
  display: block;
  width: 100%;
  height: auto;
  overflow: visible;
}
.frame {
  fill: rgba(255, 255, 255, 0.015);
  stroke: var(--line-2);
  stroke-width: 1.5;
}
.grid line {
  stroke: var(--line);
  stroke-width: 1;
  stroke-dasharray: 2 6;
}
.obj > * {
  fill: rgba(236, 235, 230, 0.06);
  stroke: rgba(236, 235, 230, 0.34);
  stroke-width: 1.4;
}
.b rect {
  fill: none;
  stroke-width: 2.6;
}
.truth rect { stroke: var(--truth); stroke-width: 3.4; }
.vlm rect { stroke: var(--vlm); }
.spec rect { stroke: var(--spec); }
.lab {
  font-family: var(--mono);
  font-size: 12px;
  letter-spacing: 0.04em;
}
.vlm .lab { fill: var(--vlm); }
.spec .lab { fill: var(--spec); }
.af path {
  fill: none;
  stroke: var(--focus);
  stroke-width: 3;
  stroke-linecap: square;
}
.hud text {
  font-family: var(--mono);
  font-size: 11.5px;
  letter-spacing: 0.14em;
  fill: var(--dim);
}
.hud .d { fill: var(--faint); }
.rec { fill: var(--vlm); }

/* Apparition : chaque groupe fait sa mise au point, l'un après l'autre. */
.play .b,
.play .af {
  animation: pop 0.5s var(--ease-out) both;
  animation-delay: calc(0.7s + var(--i) * 0.55s);
}
.play .af {
  transform-box: fill-box;
  transform-origin: center;
  animation-name: lock;
  animation-duration: 0.7s;
}
.play .rec {
  animation: blink 1.6s steps(1) infinite;
}
@keyframes pop {
  from { opacity: 0; filter: blur(4px); }
  to { opacity: 1; filter: none; }
}
@keyframes lock {
  0% { opacity: 0; transform: scale(1.8); }
  60% { opacity: 1; transform: scale(0.94); }
  100% { opacity: 1; transform: scale(1); }
}
@keyframes blink {
  50% { opacity: 0.15; }
}

.quiet .lab,
.quiet .hud { opacity: 0.5; }

@media (prefers-reduced-motion: reduce) {
  .play .b, .play .af { animation: none; }
}
</style>
