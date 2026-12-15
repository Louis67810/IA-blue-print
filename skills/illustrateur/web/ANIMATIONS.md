# Animer une illustration (début le 15/12/2026)

**Premiers essais.** Louis juge les variantes par quiz ; ses avis iront dans `../../brief-illustration/references/decisions/`. Tant qu'il n'a pas répondu, les choix ci-dessous sont des points de départ, pas des règles.

## L'idée
- **On dessine l'image finale**, puis on dit seulement quand et comment chaque chose arrive. Sans script, en capture ou avec les animations réduites, on voit l'image finale complète.
- **Le mouvement raconte le bénéfice.** Se demander : *quelle cause, quel effet ?* Un message arrive → le courant passe → l'état change. Si on retire le mouvement et que rien ne manque à l'histoire, il ne sert à rien.
- **Un seul fil d'événements** par image. L'œil suit une chose à la fois ; le reste est immobile. Le cadre (grande carte, agenda, téléphone) est déjà là : on ne le fait pas entrer, la page s'en charge.
- **Calme** : des gestes de 0,4 à 0,8 s, des pauses entre eux, une histoire de 3 à 5 s. Puis l'image finale reste **au moins 3 s** pour qu'on la lise.
- **La boucle** : `il.boucle = 4` rejoue tout après 4 s. À réserver aux images où le flux est le sujet ; sinon l'histoire joue une fois et seul le courant continue.

## Les outils (`kit.py`)
```python
il.courant('M80 50H300', '#4FB4F2', 'segment', t=.3, duree=1.4, repos=.8)    # chemin dessiné dans le sens du courant
#   'segment' lueur qui glisse (câble 6175:443) · 'electrique' fil vert double brin qui tremble (6175:444) · 'perle' point qui voyage · 'trace' trait qui se dessine et reste
il.contour(x, y, l, h, rayon, '#26E891', t=1.6, part=60)                      # le bord d'un objet s'allume quand le courant arrive
with il.temps('pop', t=1.2, centre=(300, 120)): il.carre('phone', 280, 100)   # tout ce qui est posé dans le bloc
#   fond · net (flou vers net) · monte · glisse (dx, dy) · deplace (dx, dy, sans fondu) · pop · presse (un clic) · remplit (une barre) · pulse (onde qui s'efface) · sort
il.bascule(il.tag('En cours', 'gris-en-cours'), il.tag('Réglé'), t=1.8)       # FRAGMENT : un état devient un autre (même place, le plus large des deux)
'<span data-frappe=".035" data-t=".5" style="white-space:pre">Bonjour</span>' # texte qui s'écrit
'<div data-voix data-t="0">…des <i> hautes…</div>'                            # les barres d'une voix qui parlent
```
- Dans du HTML libre, les attributs marchent aussi : `data-a="monte" data-t=".4" data-d=".6"`.
- `deplace` : l'objet est dessiné à son arrivée ; dx, dy disent d'où il vient. Laisser une place vide au départ.
- Une chose qui n'est là que pendant l'animation (`sort`, `pulse`) est absente de l'image finale : `il.temps` le fait seul ; en HTML libre, mettre `opacity:0` sur l'élément qui porte `data-a`.
- Les liens restent **sous** les cartes : appeler `courant` avant de poser les cartes.
- **L'électrique** est la pièce la plus forte : une connexion importante, une seule par image, avec le contour qui s'allume à l'arrivée.

## Vérifier
`il.film('film.png', (.1, .6, 1.2, 1.8, 2.6, 4))` : planche de **plusieurs instants**, à regarder en plus de `il.rendu()` : rien ne se chevauche en route, aucun texte sous un autre, l'ordre se comprend. `il.rendu()` montre l'image finale.
La scène joue quand elle entre à l'écran et s'arrête quand elle sort. `Anim.rejouer(element)` la relance.
