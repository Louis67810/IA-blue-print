"""Contrôle du dépôt. À lancer après chaque modification : python outils/verifier.py

Vérifie que les fichiers cités entre `accents graves` ou en lien existent, que chaque skill a son
en-tête (name, description), sa section « Entrées et sortie » et sa fiche dans la carte de
l'aiguilleur, et qu'aucun secret ni chemin personnel ne traîne. Sort en erreur s'il y a un problème.
Les archives et les travaux déjà produits (sorties/) ne sont pas contrôlés.
"""
import os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SK = os.path.join(R, "skills")
EXT = r"(?:md|py|mjs|js|json|html|css|jpg|png|svg|ts)"
IGNORE = ("/archives/", "/_archives/", "/sorties/", "/_brut/", "/retours/", "/exemples/")
# Cités mais absents exprès : fichiers d'Anatomy non repris (voir rendu-iso/SKILL.md), noms d'exemple.
ABSENTS = ("references/3d.md", "kit/turn.mjs", "kit/turn-audit.mjs", "scripts/turn-", "examples/raptor-engine/",
           "banque/tests/vN.json", "projet/style-marque.css")
pb = []

def lire(p):
    return open(p, encoding="utf-8", errors="replace").read()

# Index des fins de chemin, pour accepter `references/regles.md` cité depuis un sous-dossier.
tous = []
for d, sous, noms in os.walk(R):
    sous[:] = [s for s in sous if s not in (".git", "__pycache__", "node_modules")]
    tous += [os.path.relpath(os.path.join(d, n), R).replace(os.sep, "/") for n in noms]

def existe(c, md):
    c = c.split("#")[0].replace("~/.claude/skills/", "skills/")
    rel = os.path.relpath(md, R).replace(os.sep, "/")
    racine = "/".join(rel.split("/")[:2]) if rel.startswith("skills/") else ""
    for base in (os.path.dirname(rel), racine, "skills", ""):
        if os.path.exists(os.path.join(R, os.path.normpath(os.path.join(base, c)))):
            return True
    # sinon : un fichier du même skill dont le chemin finit pareil
    return any(t.endswith("/" + c) and t.startswith(racine) for t in tous)

n = 0
for t in tous:
    if not t.endswith(".md") or any(i in "/" + t for i in IGNORE) or "journal" in t:
        continue
    md = os.path.join(R, t)
    txt = re.sub(r"```.*?```", "", lire(md), flags=re.S)
    cites = set(re.findall(r"`([\w./~-]+/[\w./-]+\." + EXT + r")`", txt))
    cites |= {c for c in re.findall(r"\]\(([^)\s]+)\)", txt) if not re.match(r"https?:|#|mailto:", c)}
    for c in sorted(cites):
        # sorties/ : produit pendant le travail ; <...> : exemple de nom
        if "sorties/" in c or "<" in c or c.startswith(ABSENTS):
            continue
        n += 1
        if not existe(c, md):
            pb.append(f"fichier cité introuvable : {t} -> {c}")

carte = lire(os.path.join(SK, "aiguilleur/references/carte.md"))
for s in sorted(os.listdir(SK)):
    p = os.path.join(SK, s, "SKILL.md")
    if not os.path.exists(p):
        pb.append(f"{s} : pas de SKILL.md"); continue
    txt = lire(p)
    tete = re.match(r"---\r?\n(.*?)\r?\n---", txt, re.S)
    if not tete or not re.search(rf"^name: {s}\s*$", tete[1], re.M) or "description:" not in tete[1]:
        pb.append(f"{s} : en-tête name/description à corriger")
    if s != "aiguilleur":
        if not re.search(r"^## Entrées et sortie", txt, re.M):
            pb.append(f"{s} : section « Entrées et sortie » absente")
        if f"### `{s}`" not in carte:
            pb.append(f"{s} : pas de fiche dans aiguilleur/references/carte.md")

SECRET = re.compile(r"ghp_\w{20}|github_pat_\w{20}|sk-[\w-]{24,}|AKIA[0-9A-Z]{16}|AIza[\w-]{30}|figd_[\w-]{10}|ntn_\w{20}|BEGIN [A-Z ]*PRIVATE KEY")
PERSO = re.compile(r"[A-Z]:[\/]+Users[\/]+\w+", re.I)
for t in tous:
    if not re.search(r"\.(md|py|mjs|js|json|html|css|txt|ts|log)$", t) or t == "outils/verifier.py":
        continue
    txt = lire(os.path.join(R, t))
    if SECRET.search(re.sub(r"data:[\w/+.-]+;base64,[A-Za-z0-9+/=]+", "", txt)):  # images et polices intégrées : pas des secrets
        pb.append(f"secret possible : {t}")
    if PERSO.search(txt) and not any(i in "/" + t for i in IGNORE):
        pb.append(f"chemin propre à un ordinateur : {t}")

print(f"{n} liens contrôlés, {len(pb)} problème(s)")
print("\n".join(pb))
sys.exit(bool(pb))
