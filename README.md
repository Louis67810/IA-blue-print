# IA Blueprint

Le système d'IA créatif de Louis Staub (Ruff Agency) : 8 skills qui transforment une demande, même floue, en pages, sections, illustrations, carrousels ou posts, dans un style précis et sans rendu « fait par une IA ».

| A3 · soirées libres | B1 · facture payée |
|---|---|
| ![Tableau du soir vide](skills/illustrateur/sorties/delesto-variantes-03-12/A3.png) | ![Facture payée devant ses rappels](skills/illustrateur/sorties/delesto-variantes-03-12/B1.png) |

*Illustrations dessinées dans Figma par l'illustrateur, à partir de briefs écrits par un autre agent (03/12/2026).*

## Par où commencer
- **Tu es une IA** : lis [AGENTS.md](AGENTS.md). Il dit quoi lire selon la tâche, et ce qu'il ne faut pas casser.
- **Tu es une personne** : lis [le projet en clair](docs/1-projet.md), puis [l'installation](docs/6-installation.md).

- **Tu veux voir les pages et le quiz** : récupère le dépôt, puis ouvre `A-REGARDER.html`.

## Ce qu'il y a dedans
```
A-REGARDER.html      sommaire des pages faites et des quiz, à ouvrir dans un navigateur
AGENTS.md            point d'entrée pour une IA (CLAUDE.md y renvoie)
docs/
  1-projet.md        but, fonctionnement, comment les skills se passent le travail
  2-skills.md        les 8 skills : entrée, sortie, fichiers, maturité
  3-figma.md         fichier Figma, pages, styles, pièges de l'outil
  4-regles-louis.md  ce que Louis veut et refuse, et où la règle complète est écrite
  5-ameliorer.md     comment modifier et tester, chantiers ouverts
  6-installation.md  installer, synchroniser, dépendances
  7-historique.md    les décisions, dans l'ordre, avec leur raison
skills/              les 8 skills, prêts à être copiés dans ~/.claude/skills
outils/
  synchroniser.py    copie entre ce dépôt et l'ordinateur
  verifier.py        contrôle des liens, des fiches et des secrets
```

## Utiliser un skill
Une fois les skills installés, il suffit de demander en français normal dans Claude Code : « fais-moi une landing pour un plombier », « trouve une idée d'illustration pour ce bénéfice », « refais cette image dans mon style ». Si la demande est vague, l'`aiguilleur` choisit.
