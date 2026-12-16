# Animer une illustration (choix de Louis, quiz 3, 16/12/2026)

Louis a comparé 35 variantes. Ses choix sont des **réflexes de départ** : on s'en écarte quand l'image raconte autre chose, en sachant dire pourquoi. Ses réponses exactes : `../../mise-en-page/web/exemples/avis-louis/quiz3/` (`reponses-3.txt`, `quiz-3.html`).
Une variante « non choisie » n'est pas un refus : il a pris sa préférée et laissé les autres sans réponse.

## L'idée
- **On dessine l'image finale**, puis on dit quand et comment chaque chose arrive. Sans script, en capture ou avec les animations réduites, on voit l'image finale complète.
- **Le mouvement raconte le bénéfice.** *Quelle cause, quel effet ?* Un message arrive → le courant passe → l'état change. Si on retire le mouvement et que rien ne manque à l'histoire, il ne sert à rien.
- **Un seul fil d'événements.** L'œil suit une chose à la fois. Le cadre (grande carte, agenda, téléphone) est déjà là : la page s'occupe de le faire entrer.
- **Discret.** Le seul « non » du quiz est l'échange de taille de Sillage : une lettre L de 148 px qui jaillit, « trop voyant, gadget ». Tous ses « oui » sont des gestes ordinaires d'interface, à leur taille normale. Se demander : *est-ce que je verrais ce mouvement dans un vrai logiciel ?*

## Quel geste pour quel moment
| Moment | Son choix | Nuance |
|---|---|---|
| Quelque chose circule dans un lien | **Lueur qui glisse** (`segment`) ou **fil électrique** (`electrique`) | Les deux lui plaisent, « un poil plus lent » que la première version : c'est la vitesse par défaut, 1,9 s. La lueur pour un échange ordinaire ; l'électrique pour LA connexion importante, une par image |
| Rythme du courant | **Lent, avec des pauses** | 1,9 s de passage, 2 s de repos. Un courant sans pause attire l'œil sans rien dire |
| Le courant arrive sur un outil | **Un arc électrique autour de l'outil**, l'icône peut s'enfoncer un peu | C'est sa demande, aucune des quatre variantes n'y répondait : `il.arrivee`. L'arc est le sujet, l'enfoncement un détail |
| Plusieurs outils se rejoignent | **Tous ensemble, puis un seul courant** | Les bras partent en même temps ; le tronc part quand ils arrivent |
| Un état change | **Le nouveau tag apparaît** (`bascule`) | |
| Une liste arrive | **L'une après l'autre, par le bas** (`monte`) ou **par le côté** (`glisse`, dx −40) | Le bas par défaut ; le côté quand les lignes viennent de quelque part. « Du flou au net, d'un coup » : ça dépend, sans raison donnée ; notre lecture : pour un seul bloc, pas pour une liste |
| Un chiffre change | **Les nombres défilent**, sans réglette | Onglet Régler : « le slider n'est pas forcément nécessaire ». Pas d'objet en plus pour justifier le mouvement |
| Une réponse arrive | **Trois points, puis la réponse** | |
| Une décision | **Le curseur vient cliquer** | Le bouton s'enfonce au moment du clic, puis l'état change |
| Onglets d'étapes | **Un trait sous l'onglet** | `s.etapes(auto=6, barre='bas')` |
| L'histoire est finie | **Tout recommence** | Automatique : `il.boucle` vaut 4 s dès qu'il y a une histoire. `il.boucle = 0` pour ne jouer qu'une fois |

## Illustrations jugées (page Sillage)
- **Oui** : les outils qui se branchent, la réponse à Camille (bulles et trajet), la décision au curseur, l'onglet Brancher, la notification seule, le tas puis la rangée du soir.
- **Non** : l'échange (objet gonflé). **À reprendre** : le retour, dont l'animation ne lui va pas (une feuille qui se découvrait par un effet de rideau ; notre lecture : trop d'effet pour un document qui arrive) et dont le code-barres ressort trop ; le hero, « trop d'éléments en bas, ça fait brouillon ».
- Règles tirées pour le dessin : R58 et R59 de `../../brief-illustration/references/regles.md`.

## Les outils (`kit.py`)
```python
il.courant('M80 50H300', '#4FB4F2', t=.3)                                     # lueur qui glisse, câble 6175:443 ; chemin dessiné dans le sens du courant
il.courant('M80 50H300', '#26E891', 'electrique', t=.3, boucle=False)         # fil vert double brin qui tremble, 6175:444
#   autres : 'perle' point qui voyage · 'trace' trait qui se dessine et reste (pour tirer un câble)
il.arrivee(296, 26, 48, 48, 24, t=1.9, depuis='gauche')                       # l'arc électrique part du côté où arrive le courant ; x, y, l, h, rayon de l'outil
with il.temps('presse', t=1.95, centre=(320, 50)): il.rond('gmail', 296, 26, 48)
with il.temps('monte', t=.3 + i * .35): …                                     # une rangée de la liste ; tout ce qui est posé dans le bloc
#   fond · net · monte · glisse (dx, dy) · deplace (dx, dy, sans fondu) · pop · presse (un clic) · remplit (une barre) · sort · pulse
il.bascule(il.tag('En cours', 'gris-en-cours'), il.tag('Réglé'), t=1.8, cote='droite')   # FRAGMENT : un état devient un autre
il.defile(range(14, 31), taille=60, t=.8)                                     # FRAGMENT : les nombres défilent et s'arrêtent sur le dernier
il.points(x, y, t=.4, fin=1.6)                                                # les trois points, absents de l'image finale ; poser ensuite la réponse à t=1.7
```
- Dans du HTML libre, les attributs marchent aussi : `data-a="monte" data-t=".4" data-d=".6"`.
- Fusion : `il.courant(bras, t=.2, duree=1.4, repos=3)` pour chaque outil, puis le tronc `il.courant(tronc, t=1.4, duree=1.1, repos=3.3, epaisseur=2.5, longueur=60)`. **Durée + repos égaux** des deux côtés, sinon ils se décalent.
- Gestes de 0,4 à 0,8 s, pauses entre eux, histoire de 3 à 6 s. L'image finale reste lisible au moins 3 s avant de recommencer.
- `deplace` : l'objet est dessiné à son arrivée ; dx, dy disent d'où il vient.
- Une chose qui n'est là que pendant l'animation (`sort`, `pulse`) est absente de l'image finale : `il.temps` le fait seul ; en HTML libre, mettre `opacity:0` sur l'élément qui porte `data-a`.
- Les liens restent **sous** les cartes : appeler `courant` avant de poser les cartes.

## Vérifier
`il.film('film.png', (.1, .6, 1.2, 1.8, 2.6, 4))` : planche de **plusieurs instants**, en plus de `il.rendu()` (image finale) : rien ne se chevauche en route, l'ordre se comprend.
La scène joue quand elle entre à l'écran et s'arrête quand elle sort. `Anim.rejouer(element)` la relance.
Dans un bac à sable qui bloque Chrome (Codex), ces deux outils ne marchent pas : faire rendre les images par quelqu'un d'autre, puis corriger dessus.
