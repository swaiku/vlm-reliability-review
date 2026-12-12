<script setup lang="ts">
// Slide 7 : un chiffre par tâche, tiré de la revue, révélé à chaque clic.
//   step  combien de colonnes sont visibles (1 à 3)
defineProps<{ step: number }>()
</script>

<template>
  <div class="cols">
    <div class="col step" :class="{ on: step >= 1 }">
      <div class="eyebrow">Présence / PVFH-Bench</div>
      <div class="big"><span>98,8</span><i>→</i><span class="c-vlm">28,3</span><small>%</small></div>
      <p>Réponses justes de <b>Gemma-3-27B</b> : objet visible, puis objet absent qui lui ressemble avec une fausse prémisse.</p>
    </div>
    <div class="col step" :class="{ on: step >= 2 }">
      <div class="eyebrow">Localisation / Roboflow100-VL</div>
      <div class="big"><span class="c-spec">15,7</span><i>vs</i><span class="c-vlm">5,6</span><small>mAP</small></div>
      <p><b>Grounding DINO</b> contre <b>Qwen2.5-VL 72B</b>, sans entraînement, sur 100 jeux hors des domaines habituels.</p>
    </div>
    <div class="col step" :class="{ on: step >= 3 }">
      <div class="eyebrow">Comptage / HoloCount</div>
      <div class="big"><span class="c-vlm">20</span><i>/</i><span class="c-vlm">0</span><small>%</small></div>
      <p>Comptes exacts en <b>scène dense</b> : Qwen3.5-27B (mode réflexion) et Gemma3-27B. Plus il y a d'objets, plus le VLM décroche.</p>
    </div>
  </div>
</template>

<style scoped>
.cols {
  margin-top: 40px;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 0;
}
.col {
  padding: 4px 34px 0 0;
}
.col + .col {
  padding-left: 34px;
  border-left: 1px solid var(--line);
}
.big {
  margin-top: 16px;
  display: flex;
  align-items: baseline;
  gap: 12px;
  font-family: var(--serif);
  font-size: 66px;
  font-weight: 400;
  font-variation-settings: 'opsz' 144;
  line-height: 1;
  letter-spacing: -0.02em;
  font-variant-numeric: lining-nums;
}
.big i {
  font-style: normal;
  font-family: var(--sans);
  font-size: 26px;
  color: var(--faint);
}
.big small {
  font-family: var(--sans);
  font-size: 22px;
  color: var(--dim);
  letter-spacing: 0;
}
p {
  margin-top: 18px !important;
  font-size: 18.5px;
  line-height: 1.45;
  color: var(--dim);
}
b {
  color: var(--text);
  font-weight: 500;
}
</style>
