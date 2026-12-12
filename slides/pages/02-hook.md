---
part: 1
clicks: 3
---

# Un *exemple*

<ExampleShot :step="$clicks" />

<Takeaway :on="$clicks >= 3">Il répond « non »... puis dessine quand même une boîte.</Takeaway>

<!--
Temps visé 1:00.

Voici une image de COCO. Nous avons posé trois questions au VLM, Qwen3.8-27B : est-ce qu'il y a l'objet, où est-il, et combien y en a-t-il. En vert, les annotations de COCO, la vérité terrain.

[click] Pour le sac à dos, tout va bien. Il répond « Yes », il compte 2, et il trouve les deux sacs. YOLO-World, un détecteur spécialisé, n'en garde qu'un seul.

[click] Maintenant, une classe absente : un gant de baseball. Le VLM répond « No » et « 0 ». Parfait... mais quand on lui demande de localiser le gant, il renvoie quand même une boîte.

[click] La boîte est sur la main qui tient la raquette. Et elle n'a pas de score : elle est difficile à filtrer. Une réponse n'est utile que si on peut lui faire confiance. C'est le sujet de notre travail.
-->
