<script setup lang="ts">
// Slide 8 : le manque que la revue laisse, tâche par tâche, puis l'expérience qui en découle.
//   step 0  pour chaque tâche : ce qui existe, et ce qui manque (en jaune)
//   step 1  « D'où notre expérience » : les quatre choix qui répondent à ce manque
defineProps<{ step: number }>()

const tasks = [
  {
    name: 'Présence',
    has: 'Des tests d\'hallucination (POPE, AMBER), surtout sur des modèles de 2023.',
    miss: 'Aucune comparaison avec un spécialiste.',
  },
  {
    name: 'Localisation',
    has: 'Des comparaisons avec des détecteurs, mais avec des VLM fermés ou anciens, et en AP.',
    miss: 'Aucun VLM récent et ouvert face à un détecteur, à un point de fonctionnement fixe.',
  },
  {
    name: 'Comptage',
    has: 'Des VLM fermés face à des compteurs. Les VLM ouverts récents, testés seuls (HoloCount).',
    miss: 'Aucun VLM ouvert récent face à un compteur spécialisé.',
  },
]
const choices = [
  ['Mêmes images', '500 photos COCO, les mêmes pour tous'],
  ['VLM récent et ouvert', 'Qwen3.8-27B'],
  ['Un spécialiste par tâche', 'SigLIP 2, YOLO-World, CountGD++'],
  ['Même point de comparaison', 'F1 à un seuil fixe, pas d\'AP'],
]
</script>

<template>
  <div class="gap">
    <div class="tasks" :class="{ quiet: step >= 1 }">
      <div v-for="t in tasks" :key="t.name" class="task">
        <div class="name">{{ t.name }}</div>
        <div class="row"><span class="k">Existe</span><p>{{ t.has }}</p></div>
        <div class="row miss"><span class="k">Manque</span><p>{{ t.miss }}</p></div>
      </div>
    </div>

    <div class="ours step" :class="{ on: step >= 1 }">
      <div class="lead">
        <span class="eyebrow c-focus">D'où notre expérience</span>
        <span class="t">Généraliste contre spécialiste, à armes égales</span>
      </div>
      <div class="choices">
        <div v-for="[k, v] in choices" :key="k" class="ch">
          <b>{{ k }}</b>
          <span>{{ v }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.gap {
  margin-top: 30px;
}
.tasks {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 22px;
  transition: opacity 0.35s var(--ease);
}
.tasks.quiet {
  opacity: 0.55;
}
.task {
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 16px 20px 18px;
}
.name {
  font-family: var(--serif);
  font-size: 27px;
  font-weight: 460;
  margin-bottom: 10px;
}
.row {
  display: flex;
  gap: 12px;
  align-items: baseline;
}
.row + .row {
  margin-top: 10px;
}
.k {
  width: 62px;
  flex: none;
  font-family: var(--mono);
  font-size: 10.5px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--faint);
}
.row p {
  font-size: 17px;
  line-height: 1.4;
  color: var(--dim);
}
.miss .k {
  color: var(--focus);
}
.miss p {
  color: var(--text);
  font-weight: 500;
}
.ours {
  position: relative;
  margin-top: 26px;
  display: grid;
  grid-template-columns: 290px 1fr;
  gap: 26px;
  align-items: center;
  padding: 18px 24px;
  border: 1px solid var(--focus);
  border-radius: 10px;
  background: var(--focus-soft);
}
.lead {
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.lead .t {
  font-family: var(--serif);
  font-style: italic;
  font-size: 24px;
  line-height: 1.2;
}
.choices {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 18px;
}
.ch {
  display: flex;
  flex-direction: column;
  gap: 4px;
  padding-left: 14px;
  border-left: 1px solid rgba(242, 207, 60, 0.45);
}
.ch b {
  font-weight: 500;
  font-size: 16.5px;
  color: var(--text);
  line-height: 1.3;
}
.ch span {
  font-size: 14.5px;
  color: var(--dim);
  line-height: 1.35;
}
</style>
