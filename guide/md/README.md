# Le guide en Markdown, pour les IA

Les PDF sont faits pour les humains. Ces fichiers `.md`, eux, sont faits pour les IA :
même contenu, format brut, parfait à coller en contexte. C'est le coffre qui applique
son propre module 03 : plus tu donnes de vrai contexte, meilleur est ce qui sort.

## Trois façons de s'en servir

1. **Tout le guide d'un coup.** Colle `GUIDE-COMPLET.md` en début de conversation
   (Claude, ChatGPT, Gemini…), puis demande : « aide-moi à appliquer cette méthode à
   mon projet : [décris-le] ». L'IA connaît alors toute la méthode, les pièges et les
   récits de concours.
2. **Un sujet précis.** Colle seulement le module utile : `module-2-convaincre.md`
   avant de préparer un oral, la chronique du concours que tu vises avant de t'inscrire.
3. **Avec un agent.** Pose `GUIDE-COMPLET.md` à la racine de ton projet : Claude Code,
   Codex ou Antigravity le liront comme contexte de travail (mode d'emploi des agents
   dans le module 04).

Dans tous les cas, commence ta conversation par le prompt de cadrage MAESTRO
(`module-0-maestro.md`, ou le fichier `MAESTRO.md` à côté) : le contexte d'abord, la
demande ensuite.

## Régénérer

Ces fichiers sont générés depuis les sources LaTeX, ne les édite pas à la main :

```bash
cd guide
python3 exporter-md.py
```

À relancer après chaque modification des `.tex`, pour que PDF et Markdown racontent
toujours la même chose.
