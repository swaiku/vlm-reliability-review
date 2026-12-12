---
part: 5
clicks: 2
---

# Deux façons d'*échouer*

<div class="fail">
  <div class="fcol vlm">
    <div class="fh"><span class="eyebrow c-vlm">VLM</span><span class="ft">trop de faux positifs</span></div>
    <ul>
      <li>Dit « oui » de plus en plus quand les questions deviennent des pièges : <b>49 → 59 %</b></li>
      <li>Rend des boîtes pour <b>23,5 %</b> des classes absentes, contre 6,3 %</li>
      <li>Donne un compte non nul pour <b>9,7 %</b> des classes absentes, contre 1,0 %</li>
    </ul>
  </div>
  <div class="fcol spec step" :class="{ on: $clicks >= 1 }">
    <div class="fh"><span class="eyebrow c-spec">Spécialistes</span><span class="ft">trop de faux négatifs</span></div>
    <ul>
      <li>SigLIP 2 manque environ <b>un tiers</b> des objets présents</li>
      <li>YOLO-World ne trouve que <b>la moitié</b> des vraies boîtes</li>
      <li>CountGD++ compte trop peu pour <b>la plupart</b> des petits groupes</li>
    </ul>
  </div>
</div>

<div class="step syn-call" :class="{ on: $clicks >= 2 }">
  <Callout tag="En pratique">Le VLM pour la présence et les petits comptes, un détecteur pour les boîtes, et <em>toujours un contrôle</em> des classes absentes.</Callout>
</div>

<style>
.fail { margin-top: 34px; display: grid; grid-template-columns: 1fr 1fr; gap: 28px; }
.fcol { --c: var(--vlm); background: var(--panel); border: 1px solid var(--line); border-top: 2px solid var(--c); border-radius: 10px; padding: 18px 26px 20px; }
.fcol.spec { --c: var(--spec); }
.fh { display: flex; align-items: baseline; gap: 14px; }
.ft { font-family: var(--serif); font-style: italic; font-size: 30px; color: var(--c); }
.fcol ul { margin: 14px 0 0; padding-left: 1.05em; font-size: 19px; line-height: 1.42; color: var(--dim); }
.fcol li + li { margin-top: 8px; }
.fcol b { color: var(--text); font-weight: 500; }
.syn-call { margin-top: 30px; }
</style>

<!--
Temps visé 0:45.

Les deux familles échouent de façons opposées.

Le VLM fait trop de faux positifs : il signale des objets qui ne sont pas là. Il dit « oui » de plus en plus souvent quand les questions deviennent des pièges. Il dessine des boîtes pour près d'une classe absente sur quatre. Et il donne un compte non nul pour presque 10 % des classes absentes.

[click] Les spécialistes, eux, font trop de faux négatifs : ils manquent des objets qui sont là. SigLIP 2 manque environ un tiers des objets présents. YOLO-World ne trouve que la moitié des vraies boîtes. CountGD++ compte trop peu pour les petits groupes.

[click] En pratique : le VLM pour la présence et les petits comptes, un détecteur pour les boîtes. Et dans les deux cas, un contrôle des classes absentes, par exemple en demandant à un second modèle de confirmer que la classe est là.
-->
