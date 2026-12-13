# La plateforme de références de Louis

Page « Références · Ruff » : https://claude.ai/artifact/QPvicNFNLJ5PifLVVc8m8S
(slug `bd75a81a-3236-4e33-b07b-b4ec6e91d027`, outils `claude-artifacts`).

Elle montre ce que Louis considère comme ses références :
- les **illustrations** : les 173 cases recadrées de sa Nappe (ids `figma-NN-NN`, images locales dans `banque-nappe/img/`) ;
- les **sections** : les 28 sections « bon pour ce projet » (voir `../../mise-en-page/references/banque-sections-projet.md`). Sur la plateforme, leur id est `sec-` + le nom de l'aperçu local : `apercus/banque-projet/calendly-ai-assistant-section.jpg` → `sec-calendly-ai-assistant-section`.
- les **heros** (13/12) : 12 heros de la sélection Figma de Louis, ids `hero-<nœud>`, rangés par famille (vidéo dans le navigateur, le fondamental, mi-illustration mi-démo, illustration pure), avec sa note ; images locales `../../mise-en-page/references/heros/img/`, règle : `../../mise-en-page/references/heros.md`.

Louis y voit, pour chaque image, combien de fois elle a servi et où, et il peut en **retirer** une d'un clic.

## Ce que ça change pour une IA

**Avant de choisir une référence de la plateforme**, lire les retirées :
`db_list` sur la collection `retires` (un document par image retirée, son id = l'id de l'image). Une image retirée ne sert plus, même si elle est encore dans les fichiers locaux. Ne jamais la remettre soi-même : c'est Louis qui décide, depuis la page.

On peut aussi lire `utilisations` pour savoir ce qui a déjà beaucoup servi, et préférer une autre image quand deux collent aussi bien (éviter que tous les projets se ressemblent).

**Quand une référence est vraiment retenue** (elle est citée dans les briefs livrés ou dans la section posée), noter une utilisation avec `db_write`, un document par image et par projet :

```
op: "set", path: "utilisations/<projet-court>-<id-image>"
data: { ref: "<id-image>", projet: "<Client · section ou titre>", skill: "<brief-illustration | mise-en-page | illustrateur>", date: "AAAA-MM-JJ" }
```

Le chemin fixe évite de compter deux fois la même image pour le même projet si on recommence. Pas d'utilisation pour une image seulement regardée ou écartée.

Si les outils `claude-artifacts` ne sont pas disponibles, travailler quand même avec les fichiers locaux et dire à Louis, en une ligne, que les utilisations n'ont pas été notées.

## Page « Règles · Ruff » (05/12/2026)
Toutes les règles des skills brief-illustration, illustrateur et mise-en-page, triées en 9 chapitres, chacune avec « à éviter / à faire » et un exemple : https://claude.ai/artifact/1hAvcbq3YtAnpzfM2Afohi (slug `059bddee-127b-4d23-a805-1c272bf4a9d1`). Deux formats : `index.html` (site qui défile) et `livre.html` (livre avec sommaire). Le contenu est dans `rules.js` ; source locale : le dossier `regles/` de la session du 05/12.
- Louis y laisse son avis par règle : collection `retours`, document = id de la règle (`R24`, `O13`…), données `{regle, avis: "ok" | "revoir", texte, date}`.
- Avant de modifier une règle, ou quand Louis dit « j'ai fait mes retours » : `db_list` sur `retours`. Un `ok` sur une règle « En attente » (O5, O13…) la fait passer dans `regles.md` ; un `revoir` avec texte se traite comme un retour normal (R10 : sur ce cas seulement).
- Quand une règle change dans `regles.md` ou `exemples.md`, mettre `rules.js` à jour et republier (publish_files, mode patch).
