---
part: 5
clicks: 0
---

# Nos *limites*

<div class="lim">
  <div class="li"><span class="eyebrow">Modèle</span><p><b>Un seul VLM</b>, en 4 bits, une seule passe et un seul prompt par tâche.</p></div>
  <div class="li"><span class="eyebrow">Spécialistes</span><p><b>Petits</b> (YOLO-World S) et <b>réglés sur nos images</b>, ce qu'un utilisateur ne pourrait pas faire.</p></div>
  <div class="li"><span class="eyebrow">Images</span><p><b>COCO</b> : des objets courants, sans doute vus pendant l'entraînement du VLM.</p></div>
  <div class="li"><span class="eyebrow">Test</span><p><b>POPE</b> est un test de présence plutôt facile. Pas d'image vide comme contrôle.</p></div>
  <div class="li"><span class="eyebrow">Étiquettes</span><p>Les annotations ont des erreurs : <b>9,3 %</b> des questions « oui » de POPE sont mal étiquetées.</p></div>
  <div class="li"><span class="eyebrow">Fiabilité</span><p><b>Ni stabilité ni calibration</b> mesurées : deux des trois propriétés.</p></div>
</div>

<Takeaway>Ces résultats valent dans notre cadre.</Takeaway>

<style>
.lim { margin-top: 40px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 0 40px; }
.li { padding: 18px 0 26px; border-top: 1px solid var(--line); }
.li p { margin-top: 10px !important; font-size: 20px; line-height: 1.42; color: var(--dim); }
.li b { color: var(--text); font-weight: 500; }
.li .eyebrow { color: var(--focus); }
</style>

<!--
Temps visé 0:35.

Ces résultats ont des limites claires. Nous avons testé un seul VLM, en 4 bits, avec un seul prompt par tâche. Nos spécialistes sont petits, et leurs seuils sont réglés sur nos propres images. Les images COCO sont courantes et sans doute déjà vues par le VLM pendant son entraînement. POPE est un test de présence assez facile, et les annotations elles-mêmes ont des erreurs.
-->
