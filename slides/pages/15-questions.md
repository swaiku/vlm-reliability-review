---
layout: closing
left: Merci
---

<h1>Merci.<br><em>Questions ?</em></h1>

<p class="repo"><span class="mono">github.com/swaiku/vlm-reliability-review</span></p>

<style>
.repo { margin-top: 34px !important; font-size: 20px; color: var(--dim); }
</style>

<!--
Temps visé 0:10.

Merci pour votre attention. Le code, les résultats et le paper sont sur GitHub. Nous répondons volontiers à vos questions.

Questions possibles :
- Pourquoi un seul VLM ? C'est notre première limite. D'autres VLM peuvent se comporter autrement : Gemma3-27B et Qwen3-VL-8B diffèrent nettement sur PVFH-Bench et HoloCount. Tester plus de VLM, comme Gemma 4, est la première étape suivante.
- Pourquoi la précision du VLM baisse-t-elle en adversarial ? Les questions adversariales portent sur des objets absents qui vont souvent avec ceux de l'image. POPE avait déjà montré que ces objets sont plus souvent inventés, et AMBER trouve un biais vers « oui ».
- Le VLM a-t-il vu COCO ? Sans doute, mais nous ne pouvons pas le vérifier. C'est pour cela que les images hors domaine sont la prochaine étape.
- Pourquoi pas l'AP ? Les boîtes du VLM n'ont pas de score, donc pas de courbe précision-rappel. On compare à un point de fonctionnement fixe, avec le F1.
- Et le coût ? Les poids du VLM font 18 Go. YOLO-World S a cent à mille fois moins de paramètres. Nous ne l'avons pas mesuré.
-->
