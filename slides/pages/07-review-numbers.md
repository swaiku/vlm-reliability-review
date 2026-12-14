---
clicks: 3
---

# Trois *chiffres* de la revue

<ReviewStats :step="$clicks" />

<!--
Temps visé 0:55.

Trois chiffres de la revue, un par tâche.

[click] Présence. Sur PVFH-Bench, Gemma-3-27B répond juste à 98,8 % quand l'objet est visible. Mais si l'objet est absent et ressemble à un objet visible, avec une fausse prémisse dans la question, il tombe à 28,3 %.

[click] Localisation. Sur Roboflow100-VL, 100 jeux de données hors des domaines habituels, Grounding DINO atteint 15,7 de mAP sans entraînement, et Qwen2.5-VL seulement 5,6. Les détecteurs restent devant.

[click] Comptage. Toutes les études vont dans le même sens : plus il y a d'objets, plus le VLM se trompe. Sur HoloCount, en scène dense, Qwen3.5-27B compte juste dans 20 % des cas, et Gemma3-27B jamais.
-->
