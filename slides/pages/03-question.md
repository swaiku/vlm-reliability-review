---
part: 1
clicks: 3
---

# Notre *question*

Jusqu'où les VLM sont-ils fiables pour extraire de l'information d'images réelles ? Nous regardons trois tâches.

<TaskCards :step="$clicks" />

<!--
Temps visé 0:50.

Notre question : jusqu'où les VLM sont-ils fiables pour extraire de l'information visuelle sur des images réelles ? Nous la regardons sur trois tâches.

[click] La présence : est-ce qu'il y a un sac à dos ? La réponse est oui ou non. On mesure l'exactitude et le F1.

[click] La localisation : où est chaque sac ? La réponse est une liste de boîtes. Une boîte est juste si elle recouvre assez la vraie boîte : une IoU, intersection sur union, d'au moins 0,5.

[click] Le comptage : combien de sacs ? On mesure la part de comptes exacts et l'erreur absolue moyenne, la MAE.
-->
