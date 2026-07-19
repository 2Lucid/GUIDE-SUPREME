# GUIDE SUPRÊME — Comment gagner tous les concours en DNL

> L'héritage de la classe · Promo 2026 · transmis par Clément Bellet-Odent & Lucas Gerhardt

Une **clé USB coffre-fort** et la **formation** qu'elle protège. Une fois la clé
branchée, un double-clic ouvre une porte blindée animée ; on tape le code, la porte
se fend, et les documents apparaissent. Tout est chiffré en AES-256-GCM, tourne hors
ligne, sans serveur, sans installation, sur Windows comme sur Mac.

## La formation (7 modules)

Les vrais conseils qui nous ont fait gagner, module par module :

| # | Module | En deux mots |
|---|--------|--------------|
| 00 | **MAESTRO** | Le contexte à donner à l'IA pour qu'elle pense « projet de concours » |
| 01 | **La méthode de projet** | Partir d'un problème, cadrer, prototyper, *mesurer = gagner* |
| 02 | **L'art de convaincre** | Expertise → confiance, montrer un vrai produit, oral naturel, récit |
| 03 | **L'IA comme moteur** | Rester sur la frontière des modèles, rendu « pas-IA », PDF en LaTeX |
| 04 | **La boîte à outils** | Git/GitHub, Vercel, domaines — le minimum vital |
| 05 | **Stratégie & opportunités** | Choisir ses combats, secteurs porteurs, forcer les opportunités, *social skills* |
| 06 | **Retours d'expérience** | Notre parcours réel, sans filtre |

PDF prêts à lire dans [`guide/build/`](guide/build/), sources LaTeX dans
[`guide/`](guide/), compilables avec [tectonic](https://tectonic-typesetting.github.io/).

## Le coffre

- **`coffre_pret/`** — le coffre scellé, prêt à copier à la racine d'une clé USB
  (`OUVRIR_LE_COFFRE.html`, `autorun.inf`, `coffre.ico`, `sceau/`). Contenu chiffré :
  il faut le code pour l'ouvrir.
- **`PREPARER_LE_COFFRE.html`** — l'atelier : dépose des PDF, choisis un code, il te
  rend un nouveau coffre. Tout se passe dans le navigateur, rien n'est envoyé nulle part.
- **`source/`** — la coquille du coffre (`shell.html`), l'icône, les scripts de build.
- **`LISEZMOI.md`** — le mode d'emploi complet du coffre.

## Compiler la formation

```bash
cd guide
for m in module-*.tex; do tectonic -o build "$m"; done
```

---

*Fait avec passion. La méthode marche : à vous de jouer.*
