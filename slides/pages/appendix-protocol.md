---
appendix: true
eyebrow: Protocole
---

# Prompts et *seuils*

<div class="appx cols">
<div>

### Prompts du VLM (en anglais)

<p><strong>Présence</strong> : <code>Is there a {class} in the image? Answer yes or no.</code></p>
<p><strong>Localisation</strong> : <code>Locate every {class} in the image. Answer with a JSON list of bounding boxes [x1, y1, x2, y2]. Answer [] if there is none.</code></p>
<p><strong>Comptage</strong> : <code>How many {class} are in the image? Answer with a single number.</code></p>

### Réglages du VLM

<p>Qwen3.8-27B via Ollama, tag <code>qwen3.8:27b</code> (4 bits, 18 Go). Mode de réflexion désactivé, température 0, graine fixe, contexte de 4 096 tokens. Boîtes sur une grille de 0 à 999, converties en pixels. Une réponse illisible compte comme « non », zéro ou aucune boîte.</p>

</div>
<div>

### Spécialistes

<ul>
<li><strong>SigLIP 2</strong> (so400m, 384 px) : score de « a photo of a {class} », seuil qui maximise l'exactitude sur les images de réglage, pour chaque réglage de POPE.</li>
<li><strong>YOLO-World</strong> (yolov8s-worldv2) : boîtes au-dessus de 0,001, puis seuil qui maximise le F1 à IoU 0,5.</li>
<li><strong>CountGD++</strong> : nom de classe seul, sans exemples visuels, image redimensionnée à 800 px. Seuil qui minimise la MAE (0,35 ; défaut des auteurs 0,23).</li>
</ul>

### Statistiques

<p>Intervalles à 95 % par bootstrap sur les 400 images (1 000 tirages). On tire des images et non des requêtes, car les requêtes d'une même image sont corrélées.</p>

</div>
</div>
