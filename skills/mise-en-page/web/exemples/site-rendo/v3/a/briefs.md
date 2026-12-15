# Briefs · bento 03, cases A et C (v3, 15/12/2026)
569 × 597, affiché à 0,67. Cases **ouvertes** : l'ombre est libre, l'objet reste dans la case. Idées de la v2 gardées ; la v3 corrige la couleur et les icônes.

## 03-A · Il répond à chaque appel (accent orange)
**Bénéfice** : aucun patient ne tombe sur le répondeur. **Le lecteur se projette** : « Le téléphone sonne pendant que je soigne, je n'ai pas à lâcher mon patient. »
**Idée** : l'appel de Julien, répondu pendant la séance, a déjà son créneau ; les demandes d'avant et d'après aussi.
**Pourquoi** : on voit des demandes finies, pas un téléphone qui sonne. Référence `figma-20-01` : carte du milieu large, deux voisines plus étroites et plus pâles.

| Élément, du fond vers l'avant | Pièce |
|---|---|
| « Message d'Inès » · Vendredi, 9 h ; « Appel de Marc » · Mercredi, 11 h | `.rangee` 421 × 100, petit carré blanc 44, tag gris coché |
| « Appel de Julien » · « Répondu pendant votre séance » | `feuille-double-contour` 501 × 233, petit carré blanc 60 |
| la voix, puis « Jeudi, 17 h » | onde orange sur fond pêche, tag gris coché agrandi |

**Écarté, et ce qui l'a décidé**
- Tag bleu du créneau : `couleurs-actuel` et `couleurs-deux` (non), R55.
- Tag orange de la banque (essayé) : il est ocre `#C8892A`, à côté de l'onde pêche cela fait deux oranges. Passer toute l'image en ocre (essayé aussi) s'éloigne de l'orange demandé. Retenu : `couleurs-orange-seul` (oui), créneau gris.
- Tuile en relief et ronds : `icones-relief-et-ronds`, R56. Petit carré blanc partout, icônes toutes du même orange, pour qu'un appel ait le même dessin dans les deux cartes (R55).
- Logo WhatsApp : `icones-logo-et-trait` (non). Le message a une icône au trait.
- Cartes vides en fondu en haut et en bas (v2) : retirées, elles ne disaient rien. Les images du quiz ne les ont pas ; les trois cartes ont un peu grandi pour prendre la place.
- Carte seule : `icones-carte-seule` (non, « trop vide, trop triste »).

## 03-C · Les rappels partent seuls (accent violet)
**Bénéfice** : les patients n'oublient plus leur séance. **Le lecteur se projette** : « Mon patient arrive à l'heure, il a eu son rappel la veille. »
**Idée** : la veille à 18 h, les rappels sont partis vers les patients du lendemain, et Paul a déjà confirmé.
**Pourquoi** : les visages montrent « chaque patient », le message montre « la veille ». Référence `figma-26-02` : trois visages reliés à une seule pièce.

| Élément, du fond vers l'avant | Pièce |
|---|---|
| lien des trois patients | un seul tracé arrondi `#CECBCA`, segment actif violet vers Paul, jointures |
| Claire, Paul (plus grand), Léa | `avatar` 2, 1 et 3, en couleur, prénom dessous |
| « Prévenue », « Confirmé », « Prévenue » | tags gris cochés, tag violet coché pour Paul |
| deux rappels derrière | `.rangee` pâles |
| « Cabinet des Lilas » · « Mardi, 18 h » · « Bonjour Paul, votre séance est demain à 10 h. » | `.carte` 481 × 158, petit carré blanc 56, cloche violette |

**Changé depuis la v2**
- Tuile → petit carré blanc (R56). Bleu et violet mêlés → un seul violet, `#9747FF`, celui du tag de la banque, à trois endroits : cloche, câble, « Confirmé » (R55).
- Prénoms ajoutés : on relie « Bonjour Paul » à son visage. Ils viennent de `tags-un-bleu` (oui).
- « 18 h 00 » → « Mardi, 18 h » : on lit que c'est la veille. Séance à 10 h, comme le même visage en 05-B.

**Écarté, et ce qui l'a décidé**
- Trois tags en couleur : permis (`tags-tous-bleus`), mais Paul est le seul à avoir confirmé (`tags-un-bleu`, oui aussi).
- Griser Claire et Léa : `visages-gris` (non), `visages-un-couleur` (seulement pour « sélectionné »).
- Surligner « demain à 10 h » : `surl-message-court` (non), R46.
- Téléphone avec la notification : composition de la v1.
