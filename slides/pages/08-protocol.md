---
part: 3
clicks: 1
---

# Notre *expérience*

Un VLM face à un modèle spécialisé par tâche, sur les images COCO du benchmark POPE.

<Protocol :step="$clicks" />

<Takeaway :on="$clicks >= 1">Même image, même classe, mêmes métriques.</Takeaway>

<!--
Temps visé 0:55.

Voici donc notre expérience. Le principe est simple : les deux modèles reçoivent la même image et le même nom de classe, et leurs sorties passent par les mêmes métriques.

Le VLM est Qwen3.8-27B, en version 4 bits, avec un prompt fixe par tâche et une température de 0. En face : SigLIP 2 pour la présence, YOLO-World pour les boîtes et CountGD++ pour le comptage. Les seuils des spécialistes sont réglés sur 100 images, jamais sur les images de test.

[click] Les données : les 500 images COCO de POPE, 100 pour régler et 400 pour tester. Pour la présence, les questions de POPE dans ses trois réglages : aléatoire, populaire et adversarial. Pour les boîtes et le comptage, 4 473 requêtes. Attention : 65 % portent sur une classe absente. Les intervalles de confiance viennent d'un bootstrap sur les images.
-->
