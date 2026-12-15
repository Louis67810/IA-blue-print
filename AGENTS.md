# À lire en premier (toute IA)

Ce dépôt contient les skills créatifs de Louis. Un skill = un dossier dans `skills/` avec un `SKILL.md`, ses références, ses banques d'images et ses outils. Louis parle français, écrit vite et dicte souvent : cherche l'intention, réponds en français simple.

## Deux façons d'arriver ici
**Tu dois produire quelque chose** (page, illustration, post…) : ouvre `skills/aiguilleur/SKILL.md`, puis `skills/aiguilleur/references/carte.md` pour trouver le skill dont l'entrée correspond à ce que Louis a déjà. Lis ensuite le `SKILL.md` choisi en entier, et seulement les références qu'il demande.

**Tu dois améliorer le système** : lis d'abord `docs/1-projet.md` et `docs/5-ameliorer.md`, puis selon le sujet :

| Sujet | Lire |
|---|---|
| Quel skill fait quoi, lequel modifier | `docs/2-skills.md` |
| Choix du skill, demandes floues | `skills/aiguilleur/` (`SKILL.md`, `references/carte.md`, `references/cas.md`) |
| Idées d'illustration faibles | `skills/brief-illustration/references/methode/`, puis `journal-des-retours.md` |
| Style, couleurs, interdits | `skills/brief-illustration/references/da.md` et `regles.md` |
| Dessin dans Figma | `skills/illustrateur/` (`references/banque.md`, `journal.md`) et `docs/3-figma.md` |
| Textes ou structure d'une page | `skills/mise-en-page/references/` (`contenu.md`, `layouts.md`, `grille-et-items.md`) |
| Louis colle des réponses de quiz | `skills/mise-en-page/web/exemples/avis-louis/LISEZ-MOI.md` |
| Animations des illustrations et des sections | `skills/illustrateur/web/ANIMATIONS.md` |
| Pourquoi une chose est faite ainsi | `docs/7-historique.md` |

## Ce qu'il ne faut pas casser
1. **Les skills comprennent, ils ne déroulent pas un protocole.** Louis a refusé une version en étapes fixes. Une correction devient un raisonnement ou un exemple, pas une étape obligatoire de plus. Les règles strictes restent réservées au fragile : style, vérité, Figma.
2. **Un retour ne vaut que pour les cas qui lui ressemblent.** Ne pas en faire une loi générale. Les chiffres sont des repères, sauf les mesures Figma.
3. **Rien d'inventé** : ni chiffre, ni client, ni avis, ni fonction, ni délai.
4. **Figma fait foi** sur la banque de composants. Louis la modifie ; `banque.md` n'en est qu'un relevé daté.
5. **Les skills se citent entre eux par chemins relatifs** (`../brief-illustration/…`). Ne renomme et ne déplace aucun dossier sans corriger les citations.
6. **Garde l'ancienne version** avant une réécriture de fond : `skills/<skill>/archives/<date>-<raison>/`. Une archive sert à comprendre, jamais de consigne.
7. **Ne publie rien et n'envoie rien** (commit, push, post) sans demande de Louis.

## Ce qui fait foi en cas de contradiction
Dans l'ordre :
1. la demande de Louis du moment ;
2. `regles.md`, puis `da.md`, pour le style ;
3. le `SKILL.md` du skill, puis ses références ;
4. `docs/` ;
5. les `archives/` et `sorties/`, qui ne sont que des exemples.

Dans un même fichier, la note datée la plus récente gagne. Si tu trouves une contradiction, signale-la.

## Après une modification
```
python outils/verifier.py
```
Puis teste avec une **conversation neuve** (voir `docs/5-ameliorer.md`). Une conversation déjà ouverte garde l'ancienne version des skills.

## Économiser la lecture
Le dépôt fait environ 190 Mo, surtout des images. N'ouvre pas tout : les planches et les index suffisent pour choisir. À ignorer sauf besoin précis : `archives/`, `sorties/`, `skills/illustration-systeme/pages/_brut/`, et les `.json` de `anatomie/` (faits pour des scripts).
