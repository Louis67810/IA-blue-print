# Brief d'illustration : 02-A téléphone, hero Rendo
**Copie** : « Votre agenda se tient pendant que vous soignez. »
**Format** : 946 × 440, large · **Case** : sans case, sur le décor du hero, sans fond (R51) · **Accent** : bleu

## L'idée
**Phrase-concept** : le praticien sort de séance à 11 h 02 et regarde son téléphone. Les quatre demandes arrivées pendant l'heure y sont déjà traitées.
- **Changement** : avant, il sort de séance et doit rappeler. Après, il lit et range son téléphone.
- **Piège du mot-clé (interdit)** : un agenda, ou une conversation avec une IA.
- **Contraste** : l'heure de chaque demande (10 h 12, 10 h 26…) tombe pendant la séance de 10 h ; chacune porte déjà son tag « fait ». Rien n'attend.
- **Test des 3 secondes** : « En regardant seulement l'image, on comprend que des patients ont appelé et que tout est déjà fait. »

## Référence
`illustrateur/references/banque/telephones-et-papier.jpg`, scène **6248:257** : imposée par l'emplacement et par R48.

| Dans la référence | On garde ? | Chez nous |
|---|---|---|
| Vrai iPhone centré, bas en fondu | oui | `il.iphone`, 302 px de large |
| Un emplacement pâle de chaque côté, plus bas | oui | mêmes emplacements, 302 px, vides ; 3 × 302 + 2 × 20 = 946 |
| Titre du mail et deux lignes | oui, même place | « Tout est réglé » / « Pendant votre séance de 10 h » |
| Ligne avec le visage de l'expéditeur | oui, répétée | 4 patients : visage, nom, demande et heure, tag |
| Barre d'icônes du mail | non : n'aide pas à comprendre | – |
| Pilule « Generating Reply… » | non : ici tout est fini | les tags bleus à coche disent l'état |

## Construction (du fond vers l'avant)
| Élément | Contenu | Place | Pièce |
|---|---|---|---|
| 2 emplacements pâles | vides | x 0 et 644, y 28 | `il.iphone(voisins=True, ecart=20)` |
| iPhone | 11:02 | x 322, y 0, 302 × 440, fondu de 90 px | 6251:386 |
| Titre | Tout est réglé | 20 px SemiBold, seul gras (R32) | Inter Tight |
| Sous-titre | Pendant votre séance de 10 h | 15 px, gris #707070 | Inter Tight |
| Ligne 1 | Claire · Appel, 10 h 12 · Posé | 70 px de haut | avatar 2, `tag-bleu-coche` |
| Ligne 2 | Hugo · SMS, 10 h 26 · Déplacé | idem | avatar 0, idem |
| Ligne 3 | Léa · Appel, 10 h 41 · Confirmé | idem | avatar 3, idem |
| Ligne 4 | Julien · Appel, 10 h 53 · Posé | entre dans le fondu | avatar 1, idem |

Noms en 16 px, demandes en 14 px, tags agrandis en entier (26 px de haut, R43).

## Écarté, et ce qui l'a décidé
| Piste | Décidé par |
|---|---|
| Une seule notification « Trois patients ont eu leur réponse » | `hero-telephone.jpg` : oui, mais Louis demande un vrai iPhone et des emplacements pâles ; `hero-une-seule-info.jpg` : non, « pas assez d'infos » |
| Une notification ou une carte qui déborde du téléphone (comme SMSVirtual) | R48 : rien de posé par-dessus ; `hero-80.jpg` et `hero-interface-plus-carte.jpg` |
| Une conversation entre Rendo et un patient | montre l'outil, pas le bénéfice ; `contenu.md` refuse la fausse conversation |
| L'agenda du jour dans le téléphone | déjà en 04-A et dans la version carte ; trop d'infos à cette largeur (`hero-interface-entiere.jpg`) |
| Remplir les téléphones voisins | deux écrans de plus feraient concurrence au titre (R48) |
| États en gris ou en simple texte | `tags-tous-bleus.jpg` : oui ; `tags-texte-simple.jpg` : « trop vide, trop triste » ; `couleurs-bleu-seul.jpg` : « manque de couleur » |
| Petits carrés blancs d'icône par ligne | le visage tient déjà cette place et dit plus (`hero-sans-visages.jpg`) |
| Pastille de marque, surlignage | R47 et R46 : sans elle l'image tient ; aucun long texte |
