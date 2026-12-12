<script setup lang="ts">
// Slide 6 : le tableau 1 du paper. Ce que la revue a trouvé, par tâche et par question.
//   step 0  le tableau
//   step 1  le cadre d'autofocus sur le trou que notre expérience vise : présence x spécialiste
defineProps<{ step: number }>()

type L = 'found' | 'limited' | 'none'
const cols = ['VLM récents, test indépendant', 'Comparé à un spécialiste', 'Robustesse au prompt', 'Confiance des sorties']
const rows: { task: string; v: L[] }[] = [
  { task: 'Présence', v: ['limited', 'none', 'none', 'limited'] },
  { task: 'Localisation', v: ['limited', 'found', 'limited', 'none'] },
  { task: 'Comptage', v: ['limited', 'found', 'none', 'limited'] },
]
const word: Record<L, string> = { found: 'Trouvé', limited: 'Limité', none: 'Aucune étude' }
</script>

<template>
  <div class="mx">
    <div class="grid">
      <div />
      <div v-for="c in cols" :key="c" class="ch">{{ c }}</div>
      <template v-for="(r, ri) in rows" :key="r.task">
        <div class="rh">{{ r.task }}</div>
        <div
          v-for="(v, ci) in r.v"
          :key="ci"
          class="cell"
          :class="[v, { target: ri === 0 && ci === 1 && step >= 1, quiet: step >= 1 && !(ri === 0 && ci === 1) }]"
        >
          <span class="mk" />{{ word[v] }}
        </div>
      </template>
    </div>
    <div class="key">
      <span><i class="mk found" />Trouvé : plusieurs études, dont une indépendante</span>
      <span><i class="mk limited" />Limité : une étude, modèles anciens ou fermés, ou non indépendante</span>
      <span><i class="mk none" />Aucune étude trouvée</span>
    </div>
  </div>
</template>

<style scoped>
.mx {
  margin-top: 32px;
}
.grid {
  display: grid;
  grid-template-columns: 190px repeat(4, 1fr);
  gap: 8px;
}
.ch {
  font-family: var(--mono);
  font-size: 12px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--faint);
  line-height: 1.4;
  padding: 0 4px 8px;
  align-self: end;
}
.rh {
  display: flex;
  align-items: center;
  font-family: var(--serif);
  font-size: 26px;
  font-weight: 460;
}
.cell {
  position: relative;
  height: 74px;
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 0 18px;
  border-radius: 6px;
  font-size: 19px;
  background: var(--panel);
  border: 1px solid var(--line);
  transition: opacity 0.35s var(--ease);
}
.mk {
  display: inline-block;
  flex: none;
  width: 14px;
  height: 14px;
  border-radius: 50%;
}
.mk.found, .found .mk { background: var(--text); }
.mk.limited, .limited .mk { background: linear-gradient(90deg, var(--text) 50%, transparent 50%); border: 1.5px solid var(--text); box-sizing: border-box; }
.mk.none, .none .mk { border: 1.5px dashed var(--faint); box-sizing: border-box; }
.found { color: var(--text); }
.limited { color: var(--dim); }
.none { color: var(--faint); background: transparent; border-style: dashed; }
.cell.quiet {
  opacity: 0.35;
}
.cell.target {
  color: var(--focus);
  border-color: transparent;
  background: var(--focus-soft);
  animation: lockin 0.6s var(--ease-out) both;
}
.cell.target .mk {
  border-color: var(--focus);
}
.cell.target::before {
  content: '';
  position: absolute;
  inset: -7px;
  --b: var(--focus);
  --l: 18px;
  background:
    linear-gradient(var(--b), var(--b)) left top / var(--l) 2.5px,
    linear-gradient(var(--b), var(--b)) left top / 2.5px var(--l),
    linear-gradient(var(--b), var(--b)) right top / var(--l) 2.5px,
    linear-gradient(var(--b), var(--b)) right top / 2.5px var(--l),
    linear-gradient(var(--b), var(--b)) left bottom / var(--l) 2.5px,
    linear-gradient(var(--b), var(--b)) left bottom / 2.5px var(--l),
    linear-gradient(var(--b), var(--b)) right bottom / var(--l) 2.5px,
    linear-gradient(var(--b), var(--b)) right bottom / 2.5px var(--l);
  background-repeat: no-repeat;
}
@keyframes lockin {
  0% { transform: scale(1.12); }
  100% { transform: none; }
}
.key {
  margin-top: 22px;
  display: flex;
  gap: 28px;
  font-size: 14.5px;
  color: var(--faint);
}
.key span {
  display: flex;
  align-items: center;
  gap: 8px;
}
</style>
