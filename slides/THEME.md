# Le thème

Un fond nuit uni, du texte clair, deux polices, et quatre couleurs qui ont chacune un sens. Pas de décor : chaque slide est un titre et ce qu'il faut regarder.

## Couleurs

Chaque couleur a un sens. Il n'y en a pas d'autre.

| Nom | Valeur | Sens |
|---|---|---|
| `--focus` | `#f2cf3c` | jaune : ce qu'il faut regarder (une cellule, un écart) |
| `--vlm` | `#ff8a4c` | orange : le VLM (comme dans la figure du paper) |
| `--spec` | `#5aaeea` | bleu : le modèle spécialisé |
| `--truth` | `#49d17d` | vert : la vérité terrain (COCO) |
| `--text`, `--dim`, `--faint` | gris clairs | texte, texte secondaire, étiquettes |

Ne jamais utiliser l'orange ou le bleu pour décorer : ils désignent toujours un modèle.

## Typographie

- **Titres** : Fraunces (serif). Le titre est simple : il dit le sujet de la slide. Son unique emphase, écrite `*entre étoiles*`, passe en italique. Le message de la slide va en petit tout en bas, dans `<Takeaway>`.
- **Texte** : IBM Plex Sans.
- **Sorties de modèle et code** : JetBrains Mono, seulement pour ce qui est du code ou une sortie brute. Les étiquettes sont en IBM Plex Sans.

Les polices sont locales (paquets `@fontsource`, licence SIL OFL).

## Écrire une slide

Un fichier dans `pages/`, listé dans `slides.md` avec une ligne `src:`.

```md
---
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

Une annexe met `appendix: true` : numéro A1, A2...

## Briques

| Composant | Usage |
|---|---|
| `Bars` | histogramme groupé, séries révélées au clic (`shown`) ou groupe mis en avant (`focus`) |
| `Stat` | un chiffre clé avec son étiquette |
| `Takeaway` | le message de la slide, en petit tout en bas |
| `Callout` | un encadré à retenir dans le corps de la slide |
| `Legend` | la légende des modèles |

## Mouvement

Un clic révèle un bloc par un fondu. À l'export PDF, chaque page montre son état final.
