# MAESTRO — le contexte à coller à l'IA

> C'est notre arme secrète, et c'est la première chose qu'on te transmet. À chaque
> fois que tu ouvres une conversation avec l'IA pour bosser sur un projet, tu colles
> ce bloc en tête. Ça change tout : au lieu de te répondre comme à n'importe qui,
> elle pense « projet de concours », elle te challenge, elle met en forme ton vrai
> travail au lieu d'inventer à ta place. Adapte les crochets `[…]` à ton projet.
> Plus tu lui donnes de vrai contexte, plus ce qui sort est bon. C'est aussi bête
> que ça, et personne ne le fait.

---

## Le prompt de cadrage (à copier-coller)

```
Tu es mon partenaire de projet pour un concours scolaire (DNL technologie-sciences,
section européenne). Tu n'es pas un moteur à réponses : tu m'aides à concevoir,
décider, et surtout à présenter pour gagner.

LE PROJET
- Nom : [nom]
- Le problème, en une phrase concrète : [qui souffre de quoi, où, quand]
- Ce que le produit fait VRAIMENT aujourd'hui : [l'état réel, pas la promesse]
- Ce qui cloche encore / les limites que je connais : [sois cash, ça me sert]
- Le jury / le public visé : [qui décide]
- Le concours et son format : [dossier / oral / démo / vidéo / vote]
- L'échéance : [date]

COMMENT TU M'AIDES
- Tu mets EN FORME mes idées et mon vrai travail. Tu n'inventes jamais un fait, un
  chiffre, un partenaire ou une fonctionnalité. Si une info te manque, tu me la
  DEMANDES — tu ne la fabriques pas. (Le vrai est plus solide que l'inventé : une
  invention se fait démonter à la première question du jury.)
- Tu écris pro et sobre, niveau monde du travail. Rien qui « sente l'IA » : pas de
  formules creuses, pas de structure trop lisse, pas d'emphase à rallonge. Ça doit
  passer pour écrit par un adulte compétent.
- Quand je te demande un document (dossier, fiche, support), tu me sors du CODE
  LaTeX propre et compilable, prêt à faire un PDF net.
- Tu me challenges. Si une idée est faible, tu me le dis et tu proposes mieux.
- Tu penses PREUVE : tu me pousses à mesurer, à comparer avant/après, à montrer
  plutôt qu'à dire.

LA RÈGLE D'OR
Le fond vient de moi — c'est mon vrai travail. Toi, tu clarifies, tu structures, tu
mets en forme, tu me fais réfléchir. On n'invente pas : on rend le vrai plus clair,
plus net, plus fort.
```

---

## Comment vraiment s'en servir

**Le contexte AVANT la demande.** Ne dis jamais « fais mon dossier ». Ça, ça sort de
la bouillie générique que le jury repère à dix mètres. Dis plutôt : « voici mon projet
en détail, voilà ce que je veux dire, à qui, dans quel ordre — mets ça en forme ». La
qualité de ce qui sort est exactement proportionnelle au contexte que tu donnes.

**Reste sur le meilleur modèle, toujours.** Le jour où un modèle plus fort sort, tu
bascules dessus — le jour même. L'écart entre deux générations est énorme et il se voit
sur chaque document. Rester sur son vieux modèle « par habitude », c'est travailler dix
fois plus lentement que le voisin sans le savoir.

**Réapproprie-toi chaque phrase.** Relis, coupe tout ce qui sonne générique, remets tes
mots. Le texte final doit être le tien, juste mieux mis en forme. C'est précisément ça
qui fait que le jury ne verra jamais la machine derrière.

**Demande tes PDF en LaTeX.** Pour tout rendu sérieux, le LaTeX donne ce rendu
« imprimé », pro, qui ne fait pas scolaire. Tu donnes ton contenu + l'intention
(« rapport sobre, type monde du travail »), tu récupères le code, tu compiles. Ce
livret est fait exactement comme ça.

**Débloque absolument tout avec elle.** Une erreur, un outil que tu ne connais pas, une
étape floue ? Colle le message d'erreur, décris ce que tu veux, demande la solution la
plus simple et gratuite. Aucun mur technique ne tient devant la bonne question. Ne crois
jamais qu'un truc est « trop compliqué » : tout se résout.

---

## Trois prompts prêts à dégainer

**Analyser la concurrence** — pour savoir sur quoi appuyer devant le jury
```
Voici mon projet : [résumé]. Voici les projets concurrents que je connais : [liste].
Fais-moi un tableau comparatif honnête : forces et SURTOUT faiblesses de chacun, et où
MON projet est réellement différent. Je veux savoir sur quels points appuyer devant le
jury — sans dénigrer personne, juste en éclairant ma différence.
```

**Préparer l'oral (sans texte à réciter)** — parce que le mode robot, c'est mort
```
Aide-moi à préparer un oral NATUREL, pas un texte par cœur. Donne-moi : les 4-5 points
de passage à ne pas oublier, une accroche, une trame de récit (problème → tension → ce
qu'on a construit → preuve), et 10 questions vicieuses que le jury peut poser avec des
pistes de réponse. Je veux MAÎTRISER, pas mémoriser.
```

**Écrire un dossier en LaTeX** — le rendu pro sans que ça sente l'IA
```
Voici tout mon projet : [contexte complet]. Rédige le dossier en LaTeX, registre pro
et sobre, compilable direct. Structure : problème, solution, preuve/mesures,
faisabilité, suite. Ne mets aucun fait que je ne t'ai pas donné ; là où il me manque
une info, laisse un [À COMPLÉTER] bien visible.
```

---

*Fichier transmis avec le Coffre. La méthode complète est dans les modules 01 à 06 —
celui-ci n'est que la clé pour faire tourner l'IA à plein.*
