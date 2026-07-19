#!/usr/bin/env python3
"""
Reconstruit PREPARER_LE_COFFRE.html.

L'atelier embarque deux choses en base64 : la coquille du coffre (shell.html,
le fichier qui finit sur la clé) et l'icone (coffre.ico). Quand tu modifies
l'un ou l'autre, relance ce script pour regenerer l'atelier.

    python3 build.py

Aucune dependance. Python 3 standard suffit.
"""
import base64
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent

def lire(nom):
    p = ICI / nom
    if not p.exists():
        sys.exit(f"Manquant : {nom} (attendu a cote de build.py)")
    return p.read_bytes()

def main():
    shell = lire("shell.html")
    ico = lire("coffre.ico")
    gabarit = lire("atelier.template.html").decode("utf-8")

    if "//__SEL__" not in shell.decode("utf-8"):
        sys.exit("shell.html a perdu son ancre //__SEL__, l'injection du code ne marchera plus.")

    out = (gabarit
           .replace("__SHELL_B64__", base64.b64encode(shell).decode())
           .replace("__ICO_B64__", base64.b64encode(ico).decode()))

    if "__SHELL_B64__" in out or "__ICO_B64__" in out:
        sys.exit("Une ancre n'a pas ete remplacee. Verifie atelier.template.html.")

    cible = ICI.parent / "PREPARER_LE_COFFRE.html"
    cible.write_text(out, encoding="utf-8")
    ko = len(out.encode()) / 1024
    print(f"OK  ->  {cible.name}  ({ko:.0f} Ko)")
    print(f"    coquille : {len(shell)/1024:.0f} Ko   icone : {len(ico)/1024:.0f} Ko")

if __name__ == "__main__":
    main()
