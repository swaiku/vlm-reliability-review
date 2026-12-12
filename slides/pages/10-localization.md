---
part: 4
eyebrow: Localisation
clicks: 2
---

# Résultats : *localisation*

<div class="res">
  <div>
    <Legend :items="[['vlm', 'VLM'], ['spec', 'YOLO-World']]" class="res-legend" />
    <Bars
      :groups="[
        { label: 'Précision', values: [41.0, 66.7] },
        { label: 'Rappel', values: [61.4, 49.2] },
        { label: 'F1', values: [49.2, 56.6] },
      ]"
      :series="[{ name: 'VLM', color: 'vlm' }, { name: 'YOLO-World', color: 'spec' }]"
      :focus="$clicks === 1 ? 2 : -1"
      :width="660" :height="350"
    />
    <p class="small axis-t">Sur les 4 473 requêtes, en %</p>
  </div>
  <div class="side">
    <div class="step" :class="{ on: $clicks >= 1 }">
      <Stat label="Écart de F1" value="7,4 <small>points</small>" tone="spec">pour YOLO-World, intervalle de 4,1 à 10,6. À IoU 0,75 : 47,0 contre 34,5.</Stat>
    </div>
    <div class="step" :class="{ on: $clicks >= 2 }">
      <Stat label="Classes absentes qui reçoivent une boîte" value="<span class='c-vlm'>23,5</span> <i>vs</i> <span class='c-spec'>6,3</span> <small>%</small>" :size="48">Le VLM trouve plus d'objets, mais il dessine des boîtes sur des objets qui n'existent pas.</Stat>
    </div>
  </div>
</div>

<Takeaway :on="$clicks >= 1">YOLO-World reste devant.</Takeaway>

<!--
Temps visé 1:05.

Deuxième tâche : la localisation. Le VLM a le meilleur rappel : il trouve 61 % des vraies boîtes, contre 49 % pour YOLO-World. Mais sa précision est bien plus basse : 41 % contre 67 %.

[click] Au total, YOLO-World a le meilleur F1, avec 7,4 points d'avance, et l'intervalle exclut zéro. Avec un critère plus strict, une IoU de 0,75, l'écart grandit : les boîtes du VLM sont aussi moins serrées.

[click] D'où vient l'écart ? Surtout des classes absentes. Le VLM rend au moins une boîte pour 23,5 % des classes absentes. YOLO-World pour 6,3 %. C'est le gant de baseball de tout à l'heure, presque quatre fois plus souvent.
-->
