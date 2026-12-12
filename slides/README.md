# Présentation : Quelle est la fiabilité des modèles vision-langage (VLM) pour l'extraction d'informations visuelles ?

Présentation [Slidev](https://sli.dev) du paper, en français. 13 minutes environ.

## Lancer

Il faut Node.js 20 ou plus.

```bash
cd slides
npm install
npm run dev      # ouvre http://localhost:3030 (vue présentateur : /presenter)
npm run build    # version statique dans dist/
npm run export   # PDF (demande une fois : npm i -D playwright-chromium)
```

## Déroulé

| # | Slide | Temps |
|---|---|---|
| 1 | Couverture | 0:20 |
| 2 | Il répond « non », puis dessine une boîte | 1:00 |
| 3 | Question de recherche et trois tâches | 0:50 |
| 4 | Ce que « fiable » veut dire | 0:35 |
| 5 | VLM et spécialistes | 0:50 |
| 6 | Revue : des preuves inégales | 0:45 |
| 7 | Revue : trois chiffres | 0:55 |
| 8 | Le manque : généraliste contre spécialiste, d'où notre expérience | 1:00 |
| 9 | Protocole | 0:55 |
| 10 | Résultats : présence | 1:00 |
| 11 | Résultats : localisation | 1:05 |
| 12 | Résultats : comptage | 1:05 |
| 13 | Deux façons d'échouer : faux positifs ou faux négatifs | 0:45 |
| 14 | Limites | 0:35 |
| 15 | Ce que ce travail nous a appris | 0:55 |
| 16 | Conclusion et suite | 0:35 |
| 17 | Merci, questions | 0:10 |

Total : 13:20. Viennent ensuite 4 annexes pour les questions : tous les chiffres, les prompts et les seuils, la méthode de la revue, les références.

Le texte à dire est dans les notes de chaque slide (vue présentateur), clic par clic.

## Structure

| Dossier | Contenu |
|---|---|
| `slides.md` | la couverture et la liste des slides |
| `pages/` | une slide par fichier, avec ses notes |
| `components/` | les figures (graphiques, schémas, viseur) |
| `layouts/` | couverture, slide standard, slide de fin |
| `slide-top.vue` | le cadre de chaque slide (coins du viseur, source, échelle des parties) |
| `styles/` | polices et thème |
| `public/` | la figure 1 du paper |

`THEME.md` explique le thème et comment écrire une nouvelle slide.
