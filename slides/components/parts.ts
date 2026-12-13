// Nombre de slides principales (couverture et slide de fin comprises), avant les annexes.
export const MAIN_SLIDES = 17

// Nombre au format français : 84.9 -> "84,9"
export const fr = (n: number, d = 1) => n.toFixed(d).replace('.', ',')
