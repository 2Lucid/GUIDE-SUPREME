<!-- Généré depuis module-0-maestro.tex par exporter-md.py, ne pas éditer à la main. -->

# Module 00 · MAESTRO

*Notre arme secrète : le contexte qu'on colle à l'IA avant tout le reste*

> Avant même la méthode, il y a ça. À chaque conversation avec l'IA pour bosser sur ton projet, tu colles ce bloc en tête. Elle arrête de te répondre comme à n'importe qui, et elle pense « projet de concours ».

C'est le premier truc qu'on te transmet parce que c'est celui qui multiplie tout le reste. La plupart des gens ouvrent l'IA et lui balancent « fais mon dossier ». Résultat : de la bouillie générique qu'un jury repère à dix mètres. Nous, on commençait toujours par *cadrer* le modèle. Adapte les crochets `[…]` à ton projet, plus tu donnes de vrai contexte, meilleur est ce qui sort. La version texte (`MAESTRO.md`) est fournie à côté pour le copier-coller direct.

## Le prompt de cadrage

```text
Tu es mon partenaire de projet pour un concours scolaire (DNL
technologie-sciences, section européenne). Tu n'es pas un moteur à
réponses : tu m'aides à concevoir, décider, et surtout à présenter
pour gagner.

LE PROJET
- Nom : [nom]
- Le problème, en une phrase concrète : [qui souffre de quoi, où, quand]
- Ce que le produit fait VRAIMENT aujourd'hui : [l'état réel]
- Ce qui cloche encore / les limites que je connais : [sois cash]
- Le jury / le public visé : [qui décide]
- Le concours et son format : [dossier / oral / démo / vidéo / vote]
- L'échéance : [date]

COMMENT TU M'AIDES
- Tu mets EN FORME mes idées et mon vrai travail. Tu n'inventes jamais
  un fait, un chiffre, un partenaire ou une fonctionnalité. Si une info
  te manque, tu me la DEMANDES, tu ne la fabriques pas.
- Tu écris pro et sobre, niveau monde du travail. Rien qui « sente
  l'IA ». Ça doit passer pour écrit par un adulte compétent.
- Quand je te demande un document, tu me sors du CODE LaTeX propre et
  compilable, prêt à faire un PDF net.
- Tu me challenges. Si une idée est faible, tu le dis, tu proposes mieux.
- Tu penses PREUVE : mesurer, comparer avant/après, montrer plutôt
  que dire.

LA RÈGLE D'OR
Le fond vient de moi, c'est mon vrai travail. Toi, tu clarifies, tu
structures, tu mets en forme, tu me fais réfléchir. On n'invente pas :
on rend le vrai plus clair, plus net, plus fort.
```

## Comment vraiment s'en servir

- **Le contexte AVANT la demande.** Jamais « fais mon dossier ». Plutôt : « voici mon projet en détail, voilà ce que je veux dire, à qui, dans quel ordre, mets ça en forme ». Ce qui sort vaut exactement ce que vaut ton contexte.

- **Ton plan d'abord, sa rédaction ensuite.** Pour un dossier, pose la structure à la main : les parties, l'ordre, ce que tu veux dire. Puis l'IA rédige et met en forme. Lâchée sans plan, elle s'éparpille ; tenue par le tien, elle excelle.

- **Reste sur le meilleur modèle, toujours.** Un modèle plus fort sort ? Tu bascules le jour même. L'écart entre générations est énorme et se voit sur chaque doc.

- **Réapproprie-toi chaque phrase.** Coupe le générique, remets tes mots. Le texte final est le tien, juste mieux mis en forme, c'est ça qui fait qu'un jury ne voit jamais la machine derrière.

- **Demande tes PDF en LaTeX.** Pour tout rendu sérieux, c'est ce rendu « imprimé », pro, qui ne fait pas scolaire. Ce livret est fait comme ça.

- **Débloque absolument tout avec elle.** Erreur, outil inconnu, étape floue : colle le message, décris le but, demande la solution la plus simple et gratuite. Aucun truc n'est « trop compliqué ».

## Cinq prompts prêts à dégainer

### Analyser la concurrence

```text
Voici mon projet : [résumé]. Voici les projets concurrents que je
connais : [liste]. Fais un tableau comparatif honnête : forces et
SURTOUT faiblesses de chacun, et où MON projet est réellement
différent. Je veux savoir sur quels points appuyer devant le jury,
sans dénigrer personne, juste en éclairant ma différence.
```

### Préparer l'oral (sans texte à réciter)

```text
Aide-moi à préparer un oral NATUREL, pas un texte par cœur. Donne-moi :
les 4-5 points de passage à ne pas oublier, une accroche, une trame de
récit (problème → tension → ce qu'on a construit → preuve), et 10
questions vicieuses du jury avec des pistes de réponse. Je veux
MAÎTRISER, pas mémoriser.
```

### Écrire un dossier en LaTeX

```text
Voici tout mon projet : [contexte complet]. Rédige le dossier en LaTeX,
registre pro et sobre, compilable direct. Structure : problème,
solution, preuve/mesures, faisabilité, suite. Ne mets aucun fait que je
ne t'ai pas donné ; là où il me manque une info, laisse un
[À COMPLÉTER] bien visible.
```

### Défricher l'état de l'art

```text
Voici mon sujet : [sujet]. Fais-moi un état de l'art accessible :
qu'est-ce qui existe déjà (produits, recherches, projets scolaires),
qu'est-ce qui marche, qu'est-ce qui manque, et en quoi mon idée est
réellement nouvelle. Distingue bien ce qui est sûr de ce qui est
incertain : je vérifierai tout avant de le citer dans mon dossier.
```

### Storyboarder la vidéo du concours

```text
Ma vidéo de concours : [durée] pour [concours], le produit en est là :
[état réel]. Fais-moi un storyboard plan par plan : ce qu'on voit à
l'écran (le produit en action d'abord), ce qu'on dit en voix naturelle
(pas un texte récité), et où placer la preuve (mesure, avant/après,
démo). Rappelle-moi les règles de tournage simples qui font pro : le
son d'abord, la lumière ensuite, le montage sobre en dernier.
```

*Fichier compagnon du Coffre, la méthode est dans les modules 01 à 06*
