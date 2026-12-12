---
part: 4
eyebrow: Comptage
clicks: 2
---

# Résultats : *comptage*

<div class="res">
  <div>
    <Legend :items="[['vlm', 'VLM'], ['spec', 'CountGD++']]" class="res-legend" />
    <Bars
      :groups="[
        { label: '0', values: [90.3, 99.0], note: '2 897 requêtes' },
        { label: '1 à 3', values: [71.1, 32.5], note: '1 325' },
        { label: '4 à 9', values: [9.6, 14.4], note: '167' },
        { label: '10 et plus', values: [7.1, 7.1], note: '84' },
      ]"
      :series="[{ name: 'VLM', color: 'vlm' }, { name: 'CountGD++', color: 'spec' }]"
      :focus="$clicks === 1 ? 1 : $clicks === 2 ? 3 : -1"
      :width="660" :height="350"
    />
    <p class="small axis-t">Comptes exacts (%) selon le vrai nombre d'objets</p>
  </div>
  <div class="side">
    <Stat label="Erreur absolue moyenne (MAE)" value="<span class='c-vlm'>0,41</span> <i>vs</i> <span class='c-spec'>0,85</span>" :size="48">écart de 0,44 objet, intervalle de 0,28 à 0,61</Stat>
    <div class="step" :class="{ on: $clicks >= 1 }">
      <Stat label="De 1 à 3 objets" value="749 <small>sur 1 325</small>" tone="spec" :size="40">fois où CountGD++ compte trop peu</Stat>
    </div>
    <div class="step" :class="{ on: $clicks >= 2 }">
      <div class="eyebrow cl-t">10 objets et plus : compte moyen</div>
      <CountLine />
    </div>
  </div>
</div>

<Takeaway :on="$clicks >= 1">Le VLM gagne sur les petits groupes.</Takeaway>

<style>
.res .side { display: flex; flex-direction: column; gap: 4px; padding-top: 22px; }
.cl-t { padding-top: 12px; border-top: 1px solid var(--line); margin-bottom: 4px; }
</style>

<!--
Temps visé 1:05.

Troisième tâche : le comptage. Sur toutes les requêtes, le VLM fait moins d'erreurs : 0,41 objet en moyenne, contre 0,85 pour CountGD++. L'intervalle exclut zéro.

Quand l'objet est absent, CountGD++ dit presque toujours zéro, mieux que le VLM.

[click] L'avance du VLM vient des petits groupes, de 1 à 3 objets : 71 % de comptes exacts, contre 33 %. CountGD++ compte trop peu dans 749 cas sur 1 325. Il est utilisé ici sans exemples visuels, hors de son cadre d'entraînement.

[click] À partir de 4 objets, les deux sont rarement exacts. Avec 10 objets ou plus, ils se trompent dans des sens opposés : pour 12 objets en moyenne, le VLM en compte 5,5, et CountGD++ 24,4. Une partie de cet excès vient sans doute d'objets que COCO n'annote pas un par un.
-->
