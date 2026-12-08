# Nodal · corrections v3 (08/12), d'après les retours de Louis

> À copier dans `~/.claude/skills/mise-en-page/sorties/agents-ia/corrections-v3-08-12.md` (la session qui l'a écrit ne pouvait pas écrire dans `~/.claude`). La capture finale y est déjà : `page-v3-08-12.jpg` (export Figwright).

Page Figma : « Test · landing Nodal v3 (08/12) » (6304:285), frame **6304:286**.
C'est une copie de la v2 (6296:698, page 6296:697), qui n'a pas été touchée.
Rien n'a été supprimé : tout ce qui part est **masqué**.

## 1. Violet / indigo → bleu ciel #4FB4F2
Méthode : relevé de l'arbre entier (get_node), puis remplacement de chaque peinture indigo ou bleu inventé par #4FB4F2, opacité gardée. Pour la nav, la FAQ, la bannière et le pied de page, les pièces de la v2 ont **la même structure** que les fiches R1, R7, L61 et R9 : seule la couleur différait (vérifié : le lien actif de R9 6182:879 est #4FB4F2, et la bannière L61 6182:9335 a les mêmes calques). On les a donc repeintes au lieu de les recloner.

| Où | Nœuds |
|---|---|
| Navigation : logo, lien « Produit », soulignement actif | 6304:295, 6304:305, 6304:299 |
| Surtitres de section (03, 06, 07, 08, 09) | 6304:512, 6304:998, 6304:1123, 6304:1235, 6304:1263 (+ 6304:1003, caché) |
| Onglet actif de 03 (fond à 5 %) | 6304:545 |
| Chevrons de la FAQ | 6304:1269, 1273, 1276, 1279, 1282, 1285, 1288 |
| Bannière 05 (#303CE2 → #4FB4F2) | 6304:967 |
| Pied de page : logo, lien actif | 6304:3995, 6304:4032 |
| Icônes des surtitres de cartes de 04 (instances 6110:652, dégradé indigo) | I6304:744/745/746/748;6110:652 (+ 1045, 1049 dans 06-A) |
| Bleu #4F8BF5 des illustrations : curseur texte et segment actif de 03-A, « Déposer ici » de 04-C, segment actif de 07-A, barre S50 de 08-A | 6304:687, 689, 890, 891, 1133, 1232 |
| Tuiles du hero (#4F5CF2 + grain) | anciennes masquées (6304:313, 6304:342) ; tuiles bleu ciel de R2 clonées depuis 6201:1899 / 6201:1928 → **6305:4139**, **6305:4168**, aux mêmes places |
| Calques déjà cachés, repeints aussi (pour que la recherche ne trouve plus rien) | anciennes tuiles 6304:317→365, 6304:3927/3931/3939/3943, anciennes icônes 6304:757-760, 1011-1025, 1100-1102, logotype 6304:4050, lueur 6304:3982 |

Recherche finale : aucune trace de #3745F1, #3746F1, #303CE2, #828CF7, #4F8BF5, #4F5CF2 ou #2F80ED dans la frame, même dans les calques cachés.
Restent volontairement : l'ombre « carte flottante » du template (un anneau #0147FF à 4 %, invisible) sur 6304:418, 690, 871, 1031, 1032, 1198 ; le dégradé #53B6F2 du câble actif de 04-B v5 (6304:814, travail de Louis) ; les icônes violettes posées en tuile (DA/Pastel violet, comme le calendrier de Louis dans 04-B v5).

## 2. Hero : plus de fenêtre de navigateur
- Masqués : la fenêtre « Fenêtre de site (6075:389) » **6304:390** et le texte d'onglet « Nodal » **6304:507**.
- L'illustration 02-A (**6304:416**) remonte de 100 px (y 525 → 425) : la liste « Devis sans réponse » commence 60 px sous les boutons, centrée au même x. Le trait de fin du hero (6304:415) remonte aussi de 100 px.
- Toutes les sections suivantes, ainsi que les bandes et les jointures posées au niveau de la page, remontent de 100 px. La frame passe de 9387 à 9084 px de haut (avec le pied de page raccourci, voir §6).

## 3. Bandes hachurées
- Masquées : les 8 bandes posées entre les sections, au niveau de la page : 6304:722, 4054, 4058, 4062, 4066, 4070, 4074, 4078.
- Gardées : celles qui sont **dans** les sections et que les fiches montrent : bas de la section 03 (L20, 6304:715) et haut / bas de la grille 04 (L10). R7, R8, R9 et L61 n'en ont pas, donc plus rien n'est collé à la bannière ni au pied de page.

## 4. Icônes → Heroicons outline (trait 1,5)
Dans chaque cadre d'icône : anciens vecteurs masqués, Heroicon importée à la même taille (calques nommés « heroicon · <nom> »).

| Où | Ancienne | Heroicon | Couleur |
|---|---|---|---|
| Onglets 03 (6304:546, 553, 560, 572 ; Phosphor) | link, video-camera, robot, shooting-star | pencil-square, clipboard-document-list, cpu-chip, document-chart-bar | actif #4FB4F2, autres #707070 |
| 02-A, devis (6304:423, 437, 451, 465, 479, 493) | Lucide file | document-text | #333333 (pastilles plates) |
| 04-A, tuiles (6304:749, 753, 756, 761) | Lucide | receipt-percent, magnifying-glass, chat-bubble-left-right, calendar-days | vert #2E9E5B, violet #7B5BD6, **#4FB4F2** (au lieu de #2F80ED), orange #E8833A |
| 04-C, blocs et panneau (6304:832, 838, 847, 853, 858, 864, 878, 883, 894) | Lucide mail, scan, send, folder, bell, doc, zap, scan, file-plus | envelope, viewfinder-circle, paper-airplane, folder, bell, document-text, bolt, viewfinder-circle, document-plus | gris #707070 |
| 06, liste d'avantages (groupes 6304:1009, 1015, 1021, 1098 masqués) | dessins indigo | clipboard-document-list, pause-circle, check-badge, bell-alert → 6305:4267/4269/4271/4273 | #4FB4F2 |
| 07-A, ronds d'outils (6304:1135 → 1182) | Lucide | chat-bubble-left-right, calendar-days, table-cells, user-group, calculator, document-text, phone, building-library, lifebuoy | la couleur de chaque rond est gardée |
| 08-A, coches (6304:1201, 1206, 1211) | Lucide check | check-circle | #707070 |

Non touchés : 04-B v5 et 04-D v5 (versions de Louis), 06-A v5, le rond qui tourne du tag gris de 03-A (pièce de la banque), les chevrons des boutons et de la FAQ (pièces des fiches), les petites icônes des surtitres de cartes de 04 (composant de la fiche L10, maintenant en #4FB4F2).

## 5. Tags inventés
- Masquées : les pilules de la section 08 « Heures gagnées » 6304:1244, « Tâches bouclées » 6304:1246, « Agents actifs » 6304:1248. La rangée de chiffres reste.
- Ailleurs : rien d'autre. Le badge du hero vient de R2 ; les pilules de rôle de 04-A font partie de l'illustration ; la rangée de garanties de la section 10 était déjà masquée.

## 6. Pied de page (contre R9)
- Masqués : le logotype géant « Nodal » 6304:4050, la lueur indigo 6304:3981, les blocs de pixels 6304:4040/4042/4044/4046/4048.
- Masqués aussi : la pastille et les phrases de statut « Tous les services fonctionnent » / « Hébergement à confirmer » (6304:4000, 4003, 4004) et le lien « Statut » (6304:4024), que le client n'a pas donnés. « Clients » et le doublon « Tarifs » étaient déjà masqués.
- Logo et lien actif en #4FB4F2. La page s'arrête 53 px sous la bande légale, comme R9. Le cadre du pied de page n'est pas redimensionné (ses calques sont en contrainte « Scale » et s'écrasent) : c'est la frame de page qui le coupe.

## À savoir
- Dans le pied de page, il reste un trou là où « Clients » est masqué (colonne Entreprise), comme en v2.
- La section 08 garde un peu d'air entre le texte et les chiffres, à la place des pilules.
- Rien n'a été commité.
