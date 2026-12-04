# Améliorer le système

## Trouver le bon endroit
Partir du défaut visible et remonter à sa cause. Corriger là où il naît, une seule fois.

| Ce qu'on voit | Cause probable | Où corriger |
|---|---|---|
| mauvais skill, trop de questions, demande mal comprise | l'orientation | `aiguilleur/references/carte.md` (fiche) ou `cas.md` (exemple) |
| illustration jolie qui ne dit rien | l'idée | `brief-illustration/references/methode/` |
| idée bonne, style faux | la règle de style | `brief-illustration/references/da.md`, `regles.md` |
| brief bon, dessin raté | pièce manquante ou technique | `illustrateur/references/banque.md`, `illustrateur/journal.md` |
| page plate ou textes faibles | contenu ou structure | `mise-en-page/references/contenu.md`, `layouts.md` |
| mesure ou espacement faux | la grille | `mise-en-page/references/grille-et-items.md` |

## Intégrer un retour de Louis
1. Reformuler ce qui a été dit **et pourquoi**. Distinguer la règle générale de la correction de ce cas.
2. L'écrire avec sa nuance dans le fichier qui commande ce défaut, avec un exemple à éviter et un à faire.
3. L'ajouter au journal du skill (`journal-des-retours.md`, `journal.md` ou `retours/`).
4. Chercher ce que le retour contredit ailleurs et le corriger, sinon deux consignes se battent.

Ne pas transformer un retour en plafond chiffré : « 8 textes maximum » a déjà donné une illustration qui respectait le chiffre et restait trop chargée.

## Tester
- **Toujours une conversation neuve**, sans lui souffler la réponse ni lui montrer les résultats précédents.
- Une conversation par rôle. Louis utilise Sonnet 5.5 pour les textes, et Opus 5.5 pour la mise en page, les briefs et le dessin.
- Tester la demande corrigée **et** deux ou trois demandes qui marchaient déjà : une réécriture a déjà amélioré les demandes floues en abîmant le reste.
- Donner des phrases comme Louis les écrit : courtes, floues, avec des fautes.

Un jeu d'essai, avec ce qu'on attend :

| Demande | Attendu |
|---|---|
| « fais-moi une landing pour un logiciel de planning de chantier » | les textes d'abord, rien d'inventé, pas de section vide |
| « voilà ma copie, fais la section » | pas de plan de page ; une structure et l'idée de l'image |
| une image seule : « refais ça dans mon style » | directement `illustrateur`, même structure, aucun reste du style d'origine |
| une image et un texte | la structure de l'image, le sens du texte |
| un titre seul : « illustre ça » | passe par l'idée avant de dessiner |
| « mon hero fait vide » | regarde et diagnostique, sans lancer toute la chaîne |
| « un storyboard motion sans voix pour mon appli » | compose une méthode, pense aux transitions et au rythme |
| « un pitch deck » | ce que l'investisseur doit croire, puis des titres qui racontent |

Pour une illustration, la regarder en grand : comprise en 2 secondes ? Même main que la Section 1 ? Composition vraiment nouvelle ? Rien de coupé, d'étiré ou de pauvre ?

## Ajouter un skill
1. Le créer seulement si un type de contenu revient souvent et que l'aiguilleur s'en sort mal en composant.
2. Dossier `skills/<nom>/` avec un `SKILL.md` : en-tête `name` et `description` (la description décide quand il se déclenche), puis section « Entrées et sortie ».
3. Sa fiche dans `aiguilleur/references/carte.md`, et son nom dans la liste `SKILLS` de `outils/synchroniser.py`.
4. Réutiliser par lien `da.md`, `regles.md` et les banques plutôt que les recopier.

## Avant d'envoyer
```
python outils/verifier.py
```

## Chantiers ouverts
Constats faits en travaillant, au 04/12/2026. Ceux marqués **Louis décide** attendent son avis : ne pas trancher à sa place.

**Dessin**
- Dernières illustrations Délesto : sur C1, remettre jeudi avant vendredi ; sur D1, retirer les cartes empilées sous la notification, qui font croire qu'il y en a d'autres.
- Pièces à créer dans la banque Figma : papier à coin corné et document à bas déchiré en triangles (pas de ticket de caisse, R24), pastille d'état (« Payée »), boutons simples noir et blanc, coche, tuile d'icône vide, photo ronde seule.
- Curseur nommé : largeur fixe de 60 px, à passer en largeur automatique. L'étiquette est une pilule, alors que Louis avait demandé un rectangle de rayon 8.
- Style `DA/Pastel · bleu` (`#D6E0F5`) : accordé à l'ancien indigo, il jure avec le nouveau bleu. **Louis décide.**
- Dessiner depuis une image n'a jamais été essayé en vrai.

**Nouveau bleu**
- `illustration-systeme` (styles, moteur HTML, motifs, `grille.md`, `grammaire.md`, catalogue) parle encore en indigo `#3745F1`. Tout passer en bleu ciel, ou garder sa couleur à ce style ? **Louis décide.**
- `brief-illustration/references/observations-images.md`, les images de `references/da/` et les anciens briefs montrent aussi l'ancien bleu.

**Contradictions à nettoyer**
- `illustration-systeme/SKILL.md` garde une partie « RECOMPOSER les vraies illustrations », en clonant des pièces. Louis a refusé ce résultat le soir même : des copies modifiées. Suivre `illustrateur`.
- `da.md` décrit les grands objets symboliques en relief du site modèle (bouclier, nuage), alors que `regles.md` les interdit pour une nouvelle illustration depuis le 29/11. `regles.md` gagne.
- `mise-en-page` demande au moins 6 structures par page, ce qui pousse à remplir une petite page. **Louis décide.**

**Plus grand**
- Pas de skill pour la vidéo motion, le storyboard, les présentations et les affiches : l'aiguilleur compose. Le plan écrit marche, le dessin n'a pas été essayé.
- Idée de Louis : un noyau commun qui ne change pas, et un système par type de contenu. Aujourd'hui, ce noyau est réparti entre `aiguilleur` et `brief-illustration/references/`.
- Pas d'agent de contrôle final d'une page : seulement une liste dans `mise-en-page`.
- `illustration-systeme` mélange plusieurs époques. Le séparer en « textures » et « HTML » le rendrait plus clair.
