# Installation

## Les skills
```
git clone https://github.com/Louis67810/IA-blue-print.git
cd IA-blue-print
python outils/synchroniser.py vers-pc --simuler
python outils/synchroniser.py vers-pc
```
Les skills arrivent dans `~/.claude/skills`. Un fichier remplacé est d'abord gardé dans `~/.claude/sauvegardes-skills/`. Ouvrir ensuite une **nouvelle** conversation Claude Code.

Garder cet emplacement : plusieurs scripts et guides citent `~/.claude/skills/…`.

## Mettre le dépôt à jour après un travail sur l'ordinateur
```
git pull
python outils/synchroniser.py depuis-pc
python outils/verifier.py
git add -A
git commit -m "Ce qui a changé"
git push
```
Si un autre ordinateur a envoyé des changements, les installer d'abord (`vers-pc`) : `depuis-pc` remplace les fichiers du dépôt par ceux de l'ordinateur. Le script ne supprime jamais rien ; il liste les fichiers présents d'un seul côté.

## Dépendances

| Pour | Il faut |
|---|---|
| les outils | Python 3.12 et Node 24 (versions utilisées) |
| planches, textures, exports PDF | `pip install pillow` |
| rendus HTML et captures de sites | Google Chrome |
| Figma | l'application Figma, le plugin Figwright et son serveur MCP |

### Figwright
Version utilisée : `@figwright/mcp` 0.4.0.
```
mkdir ~/figwright-runtime
cd ~/figwright-runtime
npm install @figwright/mcp@0.4.0
claude mcp add --scope user figwright -- node <chemin complet>/figwright-runtime/node_modules/@figwright/mcp/dist/index.mjs
```
Ouvrir ensuite le plugin Figwright dans le fichier Figma et demander « connecte-toi à Figwright ». Les scripts LinkedIn cherchent le serveur dans `~/figwright-runtime` ; pour un autre endroit, remplir la variable `FIGWRIGHT_SERVER`.

## Ce qui n'est pas dans le dépôt
- **Le fichier Figma** : les skills citent ses ids, il faut y avoir accès.
- **Les exports bruts** de `illustration-systeme/bibliotheque/_brut/` (environ 120 Mo) : des intermédiaires et des vérifications. Le résultat rangé est là ; seul `bibliotheque/range.py` en a besoin, pour tout reconstruire.
- Les skills Framer et `ruff-design` (voir [les 8 skills](2-skills.md)).
- La mémoire de Claude sur l'ordinateur de Louis : ce qui sert au projet est repris dans ces guides.
