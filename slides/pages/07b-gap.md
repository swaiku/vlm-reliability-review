---
part: 2
clicks: 1
---

# Ce qui *manque*

Sur les mêmes images réelles, avec un VLM récent : c'est ce qui manque dans la littérature.

<Gap :step="$clicks" />

<Takeaway>Personne ne compare vraiment généraliste et spécialiste.</Takeaway>

<!--
Temps visé 1:00.

C'est le point central de notre revue. On trouve beaucoup d'études sur les VLM d'un côté, et sur les modèles spécialisés de l'autre. Mais presque aucune ne les met face à face, sur les mêmes images.

Pour la présence, il n'y a aucune comparaison avec un spécialiste. Pour la localisation, les comparaisons utilisent des VLM fermés ou anciens, et une mesure, l'AP, que les boîtes d'un VLM ne permettent pas de calculer. Pour le comptage, la seule étude sur les VLM ouverts récents, HoloCount, n'inclut aucun compteur spécialisé.

[click] C'est ce manque qui nous a menés à faire notre propre expérience. Un généraliste contre un spécialiste, à armes égales : les mêmes images, un VLM récent et ouvert, un spécialiste par tâche, et la même façon de compter les erreurs. La voici.
-->
