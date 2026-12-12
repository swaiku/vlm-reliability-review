---
part: 5
clicks: 1
---

# *Conclusion*

<div class="concl">
  <div class="answer">
    <div class="eyebrow c-focus">Notre réponse à la question</div>
    <p class="big">Sur ces images, un VLM peut égaler ou battre de petits spécialistes sur certaines tâches.</p>
    <p class="but">Mais il faut contrôler ses <b>fausses détections</b> et ses <b>grands comptes</b>, et il ne donne aucune confiance.</p>
  </div>
  <div class="next step" :class="{ on: $clicks >= 1 }">
    <div class="eyebrow c-focus">Prochaines étapes</div>
    <ul>
      <li>Plus de VLM et de quantifications, comme Gemma 4</li>
      <li>Mesurer l'effet du prompt, ajouter une image vide</li>
      <li>Des questions plus dures (PVFH-Bench) et des images hors domaine</li>
      <li>Donner une <b>confiance</b> au VLM pour mesurer sa calibration</li>
    </ul>
  </div>
</div>

<Takeaway>Un VLM peut gagner, mais pas sans garde-fous.</Takeaway>

<style>
.concl { margin-top: 44px; display: grid; grid-template-columns: 1.15fr 1fr; gap: 56px; }
.answer .big { margin-top: 14px !important; font-family: var(--serif); font-size: 34px; font-weight: 420; line-height: 1.22; color: var(--text); }
.answer .but { margin-top: 18px !important; font-size: 21px; line-height: 1.42; color: var(--dim); }
.answer b, .next b { color: var(--text); font-weight: 500; }
.next { background: var(--panel); border: 1px solid var(--line); border-radius: 10px; padding: 20px 26px 22px; align-self: start; }
.next ul { margin: 12px 0 0; padding-left: 1.05em; font-size: 19px; line-height: 1.42; color: var(--dim); }
.next li + li { margin-top: 8px; }
</style>

<!--
Temps visé 0:35.

Pour conclure, notre réponse à la question. Sur ces images, un VLM peut égaler ou battre de petits spécialistes sur certaines tâches. Mais il faut contrôler ses fausses détections et ses grands comptes, et il ne donne aucune confiance.

[click] Pour aller plus loin : tester plus de VLM, mesurer l'effet du prompt, utiliser des questions plus dures et des images hors domaine. Et surtout, donner une confiance au VLM, par exemple avec les scores de SigLIP 2 ou les probabilités des tokens, pour enfin mesurer sa calibration.
-->
