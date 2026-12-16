# Historique des décisions

Pour savoir pourquoi les choses sont ainsi, et ne pas refaire une erreur déjà refusée. Dates de 2026.

| Date | Décision | Raison |
|---|---|---|
| 20/10 | Visuels LinkedIn produits dans Figma, plus en HTML | cloner les vrais composants donne le vrai style |
| 06/11 | Moteur d'illustration HTML (`illustration-systeme`) | séparer ce qui fait la qualité et le style |
| 10/11 | `posts-x`, d'après 14 posts mesurés | comprendre ce qui dépasse la moyenne d'un auteur |
| 14/11 | Textes, puis structure, puis illustrations ; plusieurs agents au lieu d'un seul | un agent unique donnait des pages plates |
| 14/11 | Refus des illustrations faites en clonant des pièces existantes | c'étaient des copies modifiées, pas des idées nouvelles |
| 14/11 | Illustrer le bénéfice, pas la fonction | les premiers briefs étaient trop « interface » |
| 15/11 | Banque de composants Figma et `illustrateur` | donner les matériaux du style sans donner les compositions |
| 16/11 | `mise-en-page` et ses quelque 55 structures avec pour et contre | varier les pages |
| 16/11 | `rendu-iso`, dérivé d'Anatomy | montrer le métier d'un client sur son site |
| 28/11 | Une conversation neuve par rôle | ne pas influencer un rôle avec le travail d'un autre |
| 28/11 | Méthode « du bénéfice au concept » dans les briefs | les illustrations montraient encore des mots-clés |
| 29/11 | Plus aucun objet symbolique ; une seule référence suivie de près ; penser à la largeur | résultats vagues ou tassés |
| 30/11 | Outils de textures (tuiles, lumière) sans étirement | chaque agent les redessinait, mal |
| 01/12 | 28 sections « bon pour ce projet », décrites par leur structure | partir des choix de Louis |
| 02/12 | Étapes séparables | une section dont la copie existe n'a pas besoin de toute la chaîne |
| 02/12 | `aiguilleur` réécrit sans protocole | la première version faisait passer toutes les demandes par les mêmes étapes |
| 03/12 | Une fiche entrée / sortie / quand / pas quand par skill ; `illustrateur` accepte une image | choisir un skill par ce qu'il accepte et rend, pas par sa place dans une chaîne |
| 03/12 | Bleu de marque `#3745F1` → `#4FB4F2`, relevé dans la banque Figma | modification de Louis |
| 03/12 | Six illustrations Délesto dessinées depuis les briefs | premier essai complet avec les nouveaux composants |
| 04/12 | Création de ce dépôt | qu'une autre IA puisse comprendre et améliorer l'ensemble |
| 04/12 | Retours de Louis sur Délesto : documents plutôt que tickets, pas de case dans une case, liens sous les ombres, bon téléphone selon le contexte, lumières pour les processus, plus de micro-couleurs | corrections faites par Louis dans Figma, écrites en R24 à R29 avec contre-exemples E36 à E41 |
| 08/12 | Sortie web en plus de Figma : banque de composants et banque de sections exportées de Figma, converties en HTML/SVG et vérifiées pixel par pixel contre le rendu Figma ; `illustrateur` et `mise-en-page` composent avec ces pièces (`kit.py`, `page.py`) | que l'agent fasse sur une page web ce qu'il fait dans Figma, au même niveau, sans redessiner les pièces à la main |
| 10/12 | La mise en page regarde la référence visuelle de chaque section (`web/sections/<code>.png` et la fiche), compare après construction et pose la référence verrouillée à côté ; première landing faite entièrement en web (Tacito), un agent par rôle | l'agent avait le code du layout mais rien ne l'obligeait à voir la section ; vérifier que la chaîne tient au même niveau sur le web |
| 12/12 | Système web refait d'après Figma et le site Botwise : nav (soulignée ou pastille), fenêtre de navigateur `site.Fenetre`, boutons, rails, bandes | une page web générée devait sortir aussi propre que le site de base |
| 13/12 | Hero choisi d'après ce que la page sert à faire (5 familles, `mise-en-page/references/heros.md`, catégorie Heros sur « Références · Ruff ») ; règles fixes du hero web (textures générées par le script, un seul trait plein, 87 px sous la nav, pas de pointillés, vrai logo) ; composants `site.Reservation` et `s.article` (article de blog SEO) ; exemples complets dans `mise-en-page/web/exemples/` | Louis : « pas des trucs aléatoires » dans le hero, et des pages qui ne se trompent plus sur les traits |
| 14/12 | Premier site complet généré par les agents seuls (Rendo) : un agent copy + mise en page, trois illustrateurs en parallèle, puis assemblage ; exemple dans `mise-en-page/web/exemples/site-rendo/` | vérifier que toute la chaîne tient sur une landing entière |
| 15/12 | Deux quiz d'images oui / non / ça dépend remplis par Louis ; carnet de décisions dans `brief-illustration/references/decisions/`, règles R46 à R57, Rendo refait (v3) | montrer des cas et demander pourquoi transcrit mieux son goût que des consignes |
| 15/12 | Débuts d'animation : `illustrateur/web/ANIMATIONS.md`, onglets qui avancent seuls, landing Sillage et quiz 3 | donner vie aux illustrations en partant de la connexion verte de la banque ; choix de Louis attendus |
| 16/12 | Quiz 3 intégré : `illustrateur/web/ANIMATIONS.md` réécrit, arc électrique `il.arrivee`, courants plus lents, boucle par défaut, règles R58 et R59 ; Sillage corrigée ; landing Palier par quatre agents Astra 6.3 (Codex) à la suite | les animations suivent ses choix, et la chaîne marche aussi avec une autre IA |
