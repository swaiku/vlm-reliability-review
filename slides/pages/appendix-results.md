---
appendix: true
eyebrow: Résultats complets
---

# Tous les *chiffres*

<div class="rt">
<table class="rtab">
  <thead><tr><th>Mesure</th><th class="c-vlm">VLM</th><th class="c-spec">Spécialiste</th><th class="c-dim">YOLO-World (présence)</th></tr></thead>
  <tbody>
    <tr class="sec"><td colspan="4">Présence : exactitude / F1 (%) / spécialiste SigLIP 2</td></tr>
    <tr><td>aléatoire</td><td>93,3 / 93,2</td><td>81,9 / 79,3</td><td>88,6 / 88,2</td></tr>
    <tr><td>populaire</td><td>87,9 / 88,4</td><td>81,4 / 78,6</td><td>83,6 / 83,6</td></tr>
    <tr><td>adversarial</td><td>83,5 / 84,9</td><td>76,3 / 73,9</td><td>78,9 / 77,8</td></tr>
  </tbody>
</table>
<table class="rtab">
  <tbody>
    <tr class="sec"><td colspan="3">Localisation à IoU 0,5 (%) / YOLO-World</td></tr>
    <tr><td>précision / rappel / F1</td><td>41,0 / 61,4 / 49,2</td><td>66,7 / 49,2 / 56,6</td></tr>
    <tr><td>F1, requêtes positives</td><td>55,9</td><td>58,6</td></tr>
    <tr><td>classes absentes avec une boîte</td><td>23,5</td><td>6,3</td></tr>
    <tr class="sec"><td colspan="3">Comptage : exact (%) / MAE / CountGD++</td></tr>
    <tr><td>toutes les requêtes</td><td>80,0 / 0,41</td><td>74,4 / 0,85</td></tr>
    <tr><td>vrai compte 0</td><td>90,3 / 0,11</td><td>99,0 / 0,03</td></tr>
    <tr><td>vrai compte 1 à 3</td><td>71,1 / 0,34</td><td>32,5 / 1,15</td></tr>
    <tr><td>vrai compte 4 à 9</td><td>9,6 / 3,02</td><td>14,4 / 4,13</td></tr>
    <tr><td>vrai compte 10 et plus</td><td>7,1 / 6,62</td><td>7,1 / 17,8</td></tr>
  </tbody>
</table>
</div>

<style>
.rt { margin-top: 24px; display: grid; grid-template-columns: 1fr 1fr; gap: 44px; align-items: start; }
.rtab { width: 100%; border-collapse: collapse; font-size: 16px; font-variant-numeric: tabular-nums; }
.rtab th { font-family: var(--mono); font-size: 11.5px; font-weight: 400; letter-spacing: 0.12em; text-transform: uppercase; text-align: left; padding: 6px 8px; border-bottom: 1px solid var(--line-2); }
.rtab td { padding: 7px 8px; border-bottom: 1px solid var(--line); color: var(--text); }
.rtab td:first-child { color: var(--dim); }
.rtab tr.sec td { font-family: var(--mono); font-size: 11.5px; letter-spacing: 0.1em; text-transform: uppercase; color: var(--focus); padding-top: 14px; border-bottom-color: var(--line-2); }
</style>
