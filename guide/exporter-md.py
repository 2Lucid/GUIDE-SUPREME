#!/usr/bin/env python3
"""Exporte les modules et chroniques du coffre en Markdown, dans guide/md/.

Usage : python3 exporter-md.py          (depuis guide/)

Pourquoi : les .md sont le format que les IA lisent le mieux. GUIDE-COMPLET.md
rassemble tout le guide en un seul fichier à coller en contexte.
Les .md sont générés depuis les .tex : ne pas les éditer à la main.
"""
import re
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "md"

FICHIERS = [
    "depart.tex",
    "module-0-maestro.tex",
    "module-1-methode.tex",
    "module-2-convaincre.tex",
    "module-3-ia.tex",
    "module-4-outils.tex",
    "module-5-strategie.tex",
    "module-6-retours.tex",
    "chronique-1-science-factor.tex",
    "chronique-2-faites-de-la-science.tex",
    "chronique-3-cgenial.tex",
]

CALLOUTS = {"conseil": "Le conseil", "piege": "Piège classique", "aretenir": "À retenir"}


def lire_accolade(s, i):
    """s[i] doit être '{' ; renvoie (contenu, index après '}')."""
    prof = 0
    j = i
    while j < len(s):
        if s[j] == "{":
            prof += 1
        elif s[j] == "}":
            prof -= 1
            if prof == 0:
                return s[i + 1 : j], j + 1
        j += 1
    raise ValueError("accolade non fermée")


def args_commande(s, i, n):
    """Lit n arguments {..} à partir de i (espaces et retours tolérés)."""
    args = []
    for _ in range(n):
        while i < len(s) and s[i] in " \n\t":
            i += 1
        contenu, i = lire_accolade(s, i)
        args.append(contenu)
    return args, i


def inline(t):
    """Convertit les commandes de mise en forme à l'intérieur d'un paragraphe."""
    t = re.sub(r"\\\\\[[^\]]*\]", " ", t)  # \\[4pt]
    t = t.replace("\\\\", " ")
    for _ in range(4):  # gras/italique imbriqués
        t = re.sub(r"\\textbf\{([^{}]*)\}", r"**\1**", t)
        t = re.sub(r"\\emph\{([^{}]*)\}", r"*\1*", t)
        t = re.sub(r"\\texttt\{([^{}]*)\}", r"`\1`", t)
        t = re.sub(r"\\itshape\s*", "", t)
    t = re.sub(r"\\enfr\{([^{}]*)\}\{([^{}]*)\}", r"*\1* (\2)", t)
    t = re.sub(r"\\href\{([^{}]*)\}\{([^{}]*)\}", r"[\2](\1)", t)
    t = re.sub(r"\\eyebrow\{([^{}]*)\}", r"*\1*", t)
    t = re.sub(r"\\textsuperscript\{e\}", "ᵉ", t)
    t = t.replace("\\ldots", "…")
    t = t.replace("{,}", ",")
    t = t.replace("\\%", "%").replace("\\&", "&").replace("\\_", "_").replace("\\#", "#")
    t = t.replace("\\textbullet", "·")
    t = t.replace("\\,", " ").replace("~", " ")
    # groupes restants sans commande ({...} de protection)
    for _ in range(3):
        t = re.sub(r"\{([^{}\\]*)\}", r"\1", t)
    t = re.sub(r"\s+", " ", t)
    return t.strip()


def paragraphes_callout(contenu, etiquette):
    """Contenu d'un bloc conseil/piege/aretenir -> blockquote Markdown."""
    paras = [inline(p) for p in re.split(r"\n\s*\n", contenu.strip()) if p.strip()]
    corps = ("\n>\n> ").join(paras)
    return f"> **{etiquette}.** {corps}"


def convertir(source):
    texte = source.split("\\begin{document}", 1)[1].split("\\end{document}", 1)[0]
    # commentaires (mais pas \%)
    texte = re.sub(r"(?<!\\)%.*", "", texte)

    ilots = []

    def proteger(md):
        ilots.append(md)
        return f"\n\x00{len(ilots) - 1}\x00\n"

    # --- couverture ---
    m = re.search(r"\\(module|chronique|lecouv)\b", texte)
    genre = m.group(1)
    if genre == "lecouv":  # couverture libre : {NUM}{LABEL}{TITRE}{sous-titre}{méta}
        args, fin = args_commande(texte, m.end(), 5)
        entete = f"# {inline(args[1]).capitalize()} · {inline(args[2])}\n\n*{inline(args[3])}*"
    else:
        args, fin = args_commande(texte, m.end(), 3)
        etiquette = "Module" if genre == "module" else "Chronique"
        entete = f"# {etiquette} {args[0]} · {inline(args[1])}\n\n*{inline(args[2])}*"
    texte = texte[: m.start()] + proteger(entete) + texte[fin:]

    # --- exergue ---
    while True:
        m = re.search(r"\\exergue\s*\{", texte)
        if not m:
            break
        contenu, fin = lire_accolade(texte, m.end() - 1)
        texte = texte[: m.start()] + proteger("> " + inline(contenu)) + texte[fin:]

    # --- blocs Prompt (verbatim, protégés tels quels) ---
    texte = re.sub(
        r"\\begin\{Prompt\}\n?(.*?)\\end\{Prompt\}",
        lambda m: proteger("```text\n" + m.group(1).rstrip() + "\n```"),
        texte,
        flags=re.S,
    )

    # --- citations ---
    texte = re.sub(
        r"\\begin\{quote\}(.*?)\\end\{quote\}",
        lambda m: proteger("> *" + inline(m.group(1)) + "*"),
        texte,
        flags=re.S,
    )

    # --- toolbox (module 04) ---
    def md_toolbox(m):
        titre, corps = m.group(1), m.group(2)
        lignes = [f"**{inline(titre)}**", ""]
        for a, b in re.findall(r"\\cmd\{([^{}]*)\}\{([^{}]*)\}", corps):
            lignes.append(f"- `{a.strip()}` : {inline(b)}")
        return proteger("\n".join(lignes))

    texte = re.sub(
        r"\\begin\{toolbox\}\{([^}]*)\}(.*?)\\end\{toolbox\}", md_toolbox, texte, flags=re.S
    )

    # --- palmarès (module 06) ---
    ARG = r"\{((?:[^{}]|\{[^{}]*\})*)\}"  # tolère un niveau d'accolades imbriquées
    rangs = re.findall(r"\\concours" + ARG * 3, texte)
    if rangs:
        table = ["| Concours | Format | Résultat |", "|---|---|---|"]
        table += [f"| {inline(a)} | {inline(b)} | {inline(c)} |" for a, b, c in rangs]
        premier = re.search(r"\\concours\{", texte)
        texte = texte[: premier.start()] + proteger("\n".join(table)) + texte[premier.start() :]
        texte = re.sub(r"\\concours" + ARG * 3, "", texte)

    # --- blocs d'appel ---
    for env, etiquette in CALLOUTS.items():
        texte = re.sub(
            rf"\\begin\{{{env}\}}(.*?)\\end\{{{env}\}}",
            lambda m, e=etiquette: proteger(paragraphes_callout(m.group(1), e)),
            texte,
            flags=re.S,
        )

    # --- parcours ligne à ligne : sections, listes, paragraphes ---
    sortie = []
    pile = []  # ('ul',) ou ('ol', compteur)
    tampon = []
    tampon_item = None  # None = paragraphe, sinon préfixe de l'item

    def vider():
        nonlocal tampon, tampon_item
        if tampon:
            contenu = inline(" ".join(tampon))
            if contenu:
                if tampon_item is not None:
                    sortie.append(tampon_item + contenu)
                else:
                    sortie.append(contenu)
                sortie.append("")
        tampon = []
        tampon_item = None

    for brute in texte.splitlines():
        ligne = brute.strip()
        if not ligne:
            vider()
            continue
        m = re.match(r"\\(sub)?section\*?\{(.*)\}\s*$", ligne)
        if m:
            vider()
            sortie += [("### " if m.group(1) else "## ") + inline(m.group(2)), ""]
            continue
        if re.match(r"\\begin\{(itemize|enumerate)\}", ligne):
            vider()
            pile.append(["ol", 0] if "enumerate" in ligne else ["ul"])
            continue
        if re.match(r"\\end\{(itemize|enumerate)\}", ligne):
            vider()
            if pile:
                pile.pop()
            if not pile:
                sortie.append("")
            continue
        if ligne.startswith("\\item"):
            vider()
            retrait = "    " * (len(pile) - 1)
            if pile and pile[-1][0] == "ol":
                pile[-1][1] += 1
                tampon_item = f"{retrait}{pile[-1][1]}. "
            else:
                tampon_item = retrait + "- "
            tampon = [ligne[len("\\item") :].strip()]
            continue
        if ligne.startswith("\x00"):
            vider()
            sortie += [ligne, ""]
            continue
        # lignes purement décoratives (filets, ressorts, etc.)
        if re.match(r"^(\\vfill|\\newpage|\\vspace|\\null|\{\\color|\{\\mono)", ligne):
            continue
        tampon.append(ligne)
    vider()

    md = "\n".join(sortie)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    md = re.sub(r"\x00(\d+)\x00", lambda m: ilots[int(m.group(1))], md)
    return md


def main():
    OUT.mkdir(exist_ok=True)
    morceaux = []
    for nom in FICHIERS:
        source = (HERE / nom).read_text(encoding="utf-8")
        md = convertir(source)
        avert = "<!-- Généré depuis " + nom + " par exporter-md.py, ne pas éditer à la main. -->\n\n"
        (OUT / nom.replace(".tex", ".md")).write_text(avert + md, encoding="utf-8")
        morceaux.append(md.strip())
        restes = sorted(set(re.findall(r"\\[a-zA-Z]+", md)))
        etat = ("reste : " + ", ".join(restes)) if restes else "propre"
        print(f"  {nom.replace('.tex', '.md'):44s} {etat}")

    entete = (
        "# LE COFFRE · Le guide complet, édition Markdown\n\n"
        "> Toute la formation (le départ + les modules 00 à 06) et les chroniques de\n"
        "> concours, dans le format que les IA lisent le mieux. Colle ce fichier en début de\n"
        "> conversation (Claude, ChatGPT, Gemini…) ou pose-le à la racine de ton projet\n"
        "> pour un agent (Claude Code, Codex, Antigravity), puis demande :\n"
        "> « aide-moi à appliquer cette méthode à mon projet : [décris-le] ».\n"
        ">\n"
        "> Généré depuis les sources LaTeX (guide/). Version PDF : guide/build/.\n"
    )
    complet = entete + "\n\n---\n\n" + "\n\n---\n\n".join(morceaux) + "\n"
    (OUT / "GUIDE-COMPLET.md").write_text(complet, encoding="utf-8")
    print(f"  GUIDE-COMPLET.md                             {len(complet)//1000} ko")


if __name__ == "__main__":
    main()
