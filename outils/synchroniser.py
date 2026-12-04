"""Copie les skills entre ce dépôt et l'ordinateur (~/.claude/skills).

    python outils/synchroniser.py vers-pc      # dépôt -> PC (installer, mettre à jour)
    python outils/synchroniser.py depuis-pc    # PC -> dépôt (avant un commit)
    ... --simuler                              # montre ce qui changerait, n'écrit rien

Copie et remplace les fichiers modifiés. Ne supprime jamais rien : les fichiers présents
seulement à l'arrivée sont listés, à toi de décider. Avant de remplacer un fichier sur le PC,
l'ancien est gardé dans ~/.claude/sauvegardes-skills/<date>/.
"""
import filecmp, os, shutil, sys, time

sys.stdout.reconfigure(encoding="utf-8")
DEPOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "skills")
PC = os.path.expanduser("~/.claude/skills")
SKILLS = ["aiguilleur", "mise-en-page", "brief-illustration", "illustrateur",
          "illustration-systeme", "ruff-visuels-linkedin", "posts-x", "rendu-iso"]
IGNORE_DOSSIERS = {"__pycache__", "node_modules", ".figwright", ".git"}
# Fichiers de travail lourds (exports bruts, vérifications). Une seule exception : les pages de référence.
def ignore(rel):
    rel = rel.replace(os.sep, "/")
    if any(p in IGNORE_DOSSIERS for p in rel.split("/")):
        return True
    if rel.endswith(".log"):
        return True
    return "/_brut/" in f"/{rel}/" and not "illustration-systeme/pages/_brut/pages1x/".startswith(rel + "/") \
        and not rel.startswith("illustration-systeme/pages/_brut/pages1x/")

def fichiers(base):
    trouves = set()
    for s in SKILLS:
        for d, sous, noms in os.walk(os.path.join(base, s)):
            sous[:] = [x for x in sous if not ignore(os.path.relpath(os.path.join(d, x), base))]
            trouves |= {r for n in noms if not ignore(r := os.path.relpath(os.path.join(d, n), base))}
    return trouves

def main():
    sens = next((a for a in sys.argv[1:] if a in ("vers-pc", "depuis-pc")), None)
    if not sens:
        sys.exit(__doc__)
    simuler = "--simuler" in sys.argv
    src, dst = (DEPOT, PC) if sens == "vers-pc" else (PC, DEPOT)
    if sens == "vers-pc":
        sauvegarde = os.path.expanduser(f"~/.claude/sauvegardes-skills/{time.strftime('%Y-%m-%d-%H%M%S')}")
    a, b = fichiers(src), fichiers(dst)
    nouveaux = modifies = 0
    for r in sorted(a):
        s, d = os.path.join(src, r), os.path.join(dst, r)
        existe = os.path.exists(d)
        if existe and filecmp.cmp(s, d, shallow=False):
            continue
        nouveaux += not existe
        modifies += existe
        if existe or simuler:
            print("modifié " if existe else "nouveau ", r)
        if simuler:
            continue
        if existe and sens == "vers-pc":
            g = os.path.join(sauvegarde, r)
            os.makedirs(os.path.dirname(g), exist_ok=True)
            shutil.copy2(d, g)
        os.makedirs(os.path.dirname(d), exist_ok=True)
        shutil.copy2(s, d)
    for r in sorted(b - a):
        print("seulement à l'arrivée (non supprimé) ", r)
    print(f"\n{'Simulation : ' if simuler else ''}{nouveaux} nouveau(x), {modifies} modifié(s), {len(a)} fichiers au total.")

main()
