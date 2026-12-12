---
part: 4
eyebrow: Présence
clicks: 2
---

# Résultats : *présence*

<div class="res">
  <div>
    <Legend :items="[['vlm', 'VLM'], ['spec', 'SigLIP 2'], ['spec-dash', 'YOLO-World lu comme détecteur de présence']]" class="res-legend" />
    <Bars
      :groups="[
        { label: 'Aléatoire', values: [93.2, 79.3, 88.2] },
        { label: 'Populaire', values: [88.4, 78.6, 83.6] },
        { label: 'Adversarial', values: [84.9, 73.9, 77.8] },
      ]"
      :series="[{ name: 'VLM', color: 'vlm' }, { name: 'SigLIP 2', color: 'spec' }, { name: 'YOLO-World', color: 'dim' }]"
      :shown="$clicks >= 1 ? 3 : 2"
      :ticks="[0, 25, 50, 75, 100]"
      :width="660" :height="350"
    />
    <p class="small axis-t">F1 (%) par réglage de POPE, des questions faciles aux questions pièges</p>
  </div>
  <div class="side">
    <div class="step" :class="{ on: $clicks >= 1 }">
      <Stat label="Écart de F1 avec YOLO-World, adversarial" value="+7,1 <small>points</small>" tone="vlm">intervalle à 95 % : de 5,0 à 8,9 points</Stat>
    </div>
    <div class="step" :class="{ on: $clicks >= 2 }">
      <Stat label="Réponses « oui » du VLM" value="49 <i>→</i> 59 <small>%</small>" tone="vlm" :size="40">de l'aléatoire à l'adversarial</Stat>
      <Stat label="Précision / rappel du VLM" value="93,8 <i>→</i> 78,3 <small>/ 92,7 %</small>" :size="40">le rappel ne bouge pas : il invente des objets absents</Stat>
    </div>
  </div>
</div>

<Takeaway :on="$clicks >= 2">Le VLM gagne, mais il dit « oui » de plus en plus vite.</Takeaway>

<!--
Temps visé 1:00.

Premier résultat : la présence. En orange le VLM, en bleu SigLIP 2. Le VLM a le meilleur F1 dans les trois réglages.

[click] Un spécialiste plus proche : YOLO-World, lu comme un détecteur de présence. L'écart se réduit, mais le VLM reste devant : plus 7 points de F1 en adversarial, et l'intervalle de confiance exclut zéro.

[click] Mais regardez comment il se trompe. Son rappel reste à 92,7 % : il trouve presque tous les objets présents. Ce qui chute, c'est la précision, de 94 à 78 %. Il dit « oui » de plus en plus souvent, de 49 à 59 %. C'est cohérent avec POPE : les objets qui vont souvent avec ceux de l'image sont plus souvent inventés.
-->
