<script setup lang="ts">
// Slide 5 : les deux familles de modèles, côte à côte.
//   step 0  le VLM : image et prompt en entrée, du texte en sortie, sans score
//   step 1  le spécialiste : des boîtes, chacune avec un score
//   step 2  le seuil : on garde les boîtes au-dessus, les autres s'éteignent
import { fr } from './parts'

defineProps<{ step: number }>()
const T = 0.35
const dets = [0.91, 0.58, 0.29, 0.07]
</script>

<template>
  <div class="fam">
    <div class="panel vlm">
      <div class="ph">
        <span class="eyebrow c-vlm">VLM</span>
        <span class="who">Qwen3.8-27B</span>
      </div>
      <div class="flow">
        <span>image + prompt</span><i /><span>encodeur visuel</span><i /><span>LLM</span><i /><span class="hl">texte</span>
      </div>
      <pre class="out"><span class="c-faint">```json</span>
[{"bbox_2d": [510, 597, 545, 650]}]
<span class="c-faint">// pas de score, pas de seuil</span>
<span class="c-faint">```</span></pre>
      <ul>
        <li>La boîte est <b>du texte</b> : il faut la lire et la convertir en pixels.</li>
        <li>Une seule réponse, <b>aucun score</b>.</li>
      </ul>
    </div>

    <div class="panel spec step" :class="{ on: step >= 1 }">
      <div class="ph">
        <span class="eyebrow c-spec">Spécialiste</span>
        <span class="who">YOLO-World, SigLIP 2, CountGD++</span>
      </div>
      <div class="flow">
        <span>image + classe</span><i /><span>détecteur</span><i /><span class="hl">boîtes + scores</span>
      </div>
      <div class="dets">
        <span class="ex mono">exemple</span>
        <div v-for="(s, i) in dets" :key="i" class="det" :class="{ gone: step >= 2 && s < T }">
          <span class="mono lbl">boîte {{ i + 1 }}</span>
          <span class="track"><span class="fill" :style="{ width: s * 100 + '%' }" /></span>
          <span class="mono sc">{{ fr(s, 2) }}</span>
        </div>
        <div class="thr step" :class="{ on: step >= 2 }" :style="{ left: `calc(84px + (100% - 84px - 52px) * ${T})` }">
          <span class="mono">seuil {{ fr(T, 2) }}</span>
        </div>
      </div>
      <ul>
        <li>Un <b>seuil</b> choisit les boîtes gardées.</li>
        <li>Haut : on manque des objets. Bas : on en invente.</li>
      </ul>
    </div>
  </div>
</template>

<style scoped>
.fam {
  margin-top: 30px;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 28px;
}
.panel {
  --c: var(--vlm);
  background: var(--panel);
  border: 1px solid var(--line);
  border-top: 2px solid var(--c);
  border-radius: 10px;
  padding: 18px 24px 20px;
}
.panel.spec {
  --c: var(--spec);
}
.ph {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
}
.who {
  font-size: 15px;
  color: var(--dim);
}
.flow {
  margin-top: 16px;
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: nowrap;
  font-size: 14.5px;
}
.flow span {
  padding: 5px 10px;
  border: 1px solid var(--line-2);
  border-radius: 4px;
  color: var(--text);
  white-space: nowrap;
}
.flow span.hl {
  border-color: var(--c);
  color: var(--c);
}
.flow i {
  flex: none;
  width: 14px;
  height: 1px;
  background: var(--dim);
  position: relative;
}
.flow i::after {
  content: '';
  position: absolute;
  right: -1px;
  top: -3px;
  border: 3.5px solid transparent;
  border-left: 5px solid var(--dim);
  border-right: 0;
}
.out {
  margin: 18px 0 0;
  padding: 14px 16px;
  height: 128px;
  box-sizing: border-box;
  background: #0b0e13;
  border: 1px solid var(--line);
  border-radius: 6px;
  font-family: var(--mono);
  font-size: 15px;
  line-height: 1.55;
  color: var(--vlm);
  white-space: pre;
}
ul {
  margin: 16px 0 0;
  padding-left: 1.05em;
  font-size: 18px;
  line-height: 1.45;
  color: var(--dim);
}
li + li {
  margin-top: 4px;
}
b {
  color: var(--text);
  font-weight: 500;
}
.dets {
  position: relative;
  margin-top: 18px;
  height: 128px;
  padding: 10px 0;
  box-sizing: border-box;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.ex {
  position: absolute;
  right: 0;
  top: -16px;
  font-size: 10.5px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--faint);
}
.det {
  display: flex;
  align-items: center;
  gap: 12px;
  transition: opacity 0.35s var(--ease);
}
.det.gone {
  opacity: 0.28;
}
.lbl {
  width: 72px;
  font-size: 13px;
  color: var(--dim);
}
.track {
  flex: 1;
  height: 10px;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 2px;
}
.fill {
  display: block;
  height: 100%;
  background: var(--spec);
  border-radius: 2px;
}
.sc {
  width: 40px;
  font-size: 14px;
  text-align: right;
  color: var(--text);
}
.thr {
  position: absolute;
  top: -6px;
  bottom: -6px;
  border-left: 2px dashed var(--focus);
}
.thr span {
  position: absolute;
  top: -18px;
  left: 6px;
  font-size: 11.5px;
  color: var(--focus);
  white-space: nowrap;
}
</style>
