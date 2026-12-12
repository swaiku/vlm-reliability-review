<script setup lang="ts">
// Slide 3 : les trois tâches, de la plus simple à la plus précise. Chaque carte montre la même
// petite scène, la question posée, la réponse attendue et la mesure.
//   step  combien de cartes sont visibles (1 à 3)
defineProps<{ step: number }>()

const cards = [
  { k: 'presence', name: 'Présence', q: 'Y a-t-il un sac à dos ?', a: 'oui / non', m: 'exactitude, F1' },
  { k: 'loc', name: 'Localisation', q: 'Où est chaque sac à dos ?', a: 'des boîtes [x1, y1, x2, y2]', m: 'F1 à IoU 0,5' },
  { k: 'count', name: 'Comptage', q: 'Combien de sacs à dos ?', a: 'un nombre', m: 'compte exact, erreur absolue (MAE)' },
]
</script>

<template>
  <div class="cards">
    <div v-for="(c, i) in cards" :key="c.k" class="card step" :class="{ on: step >= i + 1 }">
      <div class="top">
        <span class="eyebrow">0{{ i + 1 }}</span>
        <span class="name">{{ c.name }}</span>
      </div>
      <svg viewBox="0 0 300 150" class="scene" aria-hidden="true">
        <rect x="1" y="1" width="298" height="148" rx="8" class="fr" />
        <g class="obj">
          <rect x="44" y="62" width="58" height="48" rx="8" />
          <rect x="54" y="52" width="38" height="13" rx="5" />
          <rect x="196" y="70" width="54" height="44" rx="8" />
          <rect x="205" y="60" width="36" height="13" rx="5" />
          <circle cx="146" cy="104" r="16" />
          <path d="M126 50 L144 22 L162 50 Z" />
        </g>
        <g v-if="c.k === 'presence'">
          <g class="chip"><rect x="232" y="16" width="52" height="24" rx="4" /><text x="258" y="33" text-anchor="middle">oui</text></g>
        </g>
        <g v-if="c.k === 'loc'" class="boxes">
          <rect x="36" y="44" width="74" height="74" />
          <rect x="188" y="52" width="70" height="70" />
          <text x="36" y="136">[36, 44, 110, 118]</text>
        </g>
        <g v-if="c.k === 'count'" class="badges">
          <circle cx="102" cy="58" r="12" /><text x="102" y="63" text-anchor="middle">1</text>
          <circle cx="250" cy="66" r="12" /><text x="250" y="71" text-anchor="middle">2</text>
          <g class="chip"><rect x="16" y="16" width="44" height="24" rx="4" /><text x="38" y="33" text-anchor="middle">2</text></g>
        </g>
      </svg>
      <div class="q">« {{ c.q }} »</div>
      <div class="kv"><span class="k">Réponse</span><span>{{ c.a }}</span></div>
      <div class="kv"><span class="k">Mesure</span><span>{{ c.m }}</span></div>
    </div>
  </div>
</template>

<style scoped>
.cards {
  margin-top: 34px;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 26px;
}
.card {
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 18px 20px 20px;
}
.top {
  display: flex;
  align-items: baseline;
  gap: 12px;
  margin-bottom: 14px;
}
.top .eyebrow { color: var(--focus); }
.name {
  font-family: var(--serif);
  font-size: 28px;
  font-weight: 460;
}
.scene {
  display: block;
  width: 100%;
  height: auto;
}
.fr {
  fill: rgba(255, 255, 255, 0.02);
  stroke: var(--line);
}
.obj > * {
  fill: rgba(236, 235, 230, 0.07);
  stroke: rgba(236, 235, 230, 0.36);
  stroke-width: 1.3;
}
.boxes rect {
  fill: none;
  stroke: var(--focus);
  stroke-width: 2;
  stroke-dasharray: 5 4;
}
.boxes text {
  font-family: var(--mono);
  font-size: 11px;
  fill: var(--focus);
}
.badges circle {
  fill: var(--focus);
}
.badges > text {
  font-family: var(--mono);
  font-size: 13px;
  font-weight: 500;
  fill: var(--night);
}
.chip rect {
  fill: var(--focus-soft);
  stroke: var(--focus);
}
.chip text {
  font-family: var(--mono);
  font-size: 13px;
  fill: var(--focus);
}
.q {
  margin-top: 14px;
  font-family: var(--serif);
  font-style: italic;
  font-size: 21px;
  color: var(--text);
}
.kv {
  display: flex;
  gap: 12px;
  margin-top: 8px;
  font-size: 16.5px;
  color: var(--dim);
}
.k {
  width: 78px;
  flex: none;
  font-family: var(--mono);
  font-size: 11px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--faint);
  padding-top: 4px;
}
</style>
