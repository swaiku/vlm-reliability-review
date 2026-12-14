<script setup lang="ts">
// Slide 4 : les trois propriétés de la fiabilité.

const props3 = [
  { n: 'Correct', d: 'La sortie est juste, et le modèle sait dire qu\'un objet est absent.', ex: 'Ne pas inventer de gant.' },
  { n: 'Stable', d: 'La sortie tient si l\'on reformule le prompt ou si les images changent de domaine.', ex: 'Même réponse, autre formulation.' },
  { n: 'Calibré', d: 'La confiance du modèle correspond à ses vraies chances d\'avoir raison.', ex: '« Sûr à 90 % » veut dire juste 9 fois sur 10.' },
]
</script>

<template>
  <div class="rel">
    <div v-for="(p, i) in props3" :key="p.n" class="prop">
      <div class="idx">{{ i + 1 }}</div>
      <div class="name">{{ p.n }}</div>
      <div class="d">{{ p.d }}</div>
      <div class="ex">{{ p.ex }}</div>
    </div>
  </div>
</template>

<style scoped>
.rel {
  margin-top: 46px;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 0;
  border-top: 1px solid var(--line);
}
.prop {
  position: relative;
  padding: 26px 30px 0 0;
}
.prop + .prop {
  padding-left: 30px;
  border-left: 1px solid var(--line);
}
.idx {
  font-family: var(--mono);
  font-size: 13px;
  color: var(--focus);
}
.name {
  margin-top: 6px;
  font-family: var(--serif);
  font-size: 40px;
  font-weight: 460;
  line-height: 1.1;
}
.d {
  margin-top: 14px;
  font-size: 20px;
  line-height: 1.4;
  color: var(--text);
}
.ex {
  margin-top: 12px;
  font-family: var(--serif);
  font-style: italic;
  font-size: 18px;
  color: var(--dim);
}
</style>
