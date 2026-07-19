# Coffre

Une clé USB qui, une fois branchée, laisse voir un fichier `OUVRIR_LE_COFFRE`.
Un double-clic ouvre une porte blindée, on tape un code, la porte se fend, et
l'archive des cours apparaît. Les PDF sont chiffrés en AES-256-GCM. Tout tourne
hors ligne, sans serveur, sans installation, sur Windows comme sur Mac.

---

## Ce qu'il faut savoir en premier

Le fameux « ça s'ouvre tout seul quand je branche » n'existe plus. Windows a
supprimé l'autorun des clés USB en 2011 (les virus s'en servaient), et Mac ne
l'a jamais eu. Le seul geste incompressible, c'est un double-clic sur un seul
fichier, sur une clé qui s'appelle COFFRE. Ce n'est pas une limite du projet,
c'est le système.

La solidité du chiffrement ne tient qu'à la longueur du code. Le coffre est
hors ligne, dans les mains de qui l'attaque : pas de serveur pour bloquer après
trois essais. Un GPU teste environ 10 000 codes par seconde contre ce réglage.

| Code            | Tient          |
|-----------------|----------------|
| `2026`          | 1 seconde      |
| `260726`        | 1 minute       |
| `STAN2026`      | 4 ans          |
| `STANISLAS2026` | des millions d'années |

Pour un usage entre camarades, même un code court suffit : le dossier sur la clé
ne montre que du bruit. Pour que ça résiste à quelqu'un qui essaie vraiment,
prends dix caractères que ta classe devine et pas les autres.

Si tu perds le code, le contenu est perdu. Il n'y a pas de porte de service.

---

## Les deux étages

Le projet se construit en deux temps. Ne pas confondre.

**Étage 1, sur ta machine, une fois.** `build.py` prend la coquille du coffre
(`shell.html`) et l'icône (`coffre.ico`), les encode, et les glisse dans
`PREPARER_LE_COFFRE.html`. Tu ne relances ça que si tu modifies l'apparence du
coffre ou l'icône.

**Étage 2, dans le navigateur, à chaque coffre.** Tu ouvres
`PREPARER_LE_COFFRE.html`, tu déposes tes PDF, tu choisis le code, tu scelles.
La page chiffre tout dans ton navigateur et te rend `coffre.zip`. C'est le
contenu de ce zip qui va sur la clé.

La coquille `shell.html` apparaît donc à deux endroits : encodée dans l'atelier,
et réécrite (avec le code injecté) dans le zip final. C'est voulu.

---

## Utiliser (sans rien modifier)

1. Ouvre `PREPARER_LE_COFFRE.html` dans Chrome, Edge ou Firefox. Cette page
   reste chez toi, elle ne va pas sur la clé.
2. Dépose tes PDF, nomme-les, remplis les matières.
3. Choisis le code. La jauge te dit ce qu'il vaut en temps réel.
4. Clique sur Sceller. Tu récupères `coffre.zip`.
5. Dézippe, copie les quatre éléments à la racine de la clé :
   `OUVRIR_LE_COFFRE.html`, `autorun.inf`, `coffre.ico`, et le dossier `sceau/`.

Sur la clé, plus de dossier de cours lisible : juste `sceau/`, illisible. Pour
changer le code ou ajouter un cours, repasse par l'atelier.

---

## Modifier

Tout est éditable à la main, c'est du HTML/CSS/JS sans dépendance ni framework.

- `source/shell.html` : le coffre lui-même. Couleurs (les variables CSS en haut),
  animation d'ouverture, mise en page de l'archive, lecteur PDF. **Ne touche pas**
  à la ligne qui contient `//__SEL__` : c'est l'ancre où l'atelier injecte le
  code au moment de sceller.
- `source/atelier.template.html` : l'atelier avant compilation. La jauge de
  force, la table des documents, la logique de chiffrement.
- `source/coffre.ico` : l'icône du lecteur. Régénérable avec `ico.py`
  (nécessite Pillow : `pip install pillow`).
- `source/autorun.inf` : renomme le lecteur en COFFRE et pose l'icône sous
  Windows. Généré automatiquement dans le zip, cette copie est là pour référence.

Après toute modif de `shell.html` ou `coffre.ico` :

```
cd source
python3 build.py
```

Ça réécrit `PREPARER_LE_COFFRE.html` à l'étage au-dessus. Recharge la page,
re-scelle, la clé est à jour.

---

## Sous le capot

- Clé dérivée du code par PBKDF2-SHA256, un million de tours (constante `TOURS`
  dans `atelier.template.html`). Monter le nombre de tours ralentit une attaque,
  mais ralentit aussi l'ouverture légitime : à ajuster ensemble avec la coquille,
  qui lit la valeur écrite dans le coffre.
- Chaque PDF et le manifeste (titres, matières, tailles) sont chiffrés
  séparément en AES-256-GCM, chacun avec son propre vecteur d'initialisation.
- GCM est authentifié : un mauvais code ne « refuse » pas poliment, il produit
  des octets invalides que le navigateur rejette. Aucun demi-déchiffrement
  possible.
- Un PDF n'est déchiffré que lorsqu'on clique dessus, puis gardé en mémoire pour
  la session. Rien n'est réécrit sur le disque.
- Le zip est fabriqué en clair par l'atelier, méthode « stockée » (pas de
  recompression, les PDF le sont déjà).

---

## Arborescence

```
coffre/
  PREPARER_LE_COFFRE.html      l'atelier compilé, prêt à l'emploi
  LISEZMOI.md                  ce fichier
  source/
    shell.html                 le coffre (ce qui finit sur la clé)
    atelier.template.html      l'atelier avant compilation
    coffre.ico                 l'icône du lecteur
    autorun.inf                renommage + icône (référence)
    build.py                   régénère PREPARER_LE_COFFRE.html
    ico.py                     régénère coffre.ico
```

Ce qui va sur la clé n'est aucun de ces fichiers directement : c'est le contenu
de `coffre.zip`, produit par l'atelier.
