# LE COFFRE · Le guide complet, édition Markdown

> Toute la formation (le départ + les modules 00 à 06) et les chroniques de
> concours, dans le format que les IA lisent le mieux. Colle ce fichier en début de
> conversation (Claude, ChatGPT, Gemini…) ou pose-le à la racine de ton projet
> pour un agent (Claude Code, Codex, Antigravity), puis demande :
> « aide-moi à appliquer cette méthode à mon projet : [décris-le] ».
>
> Généré depuis les sources LaTeX (guide/). Version PDF : guide/build/.


---

# Départ · Par où commencer

*La méthode en dix lignes, les vrais gestes à faire, et où creuser ensuite*

> Personne ne vous demande de tout lire. Lisez ces quelques pages, lancez la liste des gestes, et ouvrez un module quand le besoin arrive. C'est fait pour être pioché, pas avalé.

## Le coffre en trente secondes

Ce coffre contient ce qu'on a appris en un an de concours : quatre concours, des prix, une deuxième place qui pique encore, et pas mal d'erreurs, toutes racontées. Il y a sept modules (la méthode) et des chroniques (un récit vécu par concours, étape par étape). Tout s'applique à **tous les projets** : appli, montage électronique, manip de physique, expérience de chimie. Votre « produit », c'est ce que vous construisez ; votre « démo », c'est le faire tourner devant le jury.

## La méthode en dix lignes

1. Cadrez l'IA avant tout : collez **MAESTRO** en tête de chaque conversation (module 00).

2. Partez d'un **problème** concret branché sur un enjeu qui compte, jamais d'une solution (module 01).

3. Prototype moche et vite ; **mesurez** tout : avant/après, protocole, répétitions (module 01).

4. **Journal de bord** dès le premier jour : décisions, ratés, photos. C'est votre futur dossier et le meilleur contexte pour l'IA (modules 01 et 03).

5. Le dossier est une **étude** : état de l'art, problématique, hypothèses, chronologie honnête. Votre plan à la main, la rédaction avec l'IA, le rendu en LaTeX (modules 01, 03, 04).

6. **Arrondissez sans mentir** : le vrai sous son meilleur jour, rien d'inventé, jamais (module 02).

7. **Montrez**, ne racontez pas : le produit ou la manip qui tourne devant le jury, démo répétée, plan B (module 02).

8. Oral **naturel**, jamais récité ; répétition générale une semaine avant, pas la veille (modules 01 et 02).

9. **Un seul projet, tous les concours** ; inscrivez-vous tôt, les dates ne vous attendront pas (module 05).

10. Le prix n'est que le début : **réseau**, presse locale, opportunités à aller chercher (module 05).

## Les vrais gestes, à faire pour de bon

La méthode ne vit que si ces comptes, ces objets et ces réflexes existent vraiment. Cochez au fur et à mesure.

- **Dès la première semaine** : un dépôt GitHub (le projet + le journal de bord + les photos), et MAESTRO collé dans votre IA (modules 00 et 04).

- **Un mail projet propre**, du genre prénom.nom ou nom du projet, pas le pseudo de jeu : c'est lui qui apparaîtra sur les dossiers et les inscriptions.

- **Un compte LinkedIn chacun**, vrai et soigné : photo nette, titre clair, le projet en description. À chaque événement, vous ajoutez les rencontres le soir même (module 05).

- **Le calendrier des concours** rempli tôt : inscriptions, dossiers, votes, finales (module 05 ; les dates vécues sont dans les chroniques).

- **La subvention demandée**, puis vraiment dépensée pour le projet, CGénial monte à 300 euros et l'argent dort si vous ne forcez pas (module 05).

- **Un nom de domaine** à une dizaine d'euros et une page en ligne, si votre projet s'y prête (module 04).

- **Pour les finales** : des polos ou t-shirts au nom du projet avec un QR code, de quoi laisser une trace, et le kit de survie du jour J, multiprise, rallonge, posters, démo hors ligne (modules 02 et 05).

- **Après chaque prix** : un message à la presse locale, les invitations LinkedIn, un merci aux soutiens (module 05).

## Où aller, selon où vous en êtes

- **Vous démarrez tout juste** : module 01, puis module 05 pour choisir vos concours.

- **Le dossier est à rendre bientôt** : module 01 (le dossier-étude), puis modules 03 et 04 (l'IA et le LaTeX).

- **L'oral ou la finale approche** : module 02, en entier, deux fois.

- **Vous visez un concours précis** : sa chronique, c'est le mode d'emploi vécu, du dossier à la remise des prix.

- **Vous n'êtes pas en info** : tout marche pareil, la manip est votre produit, la mesure est votre preuve ; les modules le rappellent au passage.

- **Vous voulez l'IA en copilote sur tout ça** : le dossier `guide/md/` contient tout le guide en Markdown, dont `GUIDE-COMPLET.md`, un seul fichier à coller en contexte (avec MAESTRO en tête, toujours).

> **À retenir.** Ces pages lues et la liste lancée, vous avez déjà l'essentiel : un vrai problème, un produit qu'on montre, des preuves qu'on mesure, et le réflexe d'aller chercher ce qui ne tombe pas tout seul. Le reste du coffre est là pour creuser, module par module, jamais d'un bloc. À vous de jouer.

*Ensuite : MAESTRO (module 00), puis la méthode (module 01)*

---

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

---

# Module 01 · La méthode de projet

*Comment on est passés d'une idée floue à un truc qui gagne*

> Un projet de concours ne se juge pas sur l'idée. Il se juge sur ce que vous en avez fait, ce que vous avez mesuré, et ce que vous êtes capables d'en dire. Le reste, c'est du vent, et le jury sent le vent.

Soyons directs : personne n'a jamais gagné parce qu'il avait « une bonne idée ». Les bonnes idées, tout le monde en a, la classe entière en a. Ce qui départage, c'est la capacité à passer d'une intuition à un objet réel, testé, qu'on peut poser sur la table. Nous, notre projet, c'était une IA dans le téléphone des élèves, branchée sur Pronote. Mais une idée, même bonne, ne vaut que par le problème qu'elle règle et par ce qu'on en fait. Ce module, c'est la chaîne complète, dans l'ordre exact où on l'a vécue.

## Partir d'un problème, jamais d'une solution

L'erreur numéro un, celle qu'on voit à *tous* les concours : arriver avec une solution (*a gadget* (un gadget)) et lui chercher un problème après coup. Le jury le sent tout de suite, le projet flotte, il ne répond à rien de concret.

Renversez l'ordre. Écrivez d'abord une phrase de problème, la plus concrète possible :

> *« Dans notre lycée, les couloirs sont saturés entre deux cours parce que personne ne sait où sont les salles libres. »*

Un bon problème est **observable** (vous pouvez le montrer), **délimité** (un lieu, un moment, des gens précis) et **ressenti par quelqu'un**. Si vous n'arrivez pas à nommer la personne qui souffre du problème, ce n'est pas encore un projet, c'est une envie.

> **Le conseil.** Le test de la phrase unique : si vous ne savez pas dire en une phrase *à qui* sert votre projet et *quel* problème il résout, vous n'êtes pas prêts à construire. Écrivez-la, collez-la au mur, et revenez-y à chaque décision. Le jour où vous n'êtes plus d'accord sur cette phrase, arrêtez tout et remettez-la au clair.

## Un problème qui compte : utile, et plus grand que vous

Ne nous faites pas dire ce qu'on n'a pas dit. « L'idée ne suffit pas » ne veut pas dire « l'idée n'a aucune importance ». Elle en a une, et elle est décisive : **votre projet doit servir à quelque chose de vraiment utile.** Un truc techniquement propre mais qui ne résout rien d'important n'émeut aucun jury, il impressionne trois minutes, et on passe au suivant.

Alors visez un vrai problème, et si possible un **grand** : un enjeu de société, d'écologie, d'éthique, de santé, d'éducation, d'inclusion. Les jurys, surtout les jurys institutionnels, récompensent les projets qui parlent à quelque chose de plus grand qu'eux-mêmes. Ils ne cherchent pas un gadget malin ; ils cherchent un projet qui *compte*, qui a du sens pour la société.

Le vrai savoir-faire, c'est de **brancher votre problème concret sur cet enjeu-là**. « Les salles libres dans les couloirs » n'émeut personne tout seul ; reliez-le au temps scolaire gâché, au stress des élèves, à une meilleure organisation du lycée, et d'un coup il pèse. Petit problème observable, grand enjeu derrière : c'est cette combinaison-là qui gagne.

> **À retenir.** Deux niveaux, toujours. Un problème **concret** (que vous pouvez montrer et mesurer), posé sur un enjeu **qui dépasse le lycée** (société, écologie, éthique). Le concret prouve que vous êtes sérieux ; l'enjeu prouve que ça vaut la peine. Le module Stratégie vous dira quels enjeux font mouche en ce moment.

## Cadrer avant de foncer

Le cadrage (*scoping* (cadrage)), c'est l'étape que tout le monde saute et que les équipes qui gagnent ne sautent jamais. Ça tient sur une page et ça répond à quatre questions.

1. **L'objectif.** Une phrase mesurable. Pas « améliorer la circulation » mais « réduire de moitié le temps passé à chercher une salle libre ».

2. **Le périmètre.** Ce que vous faites *et surtout* ce que vous ne faites pas. Le hors-périmètre (*out of scope* (hors périmètre)), c'est votre meilleur bouclier contre l'éparpillement.

3. **Les contraintes.** Temps, budget, matériel, vraies compétences de l'équipe. Une contrainte assumée vaut mieux qu'une ambition qui ne tiendra pas.

4. **Le critère de succès.** À quoi vous saurez que ça marche ? Décidez-le *avant*, sinon vous ajusterez la cible sur le résultat pour vous rassurer.

> **Piège classique.** « On verra en avançant. » Non. Ce qui n'est pas cadré au départ se paie triple à la fin, quand il ne reste plus une heure. Le cadrage, ce n'est pas de la paperasse : c'est la décision d'où vous allez, et d'où vous n'allez surtout pas.

## Répartir les rôles, pas juste les tâches

Une équipe qui « fait tout ensemble » ne fait rien à fond. Distribuez des **responsabilités**, chacune avec un nom en face.

- **Le pilote**, garde le cap, tranche, tient le planning. Pas le chef : celui qui empêche le projet de partir dans tous les sens.

- **Le bâtisseur**, le cœur technique, celui qui fait exister l'objet.

- **Le testeur**, celui dont le boulot est de casser le projet *avant* le jury. Rôle ingrat, rôle décisif.

- **Le narrateur**, celui qui documente, prépare le dossier et l'oral. Il commence *au jour un*, pas la veille au soir.

Un même élève peut porter deux casquettes, nous, on était deux à tout faire. Ce qui compte, c'est que chaque responsabilité ait un propriétaire clair. Quand tout le monde est responsable de tout, personne ne l'est de rien.

## Prototyper vite, et le plus moche possible

Votre premier prototype (*a rough prototype* (une maquette grossière)) doit être honteux. S'il est beau, c'est que vous avez perdu du temps sur la forme avant de savoir si le fond tenait debout.

Le but d'un prototype, ce n'est pas d'impressionner : c'est de **tuer les doutes** le plus tôt possible. Listez vos hypothèses les plus risquées, « les capteurs sont assez précis », « les élèves accepteront de scanner un badge », et attaquez la plus dangereuse en premier. Un projet meurt toujours de ses hypothèses non testées, jamais de sa finition.

> **À retenir.** Le *Minimum Viable Product* (*MVP* (produit minimum viable)), ce n'est pas une version au rabais : c'est la plus petite chose qui prouve que l'idée marche. On construit d'abord la preuve, on polit après.

## Mesurer, c'est littéralement ce qui vous fait gagner

Voici le vrai secret, celui qui a fait la différence pour nous à chaque fois : **les jurys récompensent la preuve, pas la promesse.**

« Notre système est rapide » ne vaut rien. « Notre système répond en 0,8 seconde contre 3,2 pour la méthode actuelle, mesuré sur 40 essais » gagne un concours. Chaque phrase forte de votre dossier doit pouvoir se retourner en chiffre ou en observation.

- Décidez *ce que* vous mesurez dès le cadrage (c'est votre critère de succès).

- Mesurez **avant / après** : sans point de comparaison, un chiffre ne dit rien.

- Projet expérimental ? La preuve a ses codes : un **protocole** écrit que quelqu'un d'autre peut refaire, des **répétitions** (une mesure unique ne prouve rien), des **incertitudes** assumées (« à ±2 % près sur 30 essais » gagne, « c'est précis » meurt), et un **témoin** : le avant/après devient avec/sans.

- Gardez vos données brutes. Un jury qui doute vous demandera le protocole.

- Un résultat moyen, expliqué honnêtement, impressionne plus qu'un résultat parfait invérifiable. Le jury n'est pas dupe, il fait ça depuis des années.

## Documenter au fil de l'eau

Le dossier ne s'écrit pas à la fin. Il se *récolte* tout du long. Tenez un journal de bord : dates, décisions, essais ratés, mesures. Prenez une photo à chaque étape du prototype. (Version paillasse : le cahier de manip, avec dates, conditions et données brutes. Même objet, même valeur.) Le jour où le narrateur s'assoit pour rédiger, tout est déjà là, il n'a plus qu'à mettre en forme (et à demander à l'IA de le faire proprement). Ce dossier a une seconde vie : c'est le **meilleur contexte à donner à l'IA**, plus il est riche et vrai, plus ce qu'elle vous rend est juste et personnel (module 03).

Un projet mal documenté, c'est un projet qu'on croit à moitié. Vos galères traversées et surmontées sont votre meilleur matériau : ce sont elles qui prouvent que le résultat n'est pas un coup de chance.

## Le dossier : une vraie étude, pas un exposé

Quand un concours demande un dossier écrit, c'est souvent lui qui pèse le plus lourd, à CGénial, c'est carrément lui qui décide (la chronique le raconte en détail). Structurez-le comme une vraie étude scientifique, pas comme un exposé :

1. **Un état de l'art.** Qu'est-ce qui existe déjà ? Qu'est-ce qui manque ? En quoi votre idée est-elle neuve ? Faites défricher par l'IA, puis vérifiez. C'est ce qui vous situe et prouve votre originalité.

2. **Une problématique claire**, une seule phrase, qui *est* votre projet.

3. **Des hypothèses de recherche**, trois ou quatre, que le dossier va tester une à une. Ce sont elles qui donnent la colonne vertébrale.

4. **Un plan chronologique** qui montre le vrai cheminement, ratés compris : « cette solution n'a pas marché, on a changé de méthode, et là ça a tenu ». C'est exactement ce que votre journal de bord contient déjà.

Et pour la rédaction, l'ordre qui change tout : **une première version à la main**, le plan, la structure, l'enchaînement des parties. *Ensuite* seulement, l'IA rédige proprement et met en forme en LaTeX (modules 03 et 04). Lâchée sans cadre, elle s'éparpille ; tenue par votre plan, elle excelle.

## Le rétroplanning : partir de la fin

Ne planifiez pas du départ vers la fin. Partez de la date du concours, et remontez.

1. Fixez la date de rendu, puis reculez d'une semaine : ça, c'est votre vraie *deadline* (échéance). La dernière semaine est *toujours* mangée par l'imprévu.

2. Placez quatre jalons (*milestones* (jalons)) : *le prototype marche*, *les mesures sont faites*, *le dossier est rendu*, *la répétition générale est faite*. Cette dernière se place une semaine avant le jour J, pas la veille au soir : la chronique CGénial raconte ce que coûte une première répétition à 21h pour un passage le lendemain, une nuit à quatre heures de sommeil.

3. À chaque jalon manqué, coupez dans le périmètre, jamais dans les tests ni dans la prépa de l'oral. Ce sont eux qui font gagner.

> **Le conseil.** Réservez le dernier tiers du temps à la **présentation**, pas à la construction. Plein d'équipes techniquement brillantes perdent parce qu'elles ont fini l'objet la veille et bâclé l'histoire qu'elles en racontent. Le module suivant est entièrement là-dessus, et honnêtement, c'est le plus important de tous.

*Module suivant : L'art de convaincre*

---

# Module 02 · L'art de convaincre

*Arrondir sans jamais mentir, pourquoi le produit gagne toujours contre l'idée*

> Voilà le module le plus important du livret. On ne gagne pas en récitant. On gagne parce qu'on connaît son sujet tellement bien qu'on peut en parler comme à un ami, avec un vrai produit dans les mains, et parce qu'on sait présenter le vrai sous son meilleur jour.

Autant être honnêtes avec vous, puisque c'est tout l'esprit de ce coffre : dans ces concours, la manière de présenter pèse au moins autant que le fond. Beaucoup appellent ça « du bullshit ». Nous, on refuse le mot, parce que ce n'est pas ce qu'on faisait. **On n'inventait pas, on arrondissait.** Nuance capitale, et c'est tout ce module.

## Arrondir, pas mentir

Arrondir, c'est prendre quelque chose de *vrai* et le présenter sous son meilleur angle. Le produit tourne mais il a des bugs ? On montre ce qui marche, on assume ce qui ne marche pas « encore », on projette là où ça va. C'est le métier, et il faut le faire à fond, sans complexe.

Mentir, c'est fabriquer. Une fausse donnée, un partenaire qui n'existe pas, une fonctionnalité qu'on n'a jamais codée. Et là, on ne franchit *jamais* la ligne, pas seulement pour la morale, mais parce que c'est **fragile**. Une invention tient jusqu'à la première question pointue du jury, et après tout s'écroule d'un coup, devant tout le monde. Une crédibilité fissurée ne revient pas.

> **À retenir.** La règle qui nous a fait gagner : **on arrondit les angles du réel, on n'invente jamais le réel.** Tout ce que vous dites doit pouvoir résister à « montrez-moi ». Si ça ne résiste pas, ce n'est pas de l'arrondi, c'est un mensonge, et ça vous coûtera la place.

## L'expertise vous donne le droit d'être confiant

La confiance ne se joue pas, elle se *mérite* par le travail. Si on a pu répondre aux questions des jurys sans paniquer, ce n'est pas qu'on était plus malins que les autres : c'est qu'on avait passé presque un an sur le projet, et qu'on connaissait toutes ses limites, tout ce qui marchait, tout ce qui ne marchait pas.

C'est ça le vrai secret, celui que personne ne dit : **pour improviser une réponse plausible et juste, il faut connaître son domaine à la perfection.** Nous, on était dans la sphère du développement d'IA en local, on *savait* ce qui était réaliste ou pas. Alors quand une question tombait qu'on n'avait pas anticipée, on répondait sur le moment, et la plupart du temps ça tenait la route. Ça ressemble à de l'aisance ou à du culot ; en vrai, c'est du travail accumulé qui se déploie en direct. Il n'y a pas de raccourci : bossez votre sujet jusqu'à le connaître mieux que le jury.

> **Piège classique.** La confiance sans l'expertise, c'est du vent, et un jury le crève en une question. Ne confondez jamais « avoir de l'assurance » et « connaître son sujet ». L'assurance sans le fond, ça s'appelle se faire démonter en public.

## Répondre à ce qu'on ne maîtrise pas

Il y aura toujours une question qui dépasse ce que vous avez creusé. C'est même bon signe : un jury qui pousse est un jury qui s'intéresse. Ce moment-là ne se bluffe pas, il se **pilote**.

- Une formule, une notion que vous utilisez sans la maîtriser à fond ? Dites-le tel quel : « on n'a pas fait de maths de niveau supérieur, on comprend le principe, il faudrait pousser les études pour aller plus loin ». Personne ne reproche à des lycéens d'être lycéens ; on leur reprocherait de faire semblant.

- Une question dont vous n'avez pas la réponse ? Pas de panique, pas de brouillard : « ça, on ne l'a pas creusé, on a préféré se concentrer sur… », et vous rebondissez sur un terrain que vous maîtrisez vraiment.

- Ne laissez jamais une colle vous sortir du match. Une réponse honnête, courte, et on repart de l'avant. L'honnêteté maîtrisée impressionne plus que le bluff qui s'effondre.

## Valorisez chaque vrai appui, à fond

Un soutien réel, même petit, vaut de l'or si vous le présentez bien. Prenons un exemple qu'on a vécu : un professeur d'une école d'ingénieurs suivait notre projet. Un seul prof, quelques heures. La bonne façon de le dire : « Un professeur de l'école d'ingénieurs X accompagne notre projet, très sérieusement. » C'est vrai, c'est vérifiable, c'est fort, et vous pouvez afficher le logo puisque le lien est réel.

La mauvaise façon : « Toute l'école d'ingénieurs nous soutient. » C'est faux, et ça se retourne contre vous à la première vérification. Vous voyez la nuance ? Même appui, deux présentations : l'une vous grandit, l'autre vous détruit.

> **Le conseil.** Allez décrocher de *vrais* appuis, même modestes : un commerçant, l'entreprise d'un proche qui accepte vraiment de vous soutenir, un enseignant, une asso. Puis présentez-les au millimètre, sous leur meilleur jour, logos réels à l'appui. Un appui réel bien présenté vaut mille partenariats gonflés qui s'effondrent à la première question.

## Montrer, ne pas dire

Ce qui a le plus joué pour nous, à chaque passage, tient en un mot : **la démonstration**. Une phrase en l'air, « notre appli est rapide et intelligente », ne convainc personne. Ouvrez l'appli. Lancez la fonctionnalité. Laissez le jury voir le truc marcher sous ses yeux.

- Votre « produit », c'est ce que vous avez construit, quoi que ce soit : une appli, un montage, une manip de physique ou de chimie. Une manip qui tourne devant le jury, c'est un produit posé sur la table, exactement au même titre qu'une appli.

- Préparez une démo courte, répétée, qui marche à coup sûr, et un plan B si le wifi lâche : une vidéo de secours, des captures d'écran.

- Une fonctionnalité montrée vaut dix fonctionnalités décrites.

- Chaque affirmation forte doit pouvoir se prouver sur place : un chiffre, un écran, un test en direct.

- Rendez la démo **interactive** : faites toucher, faites manipuler, faites tourner le produit sous leurs yeux. Ce qu'un juré a manipulé lui-même, il ne l'oublie plus.

- Le réel n'est pas transportable ? Montrez une **simulation**, l'IA vous en code une en quelques échanges, même en 3D. On l'a fait à CGénial, les jurys ont adoré.

- Pendant que ça tourne, **lisez la salle** : si ça décroche, vulgarisez ; si ce sont des pros, montez en technique.

À Science Factor, notre année, la plupart des projets en étaient encore au stade de l'idée, rien de construit à montrer, et les jurys étaient convaincus quand même : les idées étaient belles, et c'est déjà beaucoup. On ne raconte pas ça pour se moquer, on raconte ça parce que la marche est accessible : posez en plus un produit réel sur la table, faites-le tourner, et vous changez de catégorie. Pour nous, c'est ce qui a pesé le plus lourd dans le résultat, et c'est à la portée de toute équipe qui s'y prend tôt.

## Parler comme à des amis, jamais en robot

La pire erreur d'oral, celle qui tue même un bon projet : réciter un texte appris. Le « mode robot », c'est mort, point. À l'inverse, si vous bafouillez un peu mais que ça sonne **naturel**, comme une vraie conversation, c'est déjà gagné.

- Ne mémorisez pas un texte. Sachez de quoi vous parlez, connaissez vos points de passage, et laissez les mots venir. Si vous connaissez votre sujet, un trou de mémoire n'existe pas : vous enchaînez sur autre chose de vrai.

- Cherchez la **fusion avec votre binôme** : rebondir l'un sur l'autre, se compléter, se relancer. Un duo qui respire ensemble captive dix fois plus qu'un monologue.

- Posez l'ambiance dès la première phrase : « On va vous montrer ce qu'on a construit. » Une discussion chill, pas une récitation. Le jury respire avec vous.

> **Le conseil.** Ce que notre prof, M. Aboussouan, nous a martelé : **ne sortez jamais un script écrit par l'IA le jour du jury.** Ça se sent immédiatement, ce n'est pas vous, et le jury le punit par des questions pièges, agacé. Un script, c'est bon comme *échafaudage* au début, pour gagner en confiance. Mais on le lâche : à un moment, vous connaissez votre projet, vous gardez juste quelques **mots-clés** (sur la slide ou en note), et vous déballez ce que vous savez, parce que vous l'avez vraiment fait. C'est *ça* qu'un jury récompense.

## Le récit : suspense, tension, émotion

Un bon projet mal raconté perd contre un bon projet bien raconté. Le *storytelling* (récit) n'est pas de la déco : c'est ce qui fait qu'un jury *retient* et *ressent* votre projet parmi vingt autres qui défilent.

Et la bonne nouvelle, c'est que vous n'avez rien à inventer : votre parcours réel est *déjà* un scénario. Le problème qui vous a agacés, la nuit où le prototype a enfin marché, l'idée qu'on a refusée pendant des mois avant qu'elle sauve le projet. Il y a de la tension là-dedans (« ça ne marchait pas, et là… »), du suspense, une montée. Votre job, c'est de le **monter comme un film** : rythme, pauses, chute. Pas de fabriquer une histoire, de raconter la vôtre au bon tempo.

## Minimalisme : capter, pas noyer

On croyait au début qu'il fallait des diapos ultra-travaillées, blindées d'infos. Faux, et même contre-productif : trop d'informations, et le jury décroche, perdu.

- Support minimal : peu de slides, peu de texte, de grandes idées. Le support n'est pas le message, *vous* êtes le message.

- Une seule idée forte par écran. Le reste, vous le dites.

- Le produit et la démo au centre, les slides autour. Elles accompagnent, elles ne portent pas.

Attention, « minimal » ne veut pas dire « bâclé ». La **qualité** des slides compte énormément : un support net, soigné, cohérent, ça envoie le signal d'un travail sérieux avant même que vous ayez ouvert la bouche. Peu de slides, mais irréprochables.

> **Piège classique.** Un piège concret, découvert en audition : souvent, **c'est le jury qui a votre PDF et qui fait défiler les slides**, pas vous. Vous devez annoncer les transitions à voix haute (« slide suivante »), et avec seize slides pour dix minutes, notre erreur, ça vire vite au running gag. Faites-en deux fois moins, et répétez avec quelqu'un qui clique à votre place.

## Connaître ses concurrents mieux qu'eux-mêmes

Une arme qu'on sortait à chaque concours : avant de présenter, on **analysait chaque concurrent**, forces et surtout faiblesses. (Un tableau comparatif se prépare en cinq minutes avec l'IA, voir le module suivant.) Puis, dans notre présentation, on appuyait pile là où *eux* étaient faibles et *nous* forts.

Dans la tête du jury, ça déclenche le déclic : « eux, ils ont quelque chose que les autres n'ont pas. » Vous ne dénigrez personne, vous éclairez votre différence. C'est souvent là que se joue l'écart entre la première et la deuxième place.

> **À retenir.** Le jury ne compare pas des projets dans l'absolu : il compare *ce qu'il a vu défiler*. Faites en sorte que ce qu'il retienne de vous, ce soit exactement ce que les autres n'avaient pas. La différence, montrée et prouvée, gagne.

## L'équipement : un bon son avant un beau montage

Pour les vidéos de présentation, retenez ça, on l'a vérifié : **la qualité de captation prime sur le montage.** Un montage spectaculaire sur une image pourrie et un son sale, ça fait amateur direct. Une vidéo au montage tout simple mais avec une belle image et surtout un **bon micro**, ça fait pro.

- Le **son** d'abord : un bon micro change tout. Un son sale décrédibilise le meilleur des contenus.

- Une bonne caméra ensuite, une lumière correcte.

- Le montage en dernier. Sobre et net bat clinquant et brouillon, à tous les coups.

> **À retenir.** Et ne sous-estimez jamais la vidéo. Certains concours, Science Factor en tête, la **pondèrent énormément** : c'est parfois elle qui décide si vous passez le premier filtre. Une vidéo soignée, claire, qui montre le produit en action, peut valoir autant que tout le reste du dossier. Mettez-y le paquet.

## Le jour J : le kit de survie

Leçon payée deux fois, à Toulon puis à Paris : **ne comptez sur rien de fourni.** Une multiprise « évidente » qui n'existe pas, une salle trop éclairée pour le vidéoprojecteur, un stand nu à côté de stands couverts de posters : chaque détail logistique raté se paie en crédibilité, avant même d'avoir ouvert la bouche.

- **L'électricité et l'affichage** : multiprise, rallonge, et de quoi montrer vos slides même en pleine lumière, un écran vaut mieux qu'un projecteur qu'on ne voit pas.

- **De quoi habiller l'espace** : des posters, des photos du prototype, tout ce qui montre le travail accumulé. Un stand riche impose le respect ; un stand vide vous plombe avant le premier mot.

- **La démo autonome** : le produit chargé, un plan B hors ligne, la vidéo de secours déjà sur la machine.

- **Et l'endurance** : entre les passages officiels, des gens défilent. Certains pèseront à la délibération sans que vous le sachiez. Chaque personne qui s'arrête a droit au même effort, du premier au dernier.

> **À retenir.** La veille du départ, faites le sac avec une liste écrite, comme pour un tournage : matériel, câbles, adaptateurs, affichage, secours. Et répétez la démo, ou la manip, dans les conditions du concours : salle très éclairée, table étroite, pas de point d'eau, prises lointaines. Une manip qui rate en direct fait plus de dégâts qu'une manip absente. Les chroniques regorgent de ce que coûte un oubli ; aucune de ces galères n'était une fatalité.

*Module suivant : L'IA comme moteur*

---

# Module 03 · L'IA comme moteur

*Un accélérateur pour tous les projets, quel que soit votre domaine*

> On a vu les modèles passer de « quelques jours de travail » à « une phrase et trente minutes ». Info, physique, chimie, quel que soit votre projet, l'IA peut le propulser. À une seule condition : s'en servir avec tête, pas tout lui déléguer.

Notre projet à nous était 100% basé sur le code, alors forcément on a fait tourner l'IA à plein. Mais mettons une chose au clair tout de suite : **tout le monde ne fait pas un projet d'IA, ni même d'informatique, et c'est très bien.** Vous pouvez faire de la physique, de la chimie, un dispositif matériel, une expérience de terrain. Dans ce cas, l'IA n'est pas votre *sujet* : c'est votre **outil**, un accélérateur transversal. Ce module explique comment en faire un moteur, quel que soit votre domaine, sans tomber dans le piège du copier-coller.

## Un moteur pour tous, pas que pour les codeurs

Vous n'êtes pas en NSI ? Aucune importance. L'IA aide à structurer un protocole expérimental, à dépouiller des mesures, à rédiger un dossier, à préparer un oral, à faire un schéma ou une simulation.

> **Le conseil.** Physiciens, chimistes : **n'ayez pas peur de toucher à la programmation.** Une simulation, un dépouillement de mesures (moyennes, écarts, courbes propres), un petit calcul automatisé, avec l'IA, vous pouvez le faire *même sans être développeur*. Elle vous guide pas à pas, ligne par ligne, et elle sait aussi critiquer votre protocole : ce qui manque, quel témoin ajouter, où sont les biais. C'est souvent le petit truc en plus qui fait décoller un projet expérimental : la manip d'un côté, une simulation ou une analyse propre de l'autre. Et le jour J, cette même simulation anime votre stand et votre démo (module 02).

> **Piège classique.** Un protocole sorti d'une IA ne se suit jamais sans validation par votre encadrant, surtout en chimie. L'IA se trompe, invente parfois, et ne connaît ni votre labo ni vos produits. Le référent sécurité, c'est le prof, point final.

Et ne l'oubliez jamais : l'IA ne remplace pas votre travail de terrain, la manip, la mesure réelle, l'expérience. Elle l'**amplifie**. Le fond vient de vous ; elle accélère.

## Rester sur un bon modèle, sans se ruiner

Utilisez un modèle récent et performant : l'écart entre générations est réel et se voit sur chaque rendu. Mais, et on rectifie ici ce qu'on a pu dire trop vite, **pas besoin de l'abonnement le plus cher.**

- L'entrée de gamme (autour de **20 euros** par mois) suffit pour l'immense majorité des projets de concours.

- Le palier au-dessus (autour de **100 euros**) si vous poussez vraiment fort et très souvent.

- Le plus cher (environ **200 euros**) ne se justifie que si vous développez une application ultra-détaillée. Sinon, c'est de l'argent perdu.

> **Piège classique.** Ne vous endettez jamais pour un abonnement. L'outil doit servir le projet, pas l'inverse. Un abonnement à 20 euros bien exploité bat un abonnement à 200 euros dont on utilise 5%.

## Les outils qu'on recommande, concrètement

Voilà notre setup, réduit à l'essentiel :

- Un *IDE* (environnement de développement) avec IA intégrée, par exemple **Antigravity** : l'IA est directement là où vous travaillez, c'est pratique et ça suffit pour démarrer.

- Un abonnement **Claude** (20 ou 100 euros selon votre intensité), qui comprend **Claude Code**, l'agent qui travaille directement dans vos fichiers.

- Si vous êtes plutôt sur ChatGPT, regardez les outils **agentiques** comme **Codex** : ils ne se contentent pas de répondre, ils agissent sur votre projet. Ça peut vraiment accélérer.

Le mode d'emploi de ces agents, pas à pas, est dans le module 04. Et quel que soit l'outil, le vrai carburant, c'est le **contexte** que vous lui donnez, et ça, ça se prépare (section suivante).

## Le dossier de contexte : votre journal de bord

Tenez, tout au long du projet, un **dossier unique** : vos avancées, vos résultats, vos mesures, vos décisions, vos essais ratés, une photo à chaque étape (c'est le journal de bord du module 01). Ce dossier n'est pas que pour vous.

> **À retenir.** Ce dossier, c'est le **meilleur contexte à donner à l'IA**. Au lieu de « fais mon dossier », vous dites « voici tout mon projet, en détail, mets ça en forme ». Plus le contexte est riche et vrai, meilleure, et plus personnelle, est la sortie. Un projet bien documenté au fil de l'eau, c'est une IA dix fois plus utile le jour venu.

## D'abord votre plan, ensuite sa rédaction

La méthode qui a fait la différence sur nos dossiers, et qu'on vous transmet telle quelle : **faites d'abord une première version à la main.** Vos idées, la structure, le format, l'enchaînement des parties. *Ensuite* seulement, l'IA rédige proprement, met en forme, place les schémas et les photos.

Pourquoi cet ordre ? Parce que lâchée sans cadre, l'IA **s'éparpille** très vite : ça part dans tous les sens, ça brode, et vous passez plus de temps à recadrer qu'à avancer. C'est vous qui tenez le plan ; elle, elle exécute. Dans ce sens-là, elle est imbattable.

## L'utiliser avec tête, pas à tout va

L'IA est une boutique magnifique, mais elle se retourne contre vous si vous l'utilisez mal.

- **Jamais de copier-coller aveugle.** L'IA *invente* parfois, des faits, des chiffres, des sources. Relisez tout, vérifiez tout.

- **Votre but, c'est de comprendre et de vulgariser.** Si vous ne comprenez pas ce qu'elle a produit, ça ne sert à rien : le jury posera la question qui fait tomber le masque, et vous n'aurez pas la réponse.

- **Cadrez-la.** Contexte au maximum, intention claire, le détail de ce que vous voulez. Une IA mal briefée sort du générique ; une IA bien briefée sort du sur-mesure.

- **Réappropriez-vous chaque phrase.** Le rendu final doit être le vôtre.

## Faire des rapports propres, sans que ça sente l'IA

Faire de beaux dossiers, nets et soignés, c'est ultra important, et oui, ça se fait avec l'IA. Le piège, c'est le rendu qui *sent* l'IA : formules creuses, structure trop lisse, tournures reconnaissables. Le jury le repère, et la crédibilité tombe.

La parade : un registre pro et sobre (niveau monde du travail), et surtout des **PDF générés en LaTeX**, ce rendu « imprimé » qui ne fait jamais scolaire. Vous donnez votre contenu et l'intention, l'IA écrit le code, vous compilez, la marche à suivre, Overleaf ou tectonic, est dans le module 04. *Ce livret est fait exactement comme ça.*

> **Le conseil.** Pour cadrer l'IA à chaque échange sans y repenser, servez-vous du fichier compagnon `MAESTRO.md` (module 00). Vous le collez en tête de vos conversations : c'est notre méthode de prompting condensée, et c'est elle qui multiplie tout le reste.

## Comprendre l'outil, ou décrocher

Un mot pour finir, le plus important. Ces modèles font des choses qu'on ne pourrait jamais faire aussi vite ni aussi bien ; on est nous-mêmes régulièrement dépassés par ce qu'ils sortent. Le vrai danger n'est pas de trop s'en servir : c'est de **ne pas comprendre l'outil du tout**, et de se laisser distancer sans même s'en rendre compte.

Savoir dialoguer avec une IA, lui donner le bon contexte, juger et corriger sa sortie, ça devient aussi fondamental que savoir chercher sur internet l'était hier. Développez ça tôt. Et gardez la tête froide : derrière un projet qui impressionne, il y a toujours un travail énorme. Nous, c'était 3 à 4 heures par jour, presque un an, par passion. **L'IA multiplie l'effort, elle ne le remplace pas.**

*Module suivant : La boîte à outils*

---

# Module 04 · La boîte à outils

*Le strict minimum pour coder à deux, publier en ligne et rendre des dossiers pro*

> Ne croyez jamais qu'un truc est compliqué. Publier un site, coder à deux, compiler un dossier, tout se résout, toujours. Voici les seuls outils qu'on utilisait vraiment, réduits à l'os.

Pas besoin de connaître mille outils. Trois briques suffisent pour bosser sérieusement à plusieurs et livrer vite : **Git / GitHub** pour travailler ensemble sur le même projet, **Vercel** pour mettre en ligne, et **LaTeX** pour rendre des dossiers qui ne font pas scolaires. Et si personne ne code dans l'équipe, tout tient quand même : GitHub range aussi bien un dossier, des données et des photos de manip que du code, et les agents (plus bas) écrivent le code qui vous manque. Tout le reste, vous le demanderez à l'IA au fil de l'eau, quand vous en aurez besoin.

## Git & GitHub, coder à deux sans se marcher dessus

GitHub, c'est ce qui nous permettait, mon cofondateur et moi, de bosser sur le même projet en même temps, chacun de son côté, sans jamais écraser le travail de l'autre. C'est *l'*outil collaboratif central. Voici les seules commandes dont vous avez besoin au début, le reste viendra tout seul.

**Le cycle de tous les jours**

- `git clone <url>` : Récupérer le projet sur sa machine, la première fois.
- `git status` : Voir ce qu'on a modifié.
- `git add .` : Préparer tous ses changements à être enregistrés.
- `git commit -m "ce que j'ai fait"` : Enregistrer un point de sauvegarde, avec un message clair.
- `git push` : Envoyer son travail sur GitHub pour que le binôme l'ait.

**Quand on veut travailler en parallèle**

- `git checkout -b ma-branche` : Créer une branche pour bosser sans gêner l'autre.
- `git checkout main` : Revenir sur la branche principale.
- `git merge ma-branche` : Fusionner son travail dans la branche principale.
- `git log --oneline` : Voir l'historique des sauvegardes, en résumé.

> **Le conseil.** Le réflexe qui vous évite 90% des galères : `git pull` *avant* de commencer, `git push` *après* avoir fini. Et un message de commit qui dit vraiment ce que vous avez fait, votre binôme (et vous, dans deux semaines) vous remercieront.

> **Piège classique.** Le conflit de fusion (*merge conflict* (conflit de fusion)) fait flipper la première fois : deux personnes ont modifié la même ligne. Ce n'est rien. Git vous montre les deux versions, vous choisissez la bonne, vous enregistrez. En cas de doute : collez le message d'erreur dans l'IA, elle vous guide pas à pas. (Souvenez-vous : rien n'est un mur.)

## Vercel, en ligne en quelques minutes

Au début, on utilisait Vercel pour mettre des sites en ligne directement depuis GitHub, très vite. C'est bluffant de simplicité, et c'est gratuit pour ce qu'on en fait.

**Déployer**

- `npm i -g vercel` : Installer l'outil Vercel, une fois.
- `vercel` : Mettre en ligne une version de test (lien de prévisualisation).
- `vercel --prod` : Publier la version définitive.

Mais le vrai confort, c'est l'automatique : sur le site de Vercel, vous **connectez votre dépôt GitHub une seule fois**. Ensuite, chaque `git push` met le site à jour en ligne tout seul, en quelques secondes. Vous codez, vous poussez, c'est en ligne. Rien de plus à faire.

### Un nom de domaine, pour faire sérieux

Un projet présenté sur `mon-projet.fr` inspire beaucoup plus confiance qu'un lien technique à rallonge. Un domaine coûte une dizaine d'euros à l'année, prenez-le. Depuis les réglages Vercel, vous le branchez sur votre site en deux clics. Petit coût, gros effet sur la crédibilité devant un jury.

## LaTeX, l'arme des dossiers propres

Tout le coffre vous pousse à rendre vos dossiers en LaTeX (modules 02 et 03, chronique CGénial : c'est ce rendu qui a aidé notre dossier à sortir du lot). Reste la question pratique : comment on transforme ce code en PDF ? Deux routes, les deux gratuites.

### Overleaf, zéro installation

**Overleaf** (`overleaf.com`), c'est LaTeX dans le navigateur : vous collez le code que l'IA vous a donné, ça compile tout seul, vous téléchargez le PDF. Parfait pour commencer aujourd'hui même, et pour écrire à deux sur le même dossier, ça marche comme un document partagé.

### tectonic, en local

**Compiler sur sa machine**

- `brew install tectonic` : Installer le compilateur, une fois (sur Mac).
- `tectonic mon-dossier.tex` : Compiler : le PDF sort à côté du fichier.

L'avantage du local : pas de connexion, pas de compte, et le dossier vit dans votre dépôt GitHub comme n'importe quel code, chacun peut le compiler. Ce livret entier est fabriqué exactement comme ça, à la commande près. Une erreur de compilation ? Le réflexe habituel : collez le message dans l'IA.

## Les agents : Claude Code, Codex, Antigravity

Le chat classique, c'est bien pour réfléchir, décider, rédiger. Mais pour construire, il y a un cran au-dessus : les **agents**, des IA qui travaillent directement *dans* votre projet. Ils lisent vos fichiers, écrivent le code, lancent les commandes, compilent, corrigent, recommencent. Vous décrivez le résultat voulu ; vous relisez ce qui a été fait.

- **Claude Code** (Anthropic) : l'agent dans le terminal ou l'éditeur. On lui parle en français, il code, compile le LaTeX, débogue, gère Git. C'est avec lui que ce coffre a été construit, et il est compris dans l'abonnement Claude.

- **Codex** (OpenAI) : l'équivalent côté ChatGPT. Fort pour déléguer des tâches entières et proposer des modifications propres sur votre dépôt GitHub.

- **Antigravity** (Google) : un éditeur complet avec l'agent intégré, très accessible pour débuter (c'est celui qu'on citait au module 03).

Le mode d'emploi qui marche, quel que soit l'agent :

1. Le projet vit dans un **dépôt GitHub** propre : les agents y travaillent beaucoup mieux, et chaque changement reste annulable.

2. Le **contexte d'abord** : collez MAESTRO (module 00) et l'état réel du projet avant la première demande.

3. **Une demande précise à la fois**, avec le résultat attendu : « ajoute l'export CSV et montre-moi un exemple de sortie », pas « améliore l'appli ».

4. **Relisez chaque changement** avant de l'accepter. Vous restez le pilote, l'agent exécute, et vous devez pouvoir expliquer chaque ligne au jury.

Et si vous ne codez pas du tout : décrivez à l'agent le script de dépouillement ou la simulation qu'il vous faut, il l'écrit, et vous vérifiez son résultat sur un cas que vous connaissez déjà. C'est exactement le « petit truc en plus » des projets expérimentaux du module 03.

> **Piège classique.** Les noms, les offres et les prix bougent tous les trimestres. Ne retenez pas un catalogue, retenez le principe : un bon modèle, un agent qui agit sur vos fichiers, votre contexte. Prenez l'outil accessible aujourd'hui, cherchez les offres gratuites ou étudiantes du moment, et ne vous endettez jamais pour un abonnement (module 03).

## La règle d'or de la boîte à outils

Vous ne connaissez pas un outil ? Une erreur vous bloque ? Vous voulez faire un truc et vous ne savez pas par où commencer ? **Demandez à l'IA.** Elle trouvera toujours une solution, et presque toujours une solution gratuite. Aucun obstacle technique n'est un mur ; c'est juste une question que vous n'avez pas encore posée.

> **À retenir.** Trois outils, un réflexe. Git / GitHub pour coder ensemble, Vercel pour publier, LaTeX pour les dossiers, et l'IA pour débloquer absolument tout le reste. Ça suffit pour porter un projet du prototype jusqu'au concours.

*Module suivant : Stratégie & opportunités*

---

# Module 05 · Stratégie & opportunités

*Choisir les bons combats, forcer les portes, et devenir quelqu'un à qui on parle*

> Gagner un concours ne change pas votre vie. Ce que vous en faites après, si. Les opportunités ne tombent pas du ciel : on va les chercher, on les force.

C'est la partie la moins technique du livret, et peut-être la plus importante. On y met tout ce qu'on aurait aimé savoir plus tôt : quel projet choisir, quand le lâcher, sur quoi miser, comment gérer une équipe et un prof, et surtout comment transformer une victoire en tremplin au lieu d'un diplôme qui prend la poussière.

## Choisir un projet, et savoir l'abandonner vite

Tous les projets ne se valent pas, et s'acharner sur un projet mort, c'est cramer le temps qu'on aurait mis sur le bon. Apprenez à lire les signaux tôt.

- Vous passez un concours peu prestigieux, genre « Faites de la science », et le jury n'a pas l'air emballé ? Deux lectures. Si vous, vous savez que le projet est bon et abouti, c'est probablement gagné quand même : présentation ratée, pas projet raté. Mais si le désintérêt se *répète* de concours en concours, le projet n'est pas viable : **coupez, et trouvez mieux.**

- Testez sur les petits concours avant de miser gros. Ce sont vos capteurs : ils vous disent si le truc prend, sans vous coûter cher.

- Abandonner vite, ce n'est pas un échec, c'est de la lucidité. Le temps récupéré part sur un projet qui, lui, peut gagner.

> **Piège classique.** S'accrocher par orgueil. Un projet dans lequel on a mis des mois devient très dur à lâcher, même mort. Mais le temps déjà dépensé ne se récupère pas ; seul compte ce que vous pouvez gagner *ensuite*. Décidez froidement, pas avec l'ego.

## Les sujets qui font mouche

Un secteur porte particulièrement en ce moment : **l'intelligence artificielle**, et le mélange IA + enjeu de société est redoutable. Mais attention à ne pas mal nous lire : **votre projet n'a pas à parler d'IA pour gagner.** Un projet de physique, de chimie, un dispositif matériel, une expérience, tout ça gagne aussi, à la même condition que toujours : être branché sur un enjeu qui compte. L'IA, elle, reste un *outil* qui peut servir n'importe lequel de ces projets (voir module 03), pas un passage obligé.

Pour les projets expérimentaux, les enjeux naturels ne manquent pas : l'eau, l'énergie, les matériaux, la chimie verte, la santé, l'alimentation. La recette qui marche, quel que soit votre domaine, c'est de mêler votre sujet avec :

- **l'écologie**, l'impact, l'utilité concrète pour la planète ;

- **l'éthique**, un usage responsable, réfléchi, assumé ;

- **le RGPD et la vie privée**, les données protégées, respectées ;

- **la souveraineté française**, une solution locale, indépendante, qui ne dépend pas de l'étranger.

Un projet qui coche ces cases parle à tous les jurys institutionnels d'un coup. Notre appli, par exemple, tournait *en local*, sans serveur, sans donnée stockée : elle cochait le RGPD, la souveraineté et l'éthique par construction. Ce n'était pas un hasard, c'était un angle stratégique, et il se transpose à n'importe quel domaine.

## Un seul projet, tous les concours

Notre année tient dans ce chiffre : quatre concours, un seul projet. Ce n'était pas un exploit, c'était une stratégie, et c'est probablement le meilleur rendement possible pour la vôtre.

- **Le travail se recycle.** Le dossier s'adapte d'un concours à l'autre, la vidéo se décline, les slides se raffinent. Le gros du travail se paie une fois, et rapporte à chaque inscription.

- **Chaque passage améliore le suivant.** Les questions d'un jury deviennent vos réponses préparées du prochain ; un compte-rendu de jury vous dit précisément quoi renforcer. Votre présentation de juin n'a plus rien à voir avec celle de janvier.

- **Les concours ne se cannibalisent pas.** Un prix quelque part n'interdit rien ailleurs ; au contraire, un palmarès qui grossit crédibilise chaque dossier suivant.

> **Le conseil.** En début d'année, listez tous les concours accessibles (Science Factor, CGénial, Faites de la science, les concours académiques…), notez les échéances dans un seul calendrier, et inscrivez le même projet partout où il a sa place. La section suivante vous donne la forme de l'année.

## L'année type, vue de notre vécu

Les dates exactes bougent d'une édition à l'autre, vérifiez-les. Mais la forme de l'année, elle, ne bouge pas beaucoup. Voilà à quoi elle a ressemblé pour nous :

- **Septembre, octobre.** Le projet se cadre, les premières inscriptions s'ouvrent. C'est là que se joue la subvention CGénial (un dossier simple, jusqu'à 300 euros versés vers octobre).

- **Décembre, janvier.** L'entonnoir. Clôture des dossiers Science Factor fin décembre, votes du public dans la foulée. S'inscrire tôt, c'est des jours de votes en plus ; nous, on a couru derrière un retard qu'on s'était infligé tout seuls.

- **L'hiver.** Les dossiers de fond (CGénial en tête) se rendent. La période la plus chargée de l'année : le rétroplanning du module 01 sert exactement à ça.

- **Le printemps.** Les résultats tombent (pour nous, vers avril), puis les finales s'enchaînent, régionales puis nationales, jusqu'à fin mai, début juin.

Traduction stratégique : un projet qui démarre en septembre a le temps de tout faire ; un projet qui démarre en janvier court après chaque échéance. Commencez tôt, et gardez le printemps pour les oraux, pas pour finir le produit.

## Écouter l'extérieur, pour de vrai

La meilleure décision technique de tout le projet, on a commencé par la refuser pendant des mois. Écoutez les avis extérieurs, et surtout ceux de votre binôme, même, *surtout*, quand ils vous dérangent. (L'anecdote complète est dans le module suivant. Elle fait mal, mais elle vaut le détour.)

- Faites du **gros brainstorming** régulièrement, sans ego, tout sur la table.

- Une idée qui a l'air « trop compliquée » au premier regard mérite un deuxième regard avant d'être jetée.

- Le bon interlocuteur extérieur voit vos angles morts. Allez le chercher.

## L'équipe : mettre les choses au clair tôt

Un projet d'étude qui se met à gagner devient autre chose : des récompenses, des titres, de la reconnaissance. Et là, les tensions sortent, parce que l'engagement n'est presque jamais égal.

Chez nous, on était deux à fond, mon binôme et moi ; deux autres ne travaillaient pas. C'est la réalité de plein d'équipes, autant vous le dire cash. Le mieux : en parler *tôt*, clairement, avant que les enjeux montent.

Et en amont, il y a une décision qui pèse plus que tout : **bien choisir ses camarades.** Pas des clones de vous, des visions différentes, c'est une force. Mais des gens qui mettent le *même* niveau d'investissement. Un coéquipier qui s'en fiche et fait ça « pour la note » ne fait pas qu'alourdir le travail : il vous démotive, et sur un an, ça se paie cher.

> **Le conseil.** Détail que personne ne dit : **certains concours imposent une fille cheffe de projet**, Science Factor, par exemple, exige la parité, avec une fille à la tête de l'équipe. Ce n'est pas une formalité administrative : c'est souvent elle qui sera mise en avant devant le jury et la presse. Anticipez-le dès la constitution de l'équipe, et confiez ce rôle à quelqu'un de vraiment motivé.

> **Le conseil.** Dès que vous sentez que le projet va loin, posez les choses avec l'équipe : qui fait quoi, qui porte quoi, et comment on partage ce qui vient. Une conversation franche au début évite une rupture au pire moment, celui où il y a enfin quelque chose à gagner. Ce n'est pas agréable à faire, mais c'est nécessaire.

## L'encadrant : la qualité d'abord, la complicité ensuite

Avec votre prof encadrant, une seule chose marche vraiment sur la durée : un **travail réellement qualitatif**. Envoyez-lui du lourd, de l'abouti, du au-dessus du lot, un prof reconnaît ça immédiatement, et il le récompense. Le raccourci n'existe pas : c'est le travail qui ouvre la porte.

La relation, elle, se construit dans le temps. Au début, restez sérieux et carrés : si vous jouez la carte de la familiarité trop tôt, ça ne prend pas, ça grille même. Nous, c'est au bout de six-sept mois, une fois le sérieux du travail installé dans la durée, qu'une vraie complicité s'est installée, un peu d'humour, quelques vannes, de la légèreté. Mais jamais trop loin, et seulement une fois qu'on connaissait vraiment la personne.

> **À retenir.** D'abord vous prouvez, ensuite vous vous permettez. La complicité avec un encadrant, ça se gagne comme le reste : par le travail, pas par le culot.

## L'argent des concours

Il y a de l'argent dans ces concours, et personne ne vous apprend à aller le chercher. Trois choses à savoir, toutes vécues :

- **Les subventions se dépensent.** CGénial verse jusqu'à 300 euros au lycée pour développer le projet. Le piège : l'argent dort, parce que le faire sortir (bons de commande, gestion) est toujours pénible. Forcez, avec votre encadrant, avec la gestion : un achat de 50 euros qui aide le projet doit passer sur ce budget, pas sur votre argent de poche.

- **Les prix se réclament sur place.** Un chèque promis « par la poste » peut ne jamais arriver ; nos 400 euros de Toulon, on les attend encore. Le jour de la remise, demandez comment et quand l'argent arrive, et repartez avec un nom et un contact.

- **Les frais se font prendre en charge.** Train, avion, hôtel : les grands concours paient le déplacement en finale. Vérifiez ce qui est couvert avant de réserver, et vérifiez la cohérence aéroport / hôtel, on a traversé Paris entier pour avoir raté ce détail.

## Forcer les opportunités

Voici la leçon dure. On a gagné de gros concours : un diplôme, un titre de lauréat… et puis ? La vie ne change pas toute seule. Personne ne vous connaît le lendemain. **Les opportunités, il faut aller les prendre, les forcer.**

- Écrivez à la presse. Locale d'abord : elle adore les histoires de jeunes qui réussissent. Un article, et vous existez.

- Provoquez les rencontres : mairies, assos, entreprises, écoles. Vous vous présentez, vous présentez le projet, vous demandez.

- Créez-vous un **nom**. Les gens que vous rencontrez seront intéressés, mais seulement si vous allez vers eux. Personne ne viendra vous chercher, jamais.

Et il y a un endroit où ces opportunités sont *servies sur un plateau* : les cérémonies de remise des prix. Aux finales, il y a du beau monde, dirigeants, anciens ministres, partenaires. La plupart des équipes repartent avec leur diplôme sans avoir parlé à personne. Erreur énorme.

> **Le conseil.** Trois réflexes qui rapportent gros. **Un** : forcez-vous à aller vers les gens et récupérez des contacts, créez-vous un vrai *LinkedIn* (réseau professionnel) chacun, soigné (photo nette, titre clair, le projet en description), et ajoutez tout le monde le soir même, tant qu'on se souvient de vous. **Deux** : soignez votre image pour la presse, des *goodies* (objets floqués) à votre marque (nous, des polos avec QR code) et vous passez de « candidats » à « projet sérieux » sous les caméras. **Trois** : allez à la cérémonie *coûte que coûte*, le classement se décide souvent sur place, et une équipe absente ne reçoit jamais le premier prix.

## Les *social skills* : le vrai investissement

C'est ce qu'on travaille nous-mêmes en ce moment, et qu'on vous transmet comme le plus important de tout : **savoir parler aux gens.** Arriver sans stress, parler naturellement, clairement, sans se répéter, capter l'attention, avoir du charisme. Ça sert aux concours, mais surtout à toute votre vie d'après, vos amis, vos rencontres, vos futurs entretiens, tout.

Comment on s'entraîne ? En s'exposant, encore et encore, quitte à se prendre des murs :

- On va voir des commerçants, on leur propose de leur faire un site. On se prend des « non ». Chaque « non » nous forme un peu plus.

- On présente devant des jurys, on va en rendez-vous à la mairie, on parle à des inconnus.

- À chaque fois on progresse : moins de stress, plus de clarté, plus de présence.

> **Le conseil.** Exposez-vous au maximum. Le charisme et l'aisance, ça ne se lit pas dans un bouquin : ça se construit en situation réelle, en accumulant les conversations, les refus, les petites victoires. C'est l'entraînement le plus rentable de votre vie, et il est gratuit.

*Module suivant : Retours d'expérience*

---

# Module 06 · Retours d'expérience

*Notre parcours, sans filtre, ce qui a marché, ce qu'on aurait aimé savoir*

> On vous laisse notre histoire réelle. Pas pour se vanter, pour que vous voyiez, concrètement, à quoi ressemble le chemin, avec ses vraies erreurs.

## Le projet

Tout est parti d'une envie simple, presque naïve : mettre une intelligence artificielle directement dans le téléphone des élèves. On a fini par la connecter à Pronote, et on a empilé les fonctionnalités, une par une. Au début, chacune nous prenait des jours entiers. À la fin, avec les nouveaux modèles, une phrase et trente minutes suffisaient. On a vécu cette bascule *en direct*, et ça a tout changé dans notre façon de bosser.

Derrière, il y avait une vraie passion : 3 à 4 heures par jour, presque un an. On assume totalement d'avoir énormément utilisé l'IA, mais il y a un travail énorme derrière, et c'est justement cette obsession qui nous a permis de connaître le projet assez bien pour le défendre sereinement, question après question, devant les jurys.

## L'anecdote qui vaut un module entier

Au début, notre appli reposait sur un petit serveur Python, chez moi : chaque requête de chaque utilisateur passait par ma machine. Mon cofondateur me disait : « Regarde, il existe une appli qui fait pareil, on devrait s'inspirer de leur architecture. » J'avais regardé vite fait, vu que ce n'était pas la même *stack* (pile technique), jugé ça trop compliqué, et répondu non. Pendant *des mois*, on est restés sur le serveur Python, à cause de mon « non ».

Et un jour, on s'est lancés. Révélation totale : l'appli marchait **vingt mille fois mieux**. Plus de serveur, zéro donnée stockée, exactement la solution qu'il nous fallait, et qui en prime cochait le RGPD et la souveraineté.

> **À retenir.** La leçon : **écoutez les avis extérieurs, surtout ceux de votre binôme, même quand vous les avez balayés une première fois.** Ce « non » que j'ai tenu des mois nous a coûté un temps fou. La meilleure décision du projet, c'est précisément celle que j'avais refusée.

## Science Factor, notre tout premier concours

Notre tout premier concours, c'était Science Factor. Le format : on présente le projet en ligne, il passe d'abord par un **vote du public** qui sert de premier filtre, puis les meilleurs passent à l'**oral devant un jury** qui désigne les lauréats. On s'est inscrits littéralement la veille de la clôture, et on est repartis avec **deux prix** : le **Prix Lycée** et le **Prix Orange Numérique**.

La leçon qu'on en tire : le vote fait du bruit, mais c'est l'*oral devant le jury* qui tranche. Ce qui nous a fait gagner là-bas, c'est exactement ce que raconte le module 02, un vrai produit posé sur la table et une présentation naturelle. Le premier concours donne le ton : montrez, ne racontez pas.

## La suite du parcours

Après Science Factor, on a enchaîné. À **Faites de la science**, la sélection régionale se joue tous les ans à Toulon, à l'université, on a fini **deuxièmes**, avec le sentiment d'être passés tout près et une pointe de frustration… Ça fait partie du jeu, on l'assume, et la chronique raconte ce qu'on en a appris.

Le plus grand, c'est le **Concours CGénial**. On y a décroché le **Prix Génialissime**, celui qui qualifie directement pour le concours européen, l'*EUCYS* (concours européen des jeunes scientifiques). C'est, de loin, notre plus belle marche : représenter la France en Europe, on ne l'avait même pas imaginé au départ.

On a aussi été **lauréats d'un concours de l'Académie des sciences**, une reconnaissance de plus, et pas des moindres, pour un projet né dans une salle de classe.

Et surtout : chaque concours a désormais sa **chronique** dans le coffre, le récit complet, étape par étape, du dossier à la remise des prix, avec les conseils au moment exact où ils servent. Ce module-ci est la vue d'ensemble ; les chroniques, c'est le terrain. Lisez celle du concours que vous visez avant de vous lancer.

## L'équipe, honnêtement

On était quatre sur le papier. Deux à fond, mon binôme et moi. Les deux autres n'ont pas vraiment travaillé. C'est une réalité qu'on ne dit pas assez : dans beaucoup d'équipes, l'engagement est inégal, et ça devient un sujet brûlant dès qu'il y a quelque chose à gagner. Si c'était à refaire, on mettrait les choses au clair bien plus tôt (voir le module Stratégie). Ce n'est pas de la rancune, juste le conseil qu'on aurait aimé recevoir.

## Ce qu'on retient, en trois lignes

- Le produit réel bat l'idée, à tous les coups.

- L'IA multiplie l'effort, elle ne remplace ni la passion, ni la connaissance du terrain.

- Gagner n'est qu'un début. Ce qui compte, c'est ce qu'on va chercher après.

## Le palmarès

*Tous nos concours, format et résultat*

| Concours | Format | Résultat |
|---|---|---|
| Science Factor | Vote + oral | Prix Lycée + Orange |
| Faites de la science | Oral régional | 2ᵉ (Toulon) |
| Concours CGénial | Finale nationale | Prix Génialissime |
| Académie des sciences | Oral | Lauréat |

*Fin du livret, à vous de jouer*

---

# Chronique 01 · Science Factor

*Notre tout premier concours, et deux prix ramenés de Paris*

> On commence par celui-là parce que c'est là que tout a démarré. Notre premier concours, notre première finale, notre première montée à Paris. On vous raconte tout, du dossier à la cérémonie, avec ce qu'on aurait aimé savoir avant de se lancer.

Le projet qu'on présentait, c'était **Lucid** : notre application qui met une IA dans le téléphone des élèves. On était sur l'édition **2025-2026**. Ce récit-là, c'est le mode d'emploi complet de Science Factor, vu de l'intérieur, servez-vous-en comme d'une carte.

## L'équipe, pour de vrai

On était quatre sur le papier. Dans les faits, deux à porter le projet : **Clément Bellet-Odent et moi, Lucas Gerhardt**. Les deux autres étaient là surtout pour la DNL, ils apprenaient leur texte, sans vraie envie derrière. À savoir aussi : Science Factor met la parité au cœur du concours et **impose une fille cheffe de projet**. C'est une règle à connaître dès la constitution de l'équipe.

> **Le conseil.** Le premier conseil, et pas le moindre : **choisissez vos camarades avec soin.** Pas forcément des gens qui pensent comme vous, des visions différentes, c'est une force. Mais des gens qui mettent le *même* niveau d'investissement. Un coéquipier qui s'en fiche ne fait pas qu'alourdir le travail : il vous démotive, et sur presque un an, ça coûte cher. Et si le concours impose une fille cheffe de projet, confiez ce rôle à quelqu'un de vraiment motivé, c'est souvent elle qui sera mise en avant devant le jury et la presse.

Monsieur Aboussouan, notre encadrant, nous a donné un coup de main sur la fin : il relisait, il orientait. Utile, mais soyons francs, il ne faut pas trop lui en demander. Retenez l'ordre des choses : **le moteur, c'est vous.** L'encadrant relit et cadre à la marge, il ne construit pas le projet à votre place.

## Étape 1, les préliminaires : une vidéo et un questionnaire

La première phase se joue entièrement en ligne. Il faut rendre deux choses : une **vidéo** de présentation du projet, et un **questionnaire** où vous développez à quoi il sert, son impact sur la société, qui compose l'équipe, etc. Sur le papier, ce n'est pas très complexe.

> **À retenir.** Mais soignez la vidéo comme si votre place en dépendait, parce qu'un peu, c'est le cas. Science Factor **pondère énormément la vidéo**. Une vidéo claire, propre, qui montre le produit en action, vaut autant que le reste du dossier. Mettez-y le paquet : c'est votre première impression, et souvent la seule que le public verra avant de voter.

Vous avez jusqu'au **31 décembre** pour vous inscrire et monter le dossier. Mais rien ne vous oblige à attendre : vous pouvez le faire, et le publier, bien avant. Retenez cette phrase, la suite explique pourquoi elle est capitale.

## Étape 2, les votes du public, et notre grosse erreur

Une fois le dossier rendu, il est publié sur le site du concours, et là commence une **présélection par les votes du public**. Pas un jury : le public. Les projets qui récoltent le plus de votes passent au tour suivant, devant le jury.

Notre erreur : on s'y est pris à la dernière minute. Dossier rendu le **31 décembre l'après-midi**, alors que les votes fermaient le **5 janvier**. Cinq jours pour rattraper des équipes inscrites deux ou trois semaines plus tôt, qui accumulaient déjà des votes. On a mobilisé tout ce qu'on pouvait, familles, proches, tous ceux qui voulaient bien nous soutenir, et on a réussi à remonter. Mais quel stress inutile.

> **Piège classique.** Ne vous y prenez pas à la dernière minute. **Inscrivez-vous et publiez tôt** : chaque jour d'avance, c'est des jours de votes que les autres ont et pas vous. On a fini dans le haut du classement, mais on a couru derrière un retard qu'on s'était infligé tout seuls.

## Étape 3, le passage devant le jury

Une fois dans le haut des votes, votre dossier, le questionnaire (impact, utilité…) et la vidéo, part devant un **jury**. Il rédige un compte-rendu de votre projet : ce qu'il en comprend, une note (pour nous, 4 sur 5), ce qu'il a aimé, les points à creuser. Ce retour vous revient quelques mois plus tard, et c'est là qu'il décide si vous êtes **finalistes**, et pour quel(s) prix.

## Étape 4 : visez le Prix Lycée, spécialisez-vous en bonus

Science Factor, ce n'est pas un seul prix mais toute une série, portés par des partenaires : **Prix Lycée**, **Prix Orange Numérique**, **Prix ENGIE** (énergie), et d'autres. C'est un levier à jouer.

> **À retenir.** Le **Prix Lycée**, c'est le plus prestigieux, le plus précieux, le meilleur. Visez-le à chaque fois, quoi qu'il arrive : c'est lui, la vraie cible. Tout le reste vient en plus.

> **Le conseil.** Par-dessus, vous pouvez vous spécialiser pour aller chercher un prix partenaire : un projet dans l'énergie ? Cap sur le Prix ENGIE. Un projet numérique ? Cap sur Orange. Regardez la liste des prix au début et alignez votre dossier. Mais aucune panique si vous n'avez pas d'angle de spécialisation : le Prix Lycée reste le plus important, et il se suffit à lui-même. Nous, on a été retenus finalistes pour le **Prix Lycée** et le **Prix Orange Numérique**.

## Étape 5, l'audition en ligne

Quelques semaines plus tard, l'audition. Elle se passe **en ligne** : **10 minutes** de présentation, puis **10 minutes** de questions-réponses avec le jury. Nous, on l'a faite depuis un amphithéâtre du lycée, devant le PC.

Ce qui les a impressionnés d'abord, c'est la **qualité des slides**. Ne la sous-estimez jamais : un support net, approfondi, cohérent, envoie le signal d'un travail sérieux avant même que vous ayez parlé. On avait fait **16 slides pour 10 minutes**, beaucoup trop. Faites-en deux fois moins.

> **Piège classique.** Un truc qu'on découvre sur le moment : **c'est le jury qui a le PDF et qui fait défiler les slides**, pas vous. Vous devez annoncer chaque transition à voix haute (« slide suivante »). Avec seize slides, ça vire au running gag et ça casse le rythme. Peu de slides, et répétez avec quelqu'un qui clique à votre place.

Sur le fond, Science Factor est plus *entrepreneurial* que purement scientifique : le jury regarde l'utilité publique, l'ingéniosité, la clarté, pas la démonstration mathématique. Alors présentez l'impact et la vision, simplement, et pendant les questions-réponses, sachez **rebondir, enrober, donner envie d'aller plus loin**. C'est le module 02 en action : on arrondit, on met en valeur, **sans jamais mentir**.

> **Le conseil.** Servez-vous du compte-rendu du jury (étape 3). Reprenez, dans vos dix minutes, les points qu'ils avaient soulignés comme limites, et montrez comment vous y avez répondu depuis. Ça prouve que vous écoutez et que le projet a avancé. C'est un détail qui marque.

Et un rappel qui vaut de l'or : connaître son texte, c'est bien, mais ce qui compte vraiment, c'est de connaître son **projet** et de le montrer. Le texte, ça s'oublie sous la pression ; la maîtrise réelle du projet, jamais. Tout le module 02 tourne autour de ça.

## Étape 6, la finale, à Paris

Après l'audition, un mail confirme : finalistes. Votre place est déjà décidée, mais vous ne la connaissez pas encore, **le classement se découvre sur place**, à Paris, le jour de la remise des prix.

> **À retenir.** Si vous pensez pouvoir gagner, allez-y **coûte que coûte**. Une équipe absente ne reçoit jamais le premier prix, même avec la meilleure idée du monde. La présence n'est pas une option, c'est une condition.

### La logistique (lisez ça avant de réserver)

Les frais sont normalement pris en charge par Science Factor, pour nous, environ **316 euros** de billets de train. Mais le train peut vite devenir galère : on a préféré trouver des billets d'avion pas chers (Transavia, easyJet), c'est souvent plus pratique. Ils paient aussi l'hôtel.

> **Piège classique.** Vérifiez la cohérence **aéroport / hôtel**. Nous, hôtel réservé côté Orly mais vol atterrissant à Roissy--Charles-de-Gaulle : une belle traversée de Paris en prime. Un détail, mais qui vous pourrit une arrivée déjà stressante.

### Le jour J

La finale se tient dans les **tout nouveaux bureaux d'ENGIE**, près de La Défense, superbes, avec pas mal de **presse et de caméras**. C'est souvent la cheffe de projet qui est mise en avant devant les objectifs, alors préparez-la à ça. On retrouve les autres finalistes, l'ambiance est plutôt *chill* : des boissons, un stand où l'on présente son projet, puis la cérémonie de remise des prix.

### Le vrai trésor : le réseau

Voici ce qu'on aurait aimé qu'on nous martèle. Dans ces finales, il y a du beau monde : dirigeants, anciens ministres, partenaires. La plupart des équipes repartent avec leur diplôme sans avoir parlé à personne. **Erreur énorme.**

> **Le conseil.** Trois réflexes qui rapportent gros. **Un** : forcez-vous à aller vers les gens, récupérez des contacts, créez-vous un *LinkedIn* (réseau professionnel) et ajoutez tout le monde le soir même, tant qu'on se souvient de vous. **Deux** : soignez votre image pour la presse, des *goodies* (objets floqués) à votre marque (nous, des polos Lucid avec QR code) et vous passez de « candidats » à « projet sérieux » sous les caméras. **Trois** : soyez présentables et confiants devant l'objectif. Gagner le premier prix serait bien ; mais y être, faire ces rencontres, se créer un nom, ça, ça vaut plus loin que le classement.

## Et après ? Ça ne s'arrête pas à la remise

Le plus beau, c'est la suite. Ayant gagné le **Prix Orange Numérique**, on a aujourd'hui un **accompagnement avec Orange** : des points presque hebdomadaires qui nous aident à faire avancer le projet. Franchement enrichissant.

Et ça continue : l'année suivante, un **kick-off en octobre** vous fait remonter à Paris, billets payés, pour parler à des professionnels du métier, parfois des investisseurs, et pousser le projet encore plus loin. Un concours qui ouvre des portes bien après la cérémonie, d'où l'importance, encore une fois, d'y aller et de tisser du lien.

## Ce qu'il faut retenir de Science Factor

- Inscrivez-vous **tôt** : les votes du public se gagnent dans la durée.

- Soignez la **vidéo** : elle pèse lourd dans la présélection.

- Peu de slides, mais **impeccables**, et le jury les fait défiler, pas vous.

- Jury *entrepreneurial* : impact, utilité, clarté. On arrondit, on n'invente pas.

- Allez à la finale **coûte que coûte**, et **réseautez** comme si c'était le vrai prix, parce que ça l'est.

*Fin de la chronique, Science Factor · Promo 2026*

---

# Chronique 02 · Faites de la science

*Deuxièmes, en invités : le concours qui nous a appris à encaisser*

> Notre deuxième concours, et notre première vraie frustration. On y est allés en invités, prévenus qu'on ne gagnerait pas ; on a donné une de nos meilleures présentations, et on est repartis deuxièmes. Voici pourquoi, et ce qu'on en retient pour vous.

Encore Lucid, encore nous quatre sur le papier mais deux à porter le projet (Clément et moi ; les deux autres apprenaient juste leur texte). Faites de la science, c'est un concours régional porté par l'université, la sélection se joue à Toulon, et le vainqueur est qualifié pour la finale nationale. Sur le papier, tout pour nous plaire. Dans les faits, on partait plombés d'avance, et je vais vous expliquer pourquoi.

## Le statut d'invités

Premier truc à savoir, et il pèse lourd : le concours se joue du côté de Toulon, à l'université. Nous, on vient de plus loin, et ce concours n'a pas d'équivalent chez nous. Résultat : on y va en **invités**. On n'est pas vraiment censés être là, mais on nous laisse participer parce que c'est sympa. Sauf que quand vous êtes l'invité, vous n'êtes jamais tout à fait chez vous, et ça se sent le jour du verdict.

## Le livrable

Avant le jour J, il fallait monter un petit dossier de présentation du projet. Rien de sorcier, assez simple, juste de quoi poser les bases. Ne vous y trompez pas : ici, tout se joue **sur place, à l'oral**. Le dossier n'est qu'un ticket d'entrée.

## Partants battus : trois titres d'affilée

Voilà le nœud de l'histoire. Ce concours régional qualifie pour le national, et ça faisait déjà **trois années de suite** que c'était notre lycée, Henri Matisse, qui gagnait. Trois fois d'affilée. Autant dire que nous voir rafler une quatrième couronne n'enchantait personne. Quelques mois avant, l'organisateur nous a quasiment prévenus : « cette année, ne vous attendez pas à gagner ». On est donc arrivés en sachant que la première place ne nous serait probablement pas donnée, quoi qu'on fasse.

> **Piège classique.** Quand un jury a une raison extérieure de ne pas vous couronner (lassitude, envie de faire tourner les lauréats, favori local), aucune présentation, même parfaite, ne renversera ça. Ce n'est pas une raison pour se relâcher, au contraire : c'est une raison de soigner une présentation dont on se souviendra, verdict ou pas. Ce que vous montrez ce jour-là vous suit bien après le classement.

## Le jour J, à Toulon

Tout se passe sur une seule journée, l'après-midi, vers 14h. Trois jurys viennent vous voir tour à tour, avec des sensibilités différentes : un plus écolo, un plus chimie, un plus physique, un plus numérique.

> **Le conseil.** Point capital, vérifié sur le terrain : ici, **l'écologie plaît énormément**. Au moins un juré est passionné par le sujet, et dès que vous reliez votre projet à un impact écologique et social concret, vous marquez des points. Préparez cet angle, sincèrement et à fond.

Côté logistique, soyez prévenus, parce que nous on s'est fait avoir. L'organisation peut être chaotique : une année, on est arrivés en avance, rien n'était prêt, on a installé nos salles nous-mêmes. On vous fournit le minimum : des tables, une multiprise si vous avez de la chance, un vidéoprojecteur seulement si les organisateurs se sentent généreux. Et ils ont le chic pour vous coller dans les salles les moins bien : des salles de classe très éclairées, sans volets, où un projecteur ne donne presque rien.

> **À retenir.** Venez avec TOUT votre matériel : de quoi projeter ou afficher vos slides même en pleine lumière, vos rallonges, votre matériel de démo. Ne comptez sur rien de fourni. Une démo qui tombe à plat parce qu'on ne voit rien à l'écran, c'est un gâchis parfaitement évitable.

Bon point quand même : zéro souci de parking, une cafétéria sur place, et vous pouvez venir à plusieurs équipes (pratique pour le trajet, faites-le si vous le pouvez). Il y a aussi des équipes de collège, qui gagnent rarement mais sont là pour jouer. L'ambiance est bon enfant : un peu de compétition, mais tout le monde est sympa.

## Le passage devant les jurys

On passe trois fois, une par jury : environ dix minutes de présentation, puis dix minutes de questions. Le niveau est un cran au-dessus de Science Factor : ces jurys sont un peu plus scientifiques, un peu plus techniques. Attention, dans notre domaine (les sciences informatiques) ce n'étaient pas des experts pointus non plus, mais il faut être plus solide, plus rigoureux scientifiquement que dans un concours d'innovation pure. Connaissez votre projet à fond (module 02) et soyez prêts à défendre le « comment », pas seulement le « pourquoi ».

## Le verdict : deuxièmes, et frustrés

On rassemble tout le monde dans une salle, on annonce le top 3. La première place, c'est le gros lot : **800 euros et la qualification pour la finale nationale**. Les deuxième et troisième repartent avec de l'argent aussi. Nous, deuxièmes : **400 euros**.

> **Piège classique.** Nos 400 euros, on ne les a jamais vus. Le conseil qui va avec, et prenez-le au sérieux : **réclamez votre chèque directement sur place**, le jour même. Ne repartez pas en vous disant que ça arrivera par la poste, parce que ça peut ne jamais arriver.

La qualification nationale, elle, nous est passée sous le nez (M. Aboussouan pourra vous raconter la suite côté national plus en détail). Le plus troublant : à la fin, quelqu'un est venu nous dire qu'il avait adoré notre présentation, sa préférée de la journée. Ça réchauffe et ça pique en même temps. On était déçus, frustrés, mais honnêtement on s'y attendait depuis le début, et cette déception-là aussi, ça s'apprend. Qui a gagné ? Je ne m'en souviens plus ; l'essentiel de ce qu'on a ramené de Toulon est ailleurs.

## Ce qu'on en retient

- Une deuxième place avec un goût d'injustice, ça pique, mais ça ne définit rien. On encaisse, on en tire les leçons, et on revient plus forts.

- Faites des démos **interactives** : ne récitez pas un discours, montrez, faites toucher, faites tourner le produit sous leurs yeux. C'est ça qui reste.

- Branchez tout sur l'**impact social et écologique** : ici, c'est ce qui fait vibrer le jury.

- Venez auto-suffisants en matériel, et réclamez votre argent sur place.

- Et si un jury a décidé d'avance, jouez votre meilleur match quand même : ce que vous montrez ce jour-là reste. La revanche, ce sera l'an prochain.

*Fin de la chronique : Faites de la science · Promo 2026*

---

# Chronique 03 · Concours CGénial

*Le plus gros poisson : de « jamais qualifié » à la première victoire du lycée*

> C'est LE concours, celui dont notre prof parlait comme du sommet. Avant nous, personne dans la classe, aucun projet, n'avait réussi à se qualifier pour la finale nationale à Paris. Cette année-là, ça a fini par passer : finalistes, puis lauréats, au prix de beaucoup de travail et d'une bonne série d'erreurs. Voici tout, dans le détail, pour que vous partiez de plus haut que nous.

Encore Lucid. Ce récit est le plus long du coffre, et c'est normal : CGénial, c'est le concours où tout se joue sur la profondeur du travail. Prenez le temps de le lire, c'est là qu'on a le plus appris, souvent à nos dépens.

## Ce qui se joue vraiment

Mettez-vous bien dans le crâne le poids de ce concours. Avant notre passage, le lycée n'avait **jamais** qualifié un seul projet pour la finale nationale. Jamais. Nous avons été les premiers finalistes de l'histoire de la classe, et on a fini par le gagner. Si on a pu le faire, vous le pouvez : ce module est là pour vous éviter nos erreurs.

## Étape 1 : le dossier d'inscription et les subventions

En début d'année, vous montez un premier dossier, assez simple : un formulaire (quel professeur vous encadre, etc.) où vous expliquez votre projet, sans entrer dans un détail énorme mais suffisamment. Vers octobre, en fonction de la note attribuée à votre projet, vous recevez une **subvention**, jusqu'à 300 euros chez CGénial. Grâce à notre côté innovant, on a décroché les 300 euros. Cet argent va au lycée, et vous devez le dépenser pour développer votre projet jusqu'au rendu du dossier.

> **À retenir.** Le piège qu'on n'avait pas vu : chaque année, on touche au moins 1000 euros de subventions en cumulé, et on n'en dépense même pas 500. Pourquoi ? Parce que l'argent revient au lycée, et l'en faire sortir (bons de commande, gestion) est toujours pénible. **Forcez.** Forcez avec M. Aboussouan, forcez avec la gestion, et dépensez le maximum. Un petit truc à 50 euros qui aide votre projet ? Passez-le sur le budget, sans hésiter. Cet argent est fait pour ça : ne le laissez pas dormir.

## Étape 2 : le dossier, la pièce maîtresse

Écoutez bien, parce que c'est ici que tout se gagne : **c'est le dossier qui compte le plus.** Et c'est là qu'il y a une vraie longueur d'avance à prendre. Nous, sur les conseils d'Aboussouan, on l'a prise en le faisant en **LaTeX** : un rendu propre, imprimé, professionnel, qui saute aux yeux à côté d'un document bureautique classique.

> **Le conseil.** La méthode qui change tout, et gardez-la en tête : **faites d'abord une première version à la main.** Posez vos idées, décidez la structure, le format, l'enchaînement des parties. *Ensuite* seulement, vous appelez l'IA pour rédiger proprement, mettre en forme, ajouter les schémas, placer les photos. Pourquoi cet ordre ? Parce que l'IA, lâchée sans cadre, **s'éparpille très vite**. C'est vous qui tenez le plan ; elle, elle exécute. (Outils : Claude, Gemini, un abonnement même à 20 euros suffit, tentez de le faire payer par le lycée ; en sessions de travail, Claude Code, Codex ou Antigravity.)

Sur le fond, visez quelque chose de vraiment **scientifique**, structuré comme une vraie étude :

1. **Un état de l'art.** Posez les bases en vous appuyant sur des recherches existantes. Demandez à l'IA de défricher : qu'est-ce qui se fait déjà ? est-ce que ça existe ? en quoi notre idée est nouvelle ? C'est ça qui vous situe et prouve votre originalité.

2. **Une problématique claire**, qui *est* votre projet. Exemple tout bête : « Comment limiter la prolifération des algues sur les plages de façon écologique, sans nuire à l'écosystème ? »

3. **Quatre hypothèses de recherche** qui guideront tout le dossier (faites-les poser par l'IA à partir du travail déjà fait). Sur l'exemple des algues :

    - un capteur bon marché détecte la prolifération plus tôt qu'un contrôle visuel ;

    - une collecte mécanique douce retire les algues sans abîmer la faune du sable ;

    - les algues récoltées se valorisent (compost, biogaz) au lieu d'être jetées ;

    - une solution autonome (énergie solaire) tient sur une plage sans infrastructure.

4. **Un plan chronologique** qui montre votre avancée réelle : « au début on avait ce problème, on a changé de méthode, de formule ; cette solution n'a pas marché, on a réessayé, et là ça a marché ». Montrez le cheminement, les ratés inclus. C'est ce qui prouve que vous avez vraiment cherché.

Notre dossier final : une vingtaine de pages en LaTeX, très soigné, avec un glossaire, de belles formulations, une mise en page nette. J'y ai passé des week-ends entiers, parce que ça me tenait à cœur. On a fait beaucoup d'erreurs qui nous ont coûté du temps ; avec la bonne méthode dès le départ, vous irez bien plus vite. Ce dossier, c'est là que vous vous mettez en valeur et que vous montrez que c'est *votre* projet qui doit gagner.

## Les partenariats : ce qu'ils adorent

À CGénial, il y a un truc qu'ils adorent par-dessus tout : les **partenariats**. Ça pèse. Alors allez en chercher de *vrais*, même modestes : l'entreprise d'un proche qui accepte réellement de vous soutenir, un professeur du supérieur que vous connaissez et qui suit le projet, une association. Un partenariat réel, même petit, présenté à fond, vaut de l'or et ne peut pas se retourner contre vous. (Un partenariat inventé, si : c'est le « mentir » du module 02, et ça s'effondre à la première vérification du jury.)

> **Le conseil.** Si vous cherchez un vrai partenaire et n'en avez aucun : moi, Lucas Gerhardt, j'ai monté une association, **Lucarne Pro**, avec laquelle j'aide des commerçants au quotidien. Si un partenariat réel avec elle a du sens pour votre projet, écrivez-moi, on en discute et on le met en place proprement : `contact@lucarnepro.fr`. Un vrai lien, pas un logo posé au hasard.

## La vidéo

Il y a aussi une vidéo à rendre. Soignez-la, mais ne recopiez pas bêtement celle de Science Factor : faites-en une un peu différente. Son rôle : **appuyer le dossier**. Pas besoin de plonger dans la technique lourde ; montrez plutôt votre avancée, vos manips, vos aspects expérimentaux, mettez-les en valeur. Quelque chose qu'on a envie de regarder, mais qui reste scientifique : vous pouvez montrer quelques formules, en surface, sans creuser. Une belle vidéo bien montée fait la différence, mais ce n'est pas le plus important : on a vu des finalistes avec des vidéos vraiment moyennes.

## La sélection des finalistes

Après l'envoi, les jurys analysent votre dossier et votre vidéo. Les résultats tombent pendant des vacances scolaires (chez nous, plutôt celles d'avril). Cette année-là, avec Lucid, on a été **finalistes, une première pour le lycée**. Le sommet était en vue.

## La finale à Paris : notre plus grande leçon

La finale se tient à Paris. Maximum **trois personnes** montent. Nous, c'était le 31 mai, du côté d'Orsay (la faculté des sciences, secteur CentraleSupélec). On est montés en avion, hôtel près de l'événement, la veille. C'est un événement bien plus gros que Science Factor, beaucoup plus d'équipes.

Et là, grosse erreur : **on est arrivés en touristes.** Personne, ni nous ni le prof, n'avait jamais vécu ce concours, alors on a débarqué les mains dans les poches, avec juste quelques PC et téléphones. On n'avait pas assez préparé la présentation ni les slides.

> **Piège classique.** Le soir, on s'est mis à apprendre un script par cœur : très mauvaise idée. À 21h, première répétition devant M. Aboussouan. Il nous coupe : « Ça va pas du tout les gars, c'est horrible, on dirait pas vous, c'est juste un texte fait par Claude. » Le réveil brutal, mais salvateur. Sa technique ultime (déjà vue à Science Factor) : des slides avec quelques mots-clés, une trame, et surtout **comprendre** son projet au point de pouvoir le réexpliquer comme un prof. Pas réciter : maîtriser. On a bossé jusqu'à 3h du matin, dormi moins de quatre heures.

> **À retenir.** La leçon qu'on vous transmet en priorité : **répétez une semaine à l'avance**, pas la veille. Avec M. Aboussouan si possible. N'apprenez pas un texte, mais répétez, répétez, répétez, et le jour J ça viendra tout seul. Ne débarquez jamais à Paris en touristes.

## Le stand : notre erreur la plus visible

Le lendemain, tout le monde se retrouve dans deux grandes salles bondées de stands. Et là, on découvre l'ampleur de la boulette : notre stand était **vide**. Pas de multiprise (on croyait qu'ils en fournissaient : rien), pas d'écran, rien. On a dû emprunter une multiprise à des gens de Toulon. Juste un PC et une tablette. Derrière chaque stand, il y a des grilles : les autres les avaient couvertes de posters, de photos, de belles choses. Nous, le désert. Des gens nous disaient carrément « c'est un peu vide là ». À la limite du foutage de gueule.

> **À retenir.** Énorme conseil : **préparez un maximum de posters**, de beaux posters scientifiques, de quoi habiller votre stand. Ça ne fait pas tout, mais un stand riche impose le respect, un stand vide vous plombe avant même d'avoir parlé.

## Les passages du jury

La journée est rythmée par les passages, à horaires fixes (un ou deux le matin entre 10h et midi, un autre l'après-midi entre 14h et 16h). Les deux premiers : 10 minutes de présentation, 10 minutes de questions. Le troisième est différent : environ 15 minutes, **uniquement des questions**, le jury arrive et vous lance « présentez-nous ça rapidement ». C'est déstabilisant si on n'a rien prévu, donc préparez-vous à mener la danse et à orienter les questions vous-mêmes.

> **Le conseil.** Faites des présentations **interactives** : montrez que ça marche, faites tourner le produit, montrez la manip. Et si le réel n'est pas montrable, montrez des **simulations** faites avec l'IA, même en 3D : nous on l'a fait, les jurys ont adoré. Mettez-leur plein la vue, mais lisez leurs réactions : vulgarisez si ça décroche, allez plus technique si ce sont des pros.

> **À retenir.** Sur les questions difficiles, tenez la ligne du coffre : **ne bullshitez pas.** Une formule que vous utilisez sans la maîtriser à fond ? Dites-le simplement : « on n'a pas fait de maths de niveau supérieur, on comprend le principe, il faudrait pousser les études pour aller plus loin ». Une question dont vous n'avez pas la réponse ? Ne vous voilez pas la face, ne paniquez pas : « ça, on ne l'a pas creusé, on a préféré se concentrer sur … » et vous rebondissez sur un point que vous maîtrisez vraiment. L'honnêteté maîtrisée impressionne plus que le bluff qui s'effondre.

## Le temps mort au stand : tout le monde compte

Entre les passages, vous avez beaucoup de temps libre au stand, et des gens défilent. Erreur à ne pas faire : les ignorer. Même quelqu'un qui ne vous évalue pas officiellement peut peser à la délibération (les jurys délibèrent tous ensemble). Alors à chaque personne qui s'arrête, vous faites l'effort : « regardez notre projet », vous donnez envie, vous vous adaptez (plus de vulgarisation pour des jeunes, plus de technique pour des pros). Ne baissez jamais les bras en vous disant « encore un qui nous dérange ». C'est une journée, quelques heures : donnez tout à chacun.

## La remise des prix, et la victoire

Ça se termine dans l'amphithéâtre, et c'est long : installez-vous confortablement. Les prix défilent un par un (prix de la vidéo, prix Orange, prix partenaires…). Visez aussi les **prix partenaires** : en décrocher un est exceptionnel, aucune honte à ça. Et même si vous repartez les mains vides, l'expérience est immense : des prix sympas, des gens influents, des rencontres.

Nous, on a gagné. Franchement, on ne s'y attendait pas avec notre stand bâclé. Ce qui a joué en notre faveur, j'en suis convaincu : une **application réellement fonctionnelle et téléchargeable**, et un angle d'innovation fort. Soyons honnêtes, l'innovation était encore jeune, au stade prototype ; mais l'app, elle, tournait pour de vrai, et c'est ce concret qui a emporté la décision. Le produit bat l'idée, encore et toujours. Cette victoire nous a valu le **Prix Génialissime**, et avec lui la qualification pour l'*EUCYS* (concours européen des jeunes scientifiques) : représenter la France en Europe, quelque chose qu'on n'avait même pas osé imaginer en s'inscrivant.

> **Le conseil.** Si vous décrochez un jour le Prix Génialissime, et le billet pour l'EUCYS qui va avec, contactez-nous : on se fera un plaisir de vous orienter et de vous raconter notre expérience en détail.

## Le cocktail : ne partez pas trop tôt

Après la cérémonie, il y a souvent un cocktail, et il est excellent. **Restez-y.** Nous, on est partis trop vite (on voulait aller en boîte avec Aboussouan) et on l'a un peu regretté : ça valait le coup de traîner, de sympathiser, de serrer des mains. Réseautez comme sur LinkedIn, récupérez des contacts. C'est là, souvent, que se jouent les opportunités d'après (module 05).

## Ce qu'on en retient

- Le dossier est roi : LaTeX, structure scientifique (état de l'art, problématique, hypothèses, plan chronologique), v1 à la main *puis* l'IA.

- Dépensez les subventions, décrochez de *vrais* partenariats, soignez la vidéo.

- Ne débarquez jamais en touristes : répétez une semaine avant, habillez votre stand de posters, venez avec votre matériel.

- Démos interactives, honnêteté sur ce que vous ne maîtrisez pas, et donnez tout à chaque personne qui passe.

- Un vrai produit fonctionnel bat une belle idée. C'est ce qui nous a fait gagner le plus gros poisson.

*Fin de la chronique : Concours CGénial · Promo 2026*
