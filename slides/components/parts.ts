// Les cinq parties de l'exposé et le nombre de slides principales.
// Une slide déclare `part:` dans son frontmatter ; le reste vient tout seul.

export const PARTS = ['Contexte', 'Revue', 'Expérience', 'Résultats', 'Bilan'] as const

// Slides avant les annexes (couverture et slide de fin comprises).
export const MAIN_SLIDES = 17

export const TALK = 'Fiabilité des VLM'
export const COURSE = 'MA-NTDA / MSE Data Science, HES-SO'

// Nombre au format français : 84.9 -> "84,9"
export const fr = (n: number, d = 1) => n.toFixed(d).replace('.', ',')
