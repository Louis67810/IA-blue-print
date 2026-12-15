# 02-A carte · brief (v3, 15/12/2026)

**Emplacement** : hero, sous les boutons, 946 × 440, sans case ni fond (ombre libre). Famille 4, grande carte calme. Accent : bleu.
**Bénéfice** : les demandes des patients se règlent sans moi. **Projection** : « Je finis ma séance sans avoir décroché. »

## L'idée
Une heure d'agenda, de 10 h à 11 h. En haut, votre séance occupe toute l'heure, sans interruption. Dessous, dans la même heure, trois patients ont demandé quelque chose et chacun a déjà sa réponse.

- **Piège du mot-clé** : un agenda rempli, ou un téléphone qui sonne.
- **Contraste** : une seule longue bande tranquille en haut, trois demandes différentes réglées en bas, aux mêmes heures.
- **En 3 secondes** : « pendant qu'il soigne, ses patients ont eu leur réponse ».

## Référence
`hero-large-sans-relief.jpg` (carnet, seul « oui » de la série « Hero : la taille »). Aucune image de la Nappe n'a été cherchée : Louis a déjà validé cette structure pour cet emplacement.

| Dans l'image | Devient | On garde ? |
|---|---|---|
| Grande carte à plat, date et heures | idem, calée sur 946 px, date et heures sur une même ligne | oui |
| Bande sable « Vous êtes en séance » dans la carte | séance de Paul Girard, tag « Sans interruption » | oui, enrichie |
| Trois petites cartes avec visage et tag | trois demandes : visage, canal, ce que veut le patient, réponse | oui, plus lisibles |
| Nom « Rendo » seul | petit carré agenda + « Tient l'agenda » | oui, complété |
| Troisième demande « En appel » | réglée aussi | non : le bénéfice est « tout est réglé » |

## Construction, du fond vers l'avant
1. `feuille-double-contour` 946 × 392 ; l'ombre vit dans le reste de l'emplacement et au-delà.
2. Date (18 px), heures (15 px, gris), quatre traits fins fondus en bas. Une colonne = 20 minutes.
3. Ligne « Vous / En séance » : avatar 1, bande sable sur toute l'heure, « Séance de Paul Girard » (17 px), tag bleu.
4. Ligne « Rendo / Tient l'agenda » : petit carré blanc, icône bleue.
5. Trois cartes `rangee`, une par colonne : Claire Morel, appel, « Demande un bilan », **Mercredi, 10 h** · Hugo Blanc, message, « Déplace sa séance », **Vendredi, 16 h** · Léa Simon, appel, « Demande où se garer », **Répondu**.

Couleur : le bleu seulement (réponses, icônes) ; les visages restent en couleur. « Claire Morel, mercredi 10 h, bilan » est le rendez-vous posé dans 04-A.

## Écarté
| Idée ou élément | Décidé par |
|---|---|
| Bande « Vous êtes en séance » géante qui sort de la carte (v2) | R48, `hero-actuel.jpg` (« Trop gros »), `hero-80.jpg` |
| Trait noir de l'heure actuelle (v2) | R48, `hero-80.jpg` (« je ne veux jamais ») |
| Tuile à plaque orange avec des tags bleus (v2) | R55, R56, `couleurs-deux.jpg` |
| Semaine d'agenda, avec ou sans carte devant | `hero-interface-entiere.jpg`, `hero-interface-plus-carte.jpg` ; déjà le sujet de 04-A |
| Appel → Rendo → agenda, pastille au centre | `hero-schema-marque.jpg` (« pas assez d'éléments ») |
| Séance seule, ou demandes sans visages | `hero-une-seule-info.jpg`, `hero-sans-visages.jpg` |
| États en texte gris, ou un seul point de bleu | `tags-texte-simple.jpg`, `couleurs-bleu-seul.jpg` ; trois tags bleus : `tags-tous-bleus.jpg` (oui) |
| Barre de couleur sur la séance ou les cartes | R54 |
