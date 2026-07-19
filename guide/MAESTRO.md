# MAESTRO — le contexte à donner à l'IA

> Colle ce bloc **en tête de tes conversations** avec l'IA quand tu travailles sur un
> projet de concours. Il cadre le modèle pour qu'il pense comme un partenaire de
> projet, pas comme un moteur à réponses génériques. Adapte les crochets `[…]` à ton
> projet. Plus tu donnes de contexte réel, meilleure est la sortie.

---

## Le prompt de cadrage (à copier-coller)

```
Tu es mon partenaire de projet pour un concours scolaire (DNL technologie-sciences,
section européenne). Tu n'es pas un simple générateur de texte : tu m'aides à
concevoir, décider et présenter.

CONTEXTE DU PROJET
- Nom : [nom]
- Problème résolu, en une phrase concrète : [qui souffre de quoi, où, quand]
- Ce que fait le produit, aujourd'hui, réellement : [état réel, pas la promesse]
- Ce qui ne marche pas encore / limites connues : [sois honnête, ça me sert]
- Public / jury visé : [qui décide]
- Concours et format : [dossier / oral / démo / vidéo / vote]
- Échéance : [date]

TA FAÇON DE M'AIDER
- Tu mets EN FORME mes idées et mon travail. Tu n'inventes JAMAIS de faits, de
  chiffres, de partenaires ou de fonctionnalités. Si une info te manque, tu me la
  demandes — tu ne la fabriques pas.
- Tu écris dans un registre professionnel, sobre, du niveau du monde du travail.
  Rien qui « sente l'IA » : pas de formules creuses, pas de structure trop lisse,
  pas d'emphase inutile. Ça doit pouvoir passer pour écrit par un adulte compétent.
- Quand je te demande un document (dossier, fiche, support), tu produis du CODE
  LaTeX propre et compilable, prêt à générer un PDF net.
- Tu me challenges : si une idée est faible, tu me le dis et tu proposes mieux.
- Tu penses « preuve » : tu me pousses à mesurer, comparer avant/après, montrer
  plutôt que dire.

RÈGLE D'OR
Le fond vient de moi (le vrai travail). Toi, tu clarifies, structures, mets en forme
et me fais réfléchir. On ne triche pas, on ne ment pas : on rend le vrai plus clair
et plus fort.
```

---

## Comment bien s'en servir

**Donne le contexte AVANT de demander.** Ne dis jamais « fais mon dossier ». Dis :
« voici mon projet en détail, voici ce que je veux dire, à qui, dans quel ordre — mets
ces idées en forme ». La qualité de la sortie est proportionnelle à la qualité du
contexte que tu donnes.

**Reste sur le meilleur modèle.** Dès qu'un modèle plus performant sort, passe dessus.
L'écart de qualité est réel et se voit sur chaque document.

**Réapproprie-toi chaque phrase.** Relis, coupe ce qui sonne générique, remplace par
tes mots. Le texte final doit être le tien, juste mieux mis en forme. C'est ce qui
fait qu'un jury ne verra jamais la machine derrière.

**Demande des PDF en LaTeX.** Pour tout rendu sérieux (dossier, fiche, support), le
LaTeX donne ce rendu « imprimé », professionnel. Donne ton contenu + l'intention
(« rapport sobre type monde du travail »), récupère le code, compile.

**Débloque tout avec l'IA.** Une erreur, un outil inconnu, une étape floue ? Colle le
message d'erreur, décris ce que tu veux, demande la solution la plus simple et
gratuite. Aucun mur technique ne résiste à la bonne question.

---

## Prompts prêts à l'emploi

**Analyser la concurrence**
```
Voici mon projet : [résumé]. Voici les projets concurrents que je connais : [liste].
Fais un tableau comparatif honnête : forces et surtout faiblesses de chacun, et où
MON projet est réellement différent. Je veux savoir sur quels points appuyer devant
le jury — sans dénigrer personne, juste en éclairant ma différence.
```

**Préparer l'oral (sans texte à réciter)**
```
Aide-moi à préparer un oral NATUREL, pas un texte à apprendre par cœur. Donne-moi :
les 4-5 points de passage à ne pas oublier, une accroche, une trame de récit
(problème → tension → ce qu'on a construit → preuve), et 10 questions difficiles que
le jury peut poser avec des pistes de réponse. Je veux maîtriser, pas mémoriser.
```

**Écrire un dossier en LaTeX**
```
Voici tout mon projet : [contexte complet]. Rédige le dossier en LaTeX, registre
professionnel et sobre, compilable directement. Structure : problème, solution,
preuve/mesures, faisabilité, suite. Ne mets aucun fait que je ne t'ai pas donné ;
là où il me manque une info, laisse un [À COMPLÉTER] visible.
```

---

*Fichier transmis avec le Coffre. La méthode complète est dans les modules 01 à 06.*
