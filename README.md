# GUIDE SUPRÊME : Comment gagner tous les concours en DNL

> L'héritage de la classe · Promo 2026 · transmis par Clément Bellet-Odent & Lucas Gerhardt

Une **clé USB coffre-fort** et la **formation** qu'elle protège. Une fois la clé
branchée, un double-clic ouvre une porte blindée animée ; on tape le code, la porte
se fend, et les documents apparaissent. Tout est chiffré en AES-256-GCM, tourne hors
ligne, sans serveur, sans installation, sur Windows comme sur Mac.

## La formation (7 modules)

Les vrais conseils qui nous ont fait gagner, module par module, écrits cash, pas en
langue de bois :

| # | Module | En deux mots |
|---|--------|--------------|
| 00 | **MAESTRO** | Le contexte à coller à l'IA pour qu'elle pense « projet de concours » |
| 01 | **La méthode de projet** | Partir d'un problème *utile et grand*, cadrer, prototyper, *mesurer = gagner* |
| 02 | **L'art de convaincre** | **Arrondir sans mentir**, montrer un vrai produit, oral naturel, récit |
| 03 | **L'IA comme moteur** | Un accélérateur pour *tous* les domaines, utilisé avec tête, PDF en LaTeX |
| 04 | **La boîte à outils** | Git/GitHub, Vercel, domaines, le minimum vital |
| 05 | **Stratégie & opportunités** | Choisir ses combats et ses coéquipiers, forcer les opportunités, *social skills* |
| 06 | **Retours d'expérience** | Notre parcours réel, sans filtre, + le palmarès |

PDF prêts à lire dans [`guide/build/`](guide/build/), sources LaTeX dans
[`guide/`](guide/), compilables avec [tectonic](https://tectonic-typesetting.github.io/).

## Les chroniques de concours

Des récits détaillés, un par concours : comment ça s'est *vraiment* passé, du dossier à la
remise des prix, avec les leçons concrètes à réutiliser. Même identité visuelle que les
modules.

| # | Chronique | Résultat |
|---|-----------|----------|
| 01 | **Science Factor** | Prix Lycée + Prix Orange Numérique |
| 02 | **Faites de la science** | 2ᵉ régional (Toulon) |
| 03 | **Concours CGénial** | Lauréat → qualifié pour la Génialissime (EUCYS) |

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
for m in module-*.tex chronique-*.tex; do tectonic -o build "$m"; done
```

---

*Fait avec passion. La méthode marche : à vous de jouer.*
