# Le thème « Viseur »

L'écran d'un appareil photo, de nuit : fond sombre, trame de points, coins de viseur aux angles de la page, et un cadre d'autofocus jaune qui se pose sur ce qui compte.

## Couleurs

Chaque couleur a un sens. Il n'y en a pas d'autre.

| Nom | Valeur | Sens |
|---|---|---|
| `--focus` | `#f2cf3c` | jaune autofocus : l'emphase du titre, la partie en cours, ce qu'il faut regarder |
| `--vlm` | `#ff8a4c` | orange : le VLM (comme dans la figure du paper) |
| `--spec` | `#5aaeea` | bleu : le modèle spécialisé |
| `--truth` | `#49d17d` | vert : la vérité terrain (COCO) |
| `--text`, `--dim`, `--faint` | gris clairs | texte, texte secondaire, étiquettes |

Ne jamais utiliser l'orange ou le bleu pour décorer : ils désignent toujours un modèle.

## Typographie

- **Titres** : Fraunces (serif). Le titre est simple : il dit le sujet de la slide. Son unique emphase, écrite `*entre étoiles*`, passe en italique dans un cadre d'autofocus. Le message de la slide va en petit tout en bas, dans `<Takeaway>`.
- **Texte** : IBM Plex Sans.
- **Étiquettes et sorties de modèle** : JetBrains Mono, en capitales espacées pour les sur-titres.

Les polices sont locales (paquets `@fontsource`, licence SIL OFL).

## Écrire une slide

Un fichier dans `pages/`, listé dans `slides.md` avec une ligne `src:`.

```md
---
part: 4            # 1 Contexte, 2 Revue, 3 Expérience, 4 Résultats, 5 Bilan
eyebrow: Présence  # optionnel, après le nom de la partie
clicks: 2
---

# Un titre *simple*

Une phrase sous le titre devient le chapeau.

<div class="step" :class="{ on: $clicks >= 1 }">Révélé au premier clic</div>

<Takeaway :on="$clicks >= 1">Le message de la slide, en une phrase.</Takeaway>

<!--
Temps visé 0:45.
Ce qu'il faut dire. [click] Ce qu'il faut dire au clic.
-->
```

Une annexe met `appendix: true` : pas d'échelle, numéro A1, A2...

## Briques

| Composant | Usage |
|---|---|
| `Bars` | histogramme groupé, séries révélées au clic (`shown`) ou groupe mis en avant (`focus`) |
| `Stat` | un chiffre clé avec son étiquette |
| `Takeaway` | le message de la slide, en petit tout en bas |
| `Callout` | un encadré à retenir dans le corps de la slide |
| `Legend` | la légende des modèles |
| `Viewfinder` | l'art de la couverture et de la fin |

## Mouvement

À l'ouverture, chaque bloc fait sa mise au point (flou vers net). Un clic révèle un bloc de la même façon. À l'export PDF, chaque page montre son état final.
