---
part: 1
eyebrow: Deux familles
clicks: 2
---

# Deux *familles* de modèles

<TwoFamilies :step="$clicks" />

<Takeaway :on="$clicks >= 1">Le VLM écrit du texte, le spécialiste donne un score.</Takeaway>

<!--
Temps visé 0:50.

Nous comparons deux familles de modèles. Le VLM relie un encodeur visuel à un grand modèle de langage. Il lit l'image et le prompt, et il écrit une réponse en texte. Même une boîte est du texte : il faut la lire, puis la convertir en pixels. Et il n'y a aucun score.

[click] En face, les modèles spécialisés. Un détecteur à vocabulaire ouvert comme YOLO-World reçoit le nom de la classe et renvoie des boîtes, chacune avec un score. SigLIP 2 donne un score pour la présence, et CountGD++ est fait pour compter.

[click] On garde les boîtes au-dessus d'un seuil. Un seuil haut manque des objets, un seuil bas en invente. Avec un VLM, on n'a pas ce bouton.
-->
