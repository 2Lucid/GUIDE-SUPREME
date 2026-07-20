# GUIDE SUPRÊME : Comment gagner tous les concours en DNL

> L'héritage de la classe · Promo 2026 · transmis par Clément Bellet-Odent & Lucas Gerhardt

Une **clé USB coffre-fort** et la **formation** qu'elle protège. Une fois la clé
branchée, un double-clic ouvre une porte blindée animée ; on tape le code, la porte
se fend, et les documents apparaissent. Tout est chiffré en AES-256-GCM, tourne hors
ligne, sans serveur, sans installation, sur Windows comme sur Mac.

## La formation

On commence par **DÉPART**, la porte d'entrée : la méthode en dix lignes, la liste des
vrais gestes (LinkedIn, GitHub, subventions, kit du jour J…), et où creuser selon sa
situation. Le reste se pioche, ne se lit pas d'un bloc. Tout vaut pour **tous** les
projets : appli, montage, manip de physique, expérience de chimie.

| # | Document | En deux mots |
|---|----------|--------------|
| GO | **Départ** | À lire d'abord : la méthode en dix lignes + les vrais gestes à faire |
| 00 | **MAESTRO** | Le contexte à coller à l'IA pour qu'elle pense « projet de concours » |
| 01 | **La méthode de projet** | Partir d'un problème *utile et grand*, cadrer, prototyper, *mesurer = gagner* |
| 02 | **L'art de convaincre** | **Arrondir sans mentir**, montrer un vrai produit (ou une manip), oral naturel |
| 03 | **L'IA comme moteur** | Un accélérateur pour *tous* les domaines, utilisé avec tête, PDF en LaTeX |
| 04 | **La boîte à outils** | Git/GitHub, Vercel, LaTeX, les agents (Claude Code, Codex, Antigravity) |
| 05 | **Stratégie & opportunités** | Choisir ses combats et ses coéquipiers, forcer les opportunités, *social skills* |
| 06 | **Retours d'expérience** | Notre parcours réel, sans filtre, + le palmarès |

PDF prêts à lire dans [`guide/build/`](guide/build/), sources LaTeX dans
[`guide/`](guide/), compilables avec [tectonic](https://tectonic-typesetting.github.io/).

**Édition Markdown pour les IA** : chaque document existe aussi en `.md` dans
[`guide/md/`](guide/md/), dont [`GUIDE-COMPLET.md`](guide/md/GUIDE-COMPLET.md), tout le
guide en un seul fichier à coller dans une conversation (ou à poser à la racine d'un
projet pour un agent) afin de donner tout le contexte d'un coup. Régénération après
modification des `.tex` : `cd guide && python3 exporter-md.py`.

## Les chroniques de concours

Des récits détaillés, un par concours : comment ça s'est *vraiment* passé, du dossier à la
remise des prix, avec les leçons concrètes à réutiliser. Même identité visuelle que les
modules.

| # | Chronique | Résultat |
|---|-----------|----------|
| 01 | **Science Factor** | Prix Lycée + Prix Orange Numérique |
| 02 | **Faites de la science** | 2ᵉ régional (Toulon) |
| 03 | **Concours CGénial** | Lauréat : Prix Génialissime → EUCYS |

*(D'autres chroniques s'ajouteront au fil des concours racontés.)*

**Notre palmarès :** Science Factor (Prix Lycée + Orange Numérique) · Faites de la science
(2ᵉ régional, Toulon) · Concours CGénial (**Prix Génialissime** → qualification à l'**EUCYS**,
le concours européen des jeunes scientifiques) · un concours de l'Académie des sciences.

## Le coffre

- **`coffre_pret/`**, le coffre scellé, prêt à copier à la racine d'une clé USB
  (`OUVRIR_LE_COFFRE.html`, `autorun.inf`, `coffre.ico`, `sceau/`). Contenu chiffré :
  il faut le code pour l'ouvrir. *(À re-sceller après chaque mise à jour des PDF.)*
- **`PREPARER_LE_COFFRE.html`**, l'atelier : dépose des PDF, choisis un code, il te
  rend un nouveau coffre. Tout se passe dans le navigateur, rien n'est envoyé nulle part.
- **`source/`**, la coquille du coffre (`shell.html`), l'icône, les scripts de build.
- **`LISEZMOI.md`**, le mode d'emploi complet du coffre.

## Compiler la formation

```bash
cd guide
for m in depart.tex module-*.tex chronique-*.tex; do tectonic -o build "$m"; done
```

---

*Fait avec passion. La méthode marche : à vous de jouer.*
