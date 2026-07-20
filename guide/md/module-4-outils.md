<!-- Généré depuis module-4-outils.tex par exporter-md.py, ne pas éditer à la main. -->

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
