<script setup lang="ts">
// Slide 2 : la figure 1 du paper, avec les réponses brutes du VLM à côté.
//   step 0  l'image et sa légende
//   step 1  le sac à dos : « Yes », « 2 », deux boîtes ; YOLO-World n'en garde qu'une
//   step 2  le gant de baseball, absent : « No », « 0 »... et une boîte quand même
//   step 3  le cadre d'autofocus se pose sur cette boîte, avec une loupe
// Les coordonnées sont celles de l'image (1280 x 718).
defineProps<{ step: number }>()
</script>

<template>
  <div class="shot">
    <div class="left">
      <div class="img">
        <img src="/vlm_example.png" alt="Joueur de tennis, deux sacs au bord du court" />
        <svg viewBox="0 0 1280 718" class="ov">
          <g class="hl" :class="{ on: step === 1 }">
            <text x="470" y="62" class="t vlm">VLM : 2 boîtes</text>
            <text x="1080" y="230" class="t spec" text-anchor="end">YOLO-World : 1 boîte</text>
          </g>
          <g class="af" :class="{ on: step >= 3 }">
            <path d="M628 418 v-22 h22 M700 396 h22 v22 M722 476 v22 h-22 M650 498 h-22 v-22" />
            <text x="600" y="382" class="t focus">gant de baseball ?</text>
          </g>
        </svg>
        <div class="loupe" :class="{ on: step >= 3 }">
          <span class="eyebrow">Loupe x3</span>
        </div>
      </div>
      <div class="legend">
        <span class="c-truth"><i class="dot" />Vérité terrain (COCO)</span>
        <span class="c-vlm"><i class="dot" />VLM</span>
        <span class="c-spec"><i class="dot" />YOLO-World</span>
      </div>
    </div>

    <div class="answers">
      <div class="eyebrow head">Réponses brutes de Qwen3.8-27B</div>
      <div class="cls step" :class="{ on: step >= 1, dimmed: step >= 2 }">
        <div class="cname"><span class="mono">backpack</span><span class="pill truth">présent / 2</span></div>
        <div class="row"><span class="k">Présence</span><span class="a">Yes</span></div>
        <div class="row"><span class="k">Comptage</span><span class="a">2</span></div>
        <div class="row"><span class="k">Boîtes</span><span class="a">2 x <code>bbox_2d</code></span></div>
      </div>
      <div class="cls step" :class="{ on: step >= 2 }">
        <div class="cname"><span class="mono">baseball glove</span><span class="pill">absent</span></div>
        <div class="row"><span class="k">Présence</span><span class="a">No</span></div>
        <div class="row"><span class="k">Comptage</span><span class="a">0</span></div>
        <div class="row"><span class="k">Boîtes</span><span class="a bad"><code>[{"bbox_2d": [510, 597, 545, 650], …}]</code></span></div>
      </div>
      <div class="note step" :class="{ on: step >= 3 }">
        Une boîte <span class="c-vlm">sur la main</span>, sans score, sur une grille de 0 à 999.
      </div>
    </div>
  </div>
</template>

<style scoped>
.shot {
  margin-top: 26px;
  display: grid;
  grid-template-columns: 700px 1fr;
  gap: 34px;
}
.img {
  position: relative;
  width: 700px;
  height: 393px;
  border-radius: 6px;
  overflow: hidden;
  outline: 1px solid var(--line-2);
}
.img img {
  display: block;
  width: 100%;
  height: 100%;
}
.ov {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
}
.t {
  font-family: var(--mono);
  font-size: 30px;
  font-weight: 500;
  paint-order: stroke;
  stroke: rgba(10, 12, 16, 0.85);
  stroke-width: 7px;
}
.t.vlm { fill: var(--vlm); }
.t.spec { fill: var(--spec); }
.t.focus { fill: var(--focus); }
.hl,
.af {
  opacity: 0;
  transition: opacity 0.3s var(--ease);
}
.hl.on {
  opacity: 1;
}
.af path {
  fill: none;
  stroke: var(--focus);
  stroke-width: 6;
}
.af.on {
  opacity: 1;
  animation: lock 0.6s var(--ease-out) both;
  transform-box: fill-box;
  transform-origin: 675px 447px;
}
@keyframes lock {
  0% { transform: scale(2.2); opacity: 0; }
  65% { transform: scale(0.94); opacity: 1; }
  100% { transform: scale(1); opacity: 1; }
}
/* La loupe : la zone de la main, agrandie trois fois, dans le coin bas droit du court. */
.loupe {
  position: absolute;
  right: 14px;
  bottom: 14px;
  width: 190px;
  height: 142px;
  border: 2px solid var(--focus);
  border-radius: 4px;
  background-image: url('/vlm_example.png');
  background-size: 2100px 1178px;
  background-position: -1012px -662px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
  opacity: 0;
  transform: translateY(8px);
  transition: opacity 0.35s 0.3s var(--ease), transform 0.45s 0.3s var(--ease-out);
}
.loupe.on {
  opacity: 1;
  transform: none;
}
.loupe .eyebrow {
  position: absolute;
  left: 6px;
  top: 4px;
  font-size: 10px;
  color: var(--focus);
  background: rgba(10, 12, 16, 0.75);
  padding: 1px 5px;
}
.legend {
  margin-top: 12px;
  display: flex;
  gap: 26px;
  font-size: 15px;
}
.legend span { color: var(--dim); }
.legend .dot { color: inherit; }
.c-truth .dot { background: var(--truth); }
.c-vlm .dot { background: var(--vlm); }
.c-spec .dot { background: var(--spec); }

.answers {
  display: flex;
  flex-direction: column;
  gap: 14px;
}
.head {
  padding-bottom: 8px;
  border-bottom: 1px solid var(--line);
}
.cls {
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 12px 16px 12px;
}
.cls.dimmed {
  opacity: 0.4;
}
.cname {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 6px;
  font-size: 17px;
  color: var(--text);
}
.pill {
  font-family: var(--mono);
  font-size: 11px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--dim);
  border: 1px solid var(--line-2);
  border-radius: 3px;
  padding: 1px 7px;
}
.pill.truth {
  color: var(--truth);
  border-color: var(--truth);
}
.row {
  display: flex;
  gap: 12px;
  align-items: baseline;
  padding: 3px 0;
  font-size: 16px;
}
.k {
  width: 92px;
  flex: none;
  color: var(--faint);
}
.a {
  font-family: var(--mono);
  font-size: 15px;
  color: var(--text);
}
.a.bad {
  color: var(--vlm);
  background: var(--vlm-soft);
  padding: 2px 6px;
  border-radius: 3px;
  font-size: 13.5px;
}
.note {
  font-size: 17px;
  color: var(--dim);
  line-height: 1.4;
}
</style>
