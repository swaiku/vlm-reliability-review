---
part: 5
clicks: 2
---

# Ce que nous avons *appris*

<div class="learn">
  <div class="lcol shown">
    <div class="lh"><span class="eyebrow" style="color: var(--text)">Montré par l'expérience</span><span class="ls">COCO, un VLM, de petits spécialistes</span></div>
    <ul>
      <li><b>Présence</b> : le VLM a le meilleur F1, de 4,8 à 13,9 points devant SigLIP 2 et YOLO-World.</li>
      <li><b>Comptage</b> : moins d'erreurs que CountGD++ (MAE 0,41 contre 0,85), grâce aux petits groupes.</li>
      <li><b>Localisation</b> : YOLO-World garde 7,4 points d'avance en F1.</li>
      <li>Aucun n'est meilleur partout : le VLM fait des <b>faux positifs</b>, les spécialistes des <b>faux négatifs</b>.</li>
    </ul>
    <p class="lnote">Chaque écart a un intervalle qui exclut zéro.</p>
  </div>
  <div class="lside">
    <div class="lcol review step" :class="{ on: $clicks >= 1 }">
      <div class="lh"><span class="eyebrow c-focus">Appris de la revue</span></div>
      <ul>
        <li>La comparaison VLM contre spécialiste est <b>rarement faite</b>.</li>
        <li><b>Aucune étude</b> pour la présence, aucun test indépendant des Qwen et Gemma récents pour la localisation.</li>
      </ul>
    </div>
    <div class="lcol notshown step" :class="{ on: $clicks >= 2 }">
      <div class="lh"><span class="eyebrow">Pas montré</span></div>
      <ul>
        <li>Que le VLM peut <b>remplacer</b> un spécialiste pour la présence : POPE est facile, nos spécialistes sont petits, les images sont sans doute déjà vues.</li>
        <li>Que le VLM est <b>fiable au sens large</b> : ni calibration ni robustesse mesurées.</li>
      </ul>
    </div>
  </div>
</div>

<style>
.learn { margin-top: 24px; align-items: start; display: grid; grid-template-columns: 1.1fr 1fr; gap: 24px; }
.lside { display: flex; flex-direction: column; gap: 14px; }
.lcol { background: var(--panel); border: 1px solid var(--line); border-radius: 10px; padding: 14px 22px 15px; }
.lcol.shown { border-top: 2px solid var(--text); }
.lcol.review { border-top: 2px solid var(--focus); }
.lcol.notshown { border: 1px dashed var(--line-2); background: transparent; }
.lh { display: flex; align-items: baseline; justify-content: space-between; gap: 12px; }
.ls { font-size: 14px; color: var(--faint); }
.lcol ul { margin: 10px 0 0; padding-left: 1.05em; font-size: 17px; line-height: 1.38; color: var(--dim); }
.lcol li + li { margin-top: 6px; }
.lcol b { color: var(--text); font-weight: 500; }
.lnote { margin-top: 12px !important; font-size: 14.5px; color: var(--faint); }
</style>

<!--
Temps visé 0:55.

Qu'avons-nous appris ? D'abord, ce que l'expérience montre, dans notre cadre : des photos COCO, un seul VLM et de petits spécialistes. Pour la présence, le VLM a le meilleur F1, devant SigLIP 2 et devant YOLO-World. Pour le comptage, il fait moins d'erreurs que CountGD++, grâce aux petits groupes. Pour la localisation, YOLO-World reste devant. Et aucun modèle n'est meilleur partout : le VLM fait des faux positifs, les spécialistes des faux négatifs. Chaque écart a un intervalle de confiance qui exclut zéro.

[click] Ensuite, ce que la revue nous apprend : cette comparaison est rarement faite. Nous n'avons trouvé aucune étude pour la présence, et aucun test indépendant des Qwen et Gemma récents pour la localisation.

[click] Enfin, ce que nous ne pouvons pas conclure. Nous ne pouvons pas dire que le VLM peut remplacer un spécialiste pour la présence : POPE est un test facile, nos spécialistes sont petits, et le VLM a sans doute déjà vu ces images. Et nous ne pouvons pas dire qu'il est fiable au sens large, car nous n'avons mesuré ni la calibration, ni la robustesse.
-->
