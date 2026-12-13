<script setup lang="ts">
// Slide 8 : le protocole (figure 2 du paper), puis les données en trois chiffres.
//   step 0  le schéma
//   step 1  les chiffres des données
defineProps<{ step: number }>()
</script>

<template>
  <div class="proto">
    <div class="diagram">
      <div class="node in">
        <div class="eyebrow">Entrée</div>
        <div class="t">Image COCO<br />+ nom de classe</div>
      </div>
      <svg class="wires" viewBox="0 0 120 220" preserveAspectRatio="none" aria-hidden="true">
        <path d="M0 110 C60 110 60 46 120 46" /><path d="M0 110 C60 110 60 174 120 174" />
      </svg>
      <div class="mid">
        <div class="node vlm">
          <div class="eyebrow c-vlm">VLM</div>
          <div class="t">Qwen3.8-27B <span class="c-faint">4 bits, 18 Go</span></div>
          <div class="s">un prompt fixe par tâche, température 0</div>
        </div>
        <div class="node spec">
          <div class="eyebrow c-spec">Spécialiste</div>
          <div class="t">SigLIP 2 <span class="c-faint">/</span> YOLO-World-S <span class="c-faint">/</span> CountGD++</div>
          <div class="s">seuil réglé sur 100 images, jamais sur le test</div>
        </div>
      </div>
      <svg class="wires" viewBox="0 0 120 220" preserveAspectRatio="none" aria-hidden="true">
        <path d="M0 46 C60 46 60 110 120 110" /><path d="M0 174 C60 174 60 110 120 110" />
      </svg>
      <div class="node out">
        <div class="eyebrow c-focus">Mêmes sorties</div>
        <div class="t">présence, boîtes, compte</div>
        <div class="s">mêmes métriques sur 400 images, intervalles bootstrap à 95 %</div>
      </div>
    </div>

    <div class="facts step" :class="{ on: step >= 1 }">
      <div class="fact">
        <div class="v">500</div>
        <div class="k">images COCO de POPE<br /><span>100 pour régler, 400 pour tester</span></div>
      </div>
      <div class="fact">
        <div class="v">3 x 2 400</div>
        <div class="k">questions de présence<br /><span>aléatoire, populaire, adversarial</span></div>
      </div>
      <div class="fact">
        <div class="v">4 473</div>
        <div class="k">requêtes boîtes et comptage<br /><span><b>65 %</b> sur une classe absente</span></div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.proto {
  margin-top: 18px;
}
.diagram {
  display: grid;
  grid-template-columns: 200px 70px 1fr 70px 290px;
  align-items: center;
  height: 230px;
}
.mid {
  display: flex;
  flex-direction: column;
  gap: 22px;
}
.node {
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 12px 16px 13px;
}
.node.vlm { border-color: var(--vlm); background: var(--vlm-soft); }
.node.spec { border-color: var(--spec); background: var(--spec-soft); }
.node.out { border: 1px solid var(--focus); background: var(--focus-soft); }
.t {
  margin-top: 4px;
  font-size: 19px;
  color: var(--text);
  line-height: 1.3;
}
.t span { font-size: 15px; }
.s {
  margin-top: 3px;
  font-size: 15.5px;
  color: var(--dim);
}
.wires {
  width: 100%;
  height: 220px;
}
.wires path {
  fill: none;
  stroke: var(--line-2);
  stroke-width: 1.5;
  vector-effect: non-scaling-stroke;
}
.facts {
  margin-top: 22px;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  border-top: 1px solid var(--line);
}
.fact {
  display: flex;
  flex-direction: column;
  gap: 10px;
  padding: 18px 26px 0 0;
}
.fact + .fact {
  padding-left: 26px;
  border-left: 1px solid var(--line);
}
.v {
  font-family: var(--serif);
  font-size: 50px;
  font-weight: 400;
  font-variation-settings: 'opsz' 144;
  line-height: 1;
  white-space: nowrap;
  font-variant-numeric: lining-nums;
}
.k {
  font-size: 18px;
  line-height: 1.35;
  color: var(--text);
}
.k span {
  font-size: 15.5px;
  color: var(--dim);
}
.k b {
  color: var(--focus);
  font-weight: 500;
}
</style>
