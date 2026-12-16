"""Composer une illustration web avec la banque de pièces (l'équivalent de create_instance / clone_node dans Figma).

    import sys; sys.path.insert(0, r'<chemin>/illustrateur/web'); import kit
    il = kit.Illu(569, 597)                                  # cadre à la taille de l'emplacement (fond transparent par défaut)
    il.piece('cadre-double', 40, 60, taille=(380, 420))      # coordonnées et tailles en px Figma, coin haut gauche
    il.piece('tag-bleu-coche', 300, 120, textes={'Paid': 'Payée'})       # textes : ancien texte -> nouveau (ou nom du calque)
    il.piece('curseur-nomme', 330, 140, textes={'Hugo': 'Julie'}, styles={'Étiquette': 'background:#DA7D36'})
    il.document(60, 40, 220, 270)                           # devis / facture : papier à la taille, pliure toujours à sa taille
    il.liaison(283, 122, 52)                                # connexion droite : trait sable + segment bleu en dégradé, jointures
    il.icone('envelope', 52, 80, 16, '#333333')            # Heroicons outline, trait 1,5
    il.html('<div class="p carte" style="left:60px;top:90px;width:300px;height:180px"></div>')  # matière libre (kit.css)
    il.texte('Facture n° 2025-118', 80, 110, role='titre-ligne')
    il.ecrire('sortie/illu.html')            # page autonome (images et polices intégrées)
    il.rendu('sortie/illu.png')              # capture Chrome x2, pour comparer à la référence

Ordre des couches = ordre des appels (le premier appel est tout au fond), comme dans Figma.
"""
import base64, contextlib, itertools, html as H, json, os, re, subprocess, tempfile, mimetypes

ICI = os.path.dirname(os.path.abspath(__file__))
PIECES = {p['slug']: p for p in json.load(open(os.path.join(ICI, 'pieces.json'), encoding='utf8'))}
_IF = os.path.join(ICI, 'illustrations.json')
ILLUSTRATIONS = {d['slug']: d for d in json.load(open(_IF, encoding='utf8'))} if os.path.exists(_IF) else {}
HERO = os.path.join(os.path.dirname(ICI), 'references', 'heroicons', 'outline')
CHROMES = [r'C:\Program Files\Google\Chrome\Application\chrome.exe', r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
           r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
           '/usr/bin/google-chrome', '/usr/bin/chromium']

def liste(famille=None):
    """Les pièces disponibles (slug, nom, taille). famille : 'tag', 'lien', 'objet', 'contenant'…"""
    return [(p['slug'], p['nom'], p['largeur'], p['hauteur']) for p in PIECES.values() if not famille or p['famille'] == famille]

def _insecables(t):
    """« 9 h 30 », « 12 € », « mardi 15 » et la ponctuation française ne se coupent pas en bout de ligne."""
    t = re.sub(r'(\d) h (\d\d)', '\\1\u00a0h\u00a0\\2', t)
    t = re.sub(r'(\d) (h|€|%|min)\b', '\\1\u00a0\\2', t)
    t = re.sub(r'\b(lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche) (\d)', '\\1\u00a0\\2', t)
    return re.sub(r' ([?!:;»])', '\u00a0\\1', t).replace('« ', '«\u00a0')

_UID = itertools.count(1)

def _tmp():
    """Dossier des pages de rendu. KIT_TMP : un dossier à soi, utile dans un bac à sable (Codex) qui n'écrit pas dans le Temp de Windows."""
    d = os.environ.get('KIT_TMP')
    if not d: return tempfile.mkdtemp()
    d = os.path.join(os.path.abspath(d), f'{os.getpid()}-{next(_UID)}'); os.makedirs(d, exist_ok=True); return d

def logos():
    """Les logos d'outils connus utilisables dans il.tuile et il.rond."""
    return sorted(f[:-4] for f in os.listdir(os.path.join(ICI, 'pieces', 'logos')) if f.endswith('.png'))

def illustrations():
    """Les illustrations finies de la banque (Section 1…) : (slug, titre, taille, écart Figma %)."""
    return [(d['slug'], d['titre'], d['largeur'], d['hauteur'], d['ecart_figma_pct']) for d in ILLUSTRATIONS.values()]

def blocs(slug, niveau=None):
    """Les blocs d'une illustration qu'on peut reprendre seuls : (id Figma, nom, x, y, largeur, hauteur, textes)."""
    return [(b['figma'], b['nom'], b['x'], b['y'], b['largeur'], b['hauteur'], b['textes'])
            for b in ILLUSTRATIONS[slug]['blocs'] if niveau is None or b['niveau'] <= niveau]

def _element(frag, cle):
    """Le HTML complet du premier <div> dont data-figma ou data-nom vaut cle (balises équilibrées)."""
    m = re.search(r'<div[^>]*?data-(?:figma|nom)="' + re.escape(H.escape(cle, quote=True)) + r'"', frag)
    if not m: return None
    i, prof = m.start(), 0
    for t in re.finditer(r'<div\b|</div>', frag[i:]):
        prof += 1 if t.group(0) == '<div' else -1
        if prof == 0: return frag[i:i + t.end()]
    return None

def _attr(s, cle, val):
    return s.replace('style="', f'style="{val};', 1) if cle == 'style' else s


class Illu:
    def __init__(self, largeur, hauteur, fond=None, nom='Illustration', fermee=False):
        """fermee=True : case colorée ou encadrée, objets et ombres s'arrêtent au bord (R51)."""
        self.w, self.h, self.fond, self.nom, self.fermee = largeur, hauteur, fond, nom, fermee
        self.calques = []
        self.n = 0
        self.boucle = None   # secondes d'attente avant de rejouer la scène animée ; None = 4 s s'il y a une histoire (choix de Louis) ; 0 = une seule fois

    # -- animations (anim.js, voir ANIMATIONS.md) : on dessine l'état final, on dit seulement quand et comment il arrive ----
    _fige = False

    def _uid(self):
        """Identifiant propre à cette illustration : plusieurs dans une page ne se mélangent pas leurs ombres et filtres."""
        if not hasattr(self, '_u'): self._u = next(_UID)
        return self._u

    def _attente(self):
        if self.boucle is not None: return self.boucle
        return 4 if re.search(r'data-a=|class="bascule|data-frappe|data-boucle=0', '\n'.join(self.calques)) else 0

    def anime(self):
        return bool(re.search(r'data-a=|class="courant|class="bascule|data-frappe|data-voix', '\n'.join(self.calques)))

    @contextlib.contextmanager
    def temps(self, effet, t=0, d=None, centre=None, **kw):
        """Tout ce qui est posé dans le bloc arrive avec cet effet, à t secondes :
            with il.temps('pop', t=.8, centre=(284, 120)): il.carre('phone', 264, 100)
        effets : fond, monte, glisse (dx, dy), deplace (dx, dy, sans fondu), pop, net, presse, remplit, pulse, sort.
        centre : point d'où part l'agrandissement (pop, presse, pulse, remplit), en px de l'illustration."""
        avant, self.calques = self.calques, []
        try: yield self
        finally:
            o = f'transform-origin:{centre[0]}px {centre[1]}px;' if centre else ''
            if effet in ('sort', 'pulse'): o += 'opacity:0'      # absent de l'image finale
            p = ''.join(f' data-{k}="{v}"' for k, v in kw.items()) + (f' data-d="{d}"' if d is not None else '')
            self.calques = avant + [f'<div class="p temps" data-a="{effet}" data-t="{t}"{p} style="{o}">' + ''.join(self.calques) + '</div>']

    def courant(self, chemin, couleur='#4FB4F2', sorte='segment', t=0, duree=1.9, repos=2, boucle=True, base='#CECBCA', epaisseur=1.5, retour=False, longueur=26):
        """Un lien où quelque chose passe. chemin = attribut d d'un <path>, dessiné dans le sens du courant.
        sorte : 'segment' (lueur qui glisse, le câble de la banque 6175:443), 'electrique' (le fil vert 6175:444 : double brin qui tremble),
                'perle' (un point qui voyage), 'trace' (le trait se dessine une fois et reste), 'arc' (le même, électrique : voir il.arrivee).
        base : couleur du fil au repos, None pour aucun. boucle=False : un seul passage."""
        self.n += 1; i = f'courant-{self.n}-{self._uid()}'
        fil = f'<path d="{chemin}" fill="none" stroke="{base}"/>' if base else ''
        def brin(l, op, w, col, bout='butt'):
            return (f'<path data-l="{l}" pathLength="100" d="{chemin}" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="{w}" stroke-linecap="{bout}" '
                    f'stroke-dasharray="{l} 900" stroke-dashoffset="{l / 2 - 50:g}"/>')
        L = longueur; deg = [(L, .18), (L * .72, .3), (L * .46, .5), (L * .22, 1)]; fi = ''; at = ''
        if sorte == 'trace': tr = brin(100, 1, epaisseur, couleur)
        elif sorte == 'perle': tr = brin(.01, .22, 12, couleur, 'round') + brin(.01, 1, 6, couleur, 'round')
        elif sorte in ('electrique', 'arc'):
            fi = (f'<filter id="{i}" filterUnits="userSpaceOnUse" x="-10" y="-10" width="{self.w + 20}" height="{self.h + 20}" color-interpolation-filters="sRGB">'
                  '<feTurbulence type="fractalNoise" baseFrequency=".32" numOctaves="2" seed="7" result="b"/><feDisplacementMap in="SourceGraphic" in2="b" scale="5" xChannelSelector="R" yChannelSelector="G"/></filter>')
            at = f' filter="url(#{i})"'
            tr = ''.join(brin(l * 1.5, o, epaisseur + .3, couleur) for l, o in deg) + f'<g transform="translate(2.5 2)">' + ''.join(brin(l * 1.2, o, 1.2, '#FFFFFF') for l, o in deg) + '</g>'
            if sorte == 'arc': tr = brin(100, .35, epaisseur + 2.4, couleur) + brin(100, 1, epaisseur, couleur) + f'<g transform="translate(1.5 1)">{brin(100, .9, 1, "#FFFFFF")}</g>'
        else: tr = ''.join(brin(l, o, epaisseur, couleur) for l, o in deg)
        self.calques.append(f'<svg class="p" data-calque="Courant" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" style="left:0;top:0;overflow:visible;pointer-events:none"><defs>{fi}</defs>{fil}'
                            f'<g class="courant" data-sorte="{sorte}" data-t="{t}" data-duree="{duree}" data-repos="{repos}"{"" if boucle else " data-boucle=0"}{" data-retour=1" if retour else ""}{at}>{tr}</g></svg>')
        return self

    def contour(self, x, y, l, h, rayon, couleur='#26E891', t=0, duree=.9, part=100, epaisseur=2, sorte='trace'):
        """Le contour d'un objet s'allume quand le courant arrive (l'arc vert de la tuile Gmail 6110:771). part : % du tour. Part du haut, au milieu."""
        r = min(rayon, l / 2, h / 2)
        d = (f'M{x + l / 2} {y}H{x + l - r}A{r} {r} 0 0 1 {x + l} {y + r}V{y + h - r}A{r} {r} 0 0 1 {x + l - r} {y + h}H{x + r}A{r} {r} 0 0 1 {x} {y + h - r}V{y + r}A{r} {r} 0 0 1 {x + r} {y}H{x + l / 2}')
        if part < 100:   # arc : pathLength plus long que la part dessinée
            self.courant(d, couleur, 'trace', t, duree, boucle=False, base=None, epaisseur=epaisseur)
            self.calques[-1] = self.calques[-1].replace('pathLength="100"', f'pathLength="{10000 / part:.1f}"'); return self
        return self.courant(d, couleur, sorte, t, duree, boucle=sorte != 'trace', base=None, epaisseur=epaisseur)

    def arrivee(self, x, y, l, h, rayon, couleur='#26E891', t=0, depuis='gauche', part=62, ecart=5, reste=True):
        """Le courant arrive sur un outil : un arc électrique part du côté touché et court le long du contour, des deux côtés (demande de Louis, 16/12).
        x, y, l, h, rayon : l'outil. depuis : 'gauche', 'droite', 'haut' ou 'bas'. part : % du tour. reste : un arc fin et calme demeure ensuite."""
        x, y, l, h = x - ecart, y - ecart, l + 2 * ecart, h + 2 * ecart; r = min(rayon + ecart, l / 2, h / 2)
        mil = [(x + l / 2, y), (x + l, y + h / 2), (x + l / 2, y + h), (x, y + h / 2)]
        coin = [((x + l - r, y), (x + l, y + r)), ((x + l, y + h - r), (x + l - r, y + h)), ((x + r, y + h), (x, y + h - r)), ((x, y + r), (x + r, y))]
        k = ('haut', 'droite', 'bas', 'gauche').index(depuis); P = lambda p: f'{p[0]:g} {p[1]:g}'; chemins = []
        for sens in (1, 0):
            d = 'M' + P(mil[k])
            for i in range(4):
                a, b = coin[(k + i) % 4] if sens else coin[(k - 1 - i) % 4][::-1]
                d += f'L{P(a)}A{r:g} {r:g} 0 0 {sens} {P(b)}L{P(mil[(k + i + 1) % 4 if sens else (k - 1 - i) % 4])}'
            chemins.append(d)
        def pose(sorte, duree, ep):
            for d in chemins:
                self.courant(d, couleur, sorte, t, duree, boucle=False, base=None, epaisseur=ep)
                self.calques[-1] = self.calques[-1].replace('pathLength="100"', f'pathLength="{20000 / part:.1f}"')
        if reste: pose('trace', .7, 1.6)
        with self.temps('sort', t=t + 1.5, d=.6, dy=0): pose('arc', .7, 2)
        return self

    @staticmethod
    def defile(valeurs, taille=60, t=.8, d=1.4, couleur='#1A1A1A'):
        """Fragment : les nombres défilent et s'arrêtent sur le dernier. Se pose dans un il.html."""
        v = [str(x) for x in valeurs]; h = round(taille * 1.2); f = 'linear-gradient(transparent 4%,#000 22%,#000 78%,transparent 96%)'
        return (f'<span role="img" aria-label="{v[-1]}" style="position:relative;display:inline-block;overflow:hidden;height:{h}px;vertical-align:bottom;font-size:{taille}px;line-height:{h}px;font-weight:600;letter-spacing:-.03em;'
                f'font-variant-numeric:tabular-nums;color:{couleur};-webkit-mask-image:{f};mask-image:{f}"><span aria-hidden="true" style="visibility:hidden">{max(v, key=len)}</span>'
                f'<span aria-hidden="true" data-a="deplace" data-dy="{h * (len(v) - 1)}" data-t="{t}" data-d="{d}" style="position:absolute;right:0;top:{-h * (len(v) - 1)}px;text-align:right">'
                + ''.join(f'<span style="display:block;height:{h}px">{x}</span>' for x in v) + '</span></span>')

    def points(self, x, y, t=.4, fin=1.6, echelle=1, style=''):
        """Les trois points d'une réponse qui s'écrit. Là seulement pendant l'animation, entre t et fin."""
        e = echelle; i = f'<i style="width:{7 * e:g}px;height:{7 * e:g}px;border-radius:50%;background:#A9A29B"></i>'
        with self.temps('sort', t=fin, d=.2, dy=0):
            self.html(f'<div class="p" data-calque="Écriture" data-a="fond" data-t="{t}" data-d=".3" style="left:{x}px;top:{y}px;height:{44 * e:g}px;padding:0 {16 * e:g}px;border-radius:{18 * e:g}px;background:#fff;box-shadow:var(--ombre-rangee);display:flex;gap:{5 * e:g}px;align-items:center;{style}">{i * 3}</div>')
        return self

    def film(self, png, instants=(.1, .6, 1.2, 1.8, 2.6, 4), fond_page='#F7F5F3', marge=40, colonnes=2):
        """Planche de plusieurs instants de l'animation (en secondes), pour vérifier ce qui se passe en route."""
        import io
        from PIL import Image
        from playwright.sync_api import sync_playwright
        f = os.path.join(_tmp(), 'film.html'); b, self.boucle = self.boucle, 0
        open(f, 'w', encoding='utf8').write(self.page(False, fond_page=fond_page, marge=marge)); self.boucle = b
        L, H_ = int(self.w + 2 * marge), int(self.h + 2 * marge); n = len(instants); lig = -(-n // colonnes)
        o = Image.new('RGB', (colonnes * L, lig * H_), '#FFFFFF')
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='chrome'); pg = nav.new_page(viewport={'width': L, 'height': H_})
            pg.on('pageerror', lambda e: print('erreur :', e)); pg.goto('file:///' + f.replace(os.sep, '/')); pg.wait_for_timeout(300)
            for k, t in enumerate(instants):   # on fige la scène à l'instant voulu
                pg.evaluate("t => { for (const s of Anim.scenes.values()) { s.arreter(); s.A.forEach(a => a.currentTime = t * 1000); } }", t)
                pg.wait_for_timeout(60); o.paste(Image.open(io.BytesIO(pg.screenshot())), (k % colonnes * L, k // colonnes * H_))
            nav.close()
        o.save(png); return png

    @staticmethod
    def bascule(avant, apres, t=1, cote='gauche'):
        """Fragment : un état remplacé par un autre au temps t (tag gris « En cours » puis bleu « Réglé »). Sans script : le deuxième.
        cote='droite' : calé à droite (un tag en bout de rangée), 'centre' : dans un bouton."""
        al = {'gauche': '', 'centre': ' style="justify-items:center"', 'droite': ' style="justify-items:end"'}[cote]
        return f'<span class="bascule" data-t="{t}"{al}><span aria-hidden="true">{avant}</span><span>{apres}</span></span>'

    # -- pièces de la banque ------------------------------------------------------------------
    def piece(self, slug, x, y, taille=None, echelle=None, textes=None, styles=None, masquer=None, opacite=None, nom=None, rotation=None):
        """Pose une pièce de la banque en (x, y) (coin haut gauche du calque Figma, sans ses ombres).
        taille=(l, h) ou echelle=k : agrandit toute la pièce (comme redimensionner l'instance, ombres comprises).
        textes={'ancien texte' ou 'nom du calque': 'nouveau texte'} ; styles={'nom du calque' ou id: 'css'} ;
        masquer=['nom du calque' ou id, …]."""
        if slug not in PIECES:
            raise KeyError(f'pièce inconnue : {slug}. Voir kit.liste().')
        p = PIECES[slug]
        frag = open(os.path.join(ICI, 'pieces', slug + '.html'), encoding='utf8').read()
        for avant, apres in (textes or {}).items():
            frag, k = self._remplace_texte(frag, avant, apres)
            if not k:
                raise KeyError(f'{slug} : aucun texte ni calque « {avant} ». Textes : {[t["texte"] for t in p["textes"]]}')
        if textes and '--hug:1' in frag:   # tag, bouton, pilule : la pièce suit la longueur du nouveau texte
            frag = re.sub(r'width:[\d.]+px;(height:[\d.]+px);--hug:1', r'width:max-content;\1', frag)
        for cle, css in (styles or {}).items():
            frag = self._style(frag, cle, css, slug)
        for cle in (masquer or []):
            frag = self._style(frag, cle, 'display:none', slug)
        if p.get('etirable') is False and ((taille and (abs(taille[0] - p['largeur']) > .5 or abs(taille[1] - p['hauteur']) > .5))
                                           or (echelle and echelle > 1)):
            # une pliure agrandie ou étirée grossit et se déforme : effet non voulu (Louis, 12/12)
            raise ValueError(f'{slug} ne s\'agrandit et ne s\'étire jamais (la pliure se déformerait). '
                             'Pour un document d\'une autre taille : il.document(x, y, largeur, hauteur) garde la pliure à sa taille.')
        sx = sy = 1
        if taille and '--redim:1' in frag:
            # pièce qui se redimensionne pour de vrai (arrondis, contour et ombres gardent leur taille)
            frag = re.sub(r'width:[\d.]+px;height:[\d.]+px;--redim:1', f'width:{taille[0]}px;height:{taille[1]}px', frag, count=1)
            p = dict(p, largeur=taille[0], hauteur=taille[1])
            taille = None
        if taille: sx, sy = taille[0] / p['largeur'], taille[1] / p['hauteur']
        if echelle: sx = sy = echelle
        tr = []
        if sx != 1 or sy != 1: tr.append(f'scale({round(sx,5)},{round(sy,5)})')
        if rotation: tr.append(f'rotate({-rotation}deg)')
        st = f'left:{x}px;top:{y}px;width:{p["largeur"]}px;height:{p["hauteur"]}px'
        if tr: st += ';transform-origin:0 0;transform:' + ' '.join(tr)
        if opacite is not None: st += f';opacity:{opacite}'
        self.calques.append(f'<div class="p" data-calque="{H.escape(nom or p["nom"])}" style="{st}">{frag}</div>')
        return self

    def document(self, x, y, largeur=210, hauteur=160, opacite=None, nom='Document · coin corné'):
        """Document à coin corné (devis, facture, synthèse) de n'importe quelle taille : le papier s'adapte,
        la pliure garde toujours sa taille Figma (jamais agrandie ni étirée). Coin haut droit, papier coupé
        en biais dessous : transparent derrière la pliure, sur tous les fonds. Le contenu se pose par-dessus.
        Modèle : la correction de Louis du 12/12 (Figma 6346:533) : coins 8 px, coupe de 35 px aux jointures adoucies."""
        if largeur < 130 or hauteur < 140:
            raise ValueError('document : 130 × 140 minimum (la pliure et son ombre font 110 × 130 px)')
        l, h = largeur, hauteur
        self.n += 1
        fid = f'ombre-doc-{self.n}-{self._uid()}'
        papier = (f'M0 8A8 8 0 0 1 8 0H{l-35.311}C{l-34.791} 0 {l-34.291} 0.203 {l-33.918} 0.565L{l-0.565} 33.918'
                  f'C{l-0.203} 34.291 {l} 34.791 {l} 35.311V{h-8}A8 8 0 0 1 {l-8} {h}H8A8 8 0 0 1 0 {h-8}Z')
        # ombre du style Figma du papier (4 ombres portées #604124 ; écart-type = rayon Figma / 2)
        ombres = [(10, 11, .14), (41, 20.5, .12), (91, 27.5, .07), (163, 32.5, .02)]
        fl = ''.join(f'<feGaussianBlur in="SourceAlpha" stdDeviation="{s}"/><feOffset dy="{dy}" result="o{k}"/>'
                     f'<feFlood flood-color="#604124" flood-opacity="{a}"/><feComposite in2="o{k}" operator="in" result="c{k}"/>'
                     for k, (dy, s, a) in enumerate(ombres))
        merge = ''.join(f'<feMergeNode in="c{k}"/>' for k in range(len(ombres))) + '<feMergeNode in="SourceGraphic"/>'
        svg = (f'<svg width="{l}" height="{h}" viewBox="0 0 {l} {h}" style="position:absolute;left:0;top:0;overflow:visible">'
               f'<defs><filter id="{fid}" filterUnits="userSpaceOnUse" x="-120" y="-60" width="{l+240}" height="{h+330}" '
               f'color-interpolation-filters="sRGB">{fl}<feMerge>{merge}</feMerge></filter></defs>'
               f'<path d="{papier}" fill="#FFFFFF" filter="url(#{fid})"/></svg>')
        pli = (f'<img alt="" src="pieces/sous/document-pliure.png" style="position:absolute;left:{l-110}px;top:0;'
               f'width:110px;height:130px;max-width:none">')
        st = f'left:{x}px;top:{y}px;width:{l}px;height:{h}px' + (f';opacity:{opacite}' if opacite is not None else '')
        self.calques.append(f'<div class="p" data-calque="{H.escape(nom)}" style="{st}">{svg}{pli}</div>')
        return self

    def liaison(self, x, y, longueur, sens='v', actif=True, jointures=True, couleur='#53B6F2'):
        """Ligne de connexion droite entre deux blocs, comme les câbles de la banque : trait sable #E1DCD6,
        segment actif en dégradé bleu qui s'efface aux deux bouts (jamais un aplat bleu), jointures aux extrémités.
        (x, y) = point de départ ; sens 'v' (vers le bas) ou 'h' (vers la droite)."""
        self.n += 1
        gid = f'liaison-{self.n}-{self._uid()}'
        v = sens == 'v'
        w, h = (2, longueur) if v else (longueur, 2)
        x2, y2 = (1, longueur) if v else (longueur, 1)
        x1, y1 = (1, 0) if v else (0, 1)
        grad = (f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
                f'<stop offset="0" stop-color="{couleur}" stop-opacity="0"/><stop offset=".5" stop-color="{couleur}"/>'
                f'<stop offset="1" stop-color="{couleur}" stop-opacity="0"/></linearGradient>')
        trait = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#E1DCD6"/>'
        if actif: trait += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="url(#{gid})" stroke-width="1.5"/>'
        px, py = (x - 1, y) if v else (x, y - 1)
        self.calques.append(f'<div class="p" data-calque="Liaison" style="left:{px}px;top:{py}px;width:{w}px;height:{h}px;line-height:0">'
                            f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="overflow:visible"><defs>{grad}</defs>{trait}</svg></div>')
        if jointures:
            ex, ey = (x, y + longueur) if v else (x + longueur, y)
            self.piece('jointure', x - 4, y - 4).piece('jointure', ex - 4, ey - 4)
        return self

    def illustration(self, slug, x=0, y=0, textes=None, styles=None, masquer=None, echelle=None, opacite=None):
        """Pose une illustration finie de la banque (kit.illustrations()), entière, puis on change ses textes,
        on masque ou on restyle ses calques. C'est l'équivalent de cloner une illustration de la Section 1 dans Figma."""
        d = ILLUSTRATIONS[slug]
        frag = open(os.path.join(ICI, 'illustrations', slug + '.html'), encoding='utf8').read()
        return self._pose(frag, slug, x, y, d['largeur'], d['hauteur'], textes, styles, masquer, echelle, opacite, d['titre'])

    def bloc(self, slug, cle, x, y, textes=None, styles=None, masquer=None, echelle=None, opacite=None, nom=None):
        """Reprend un seul bloc d'une illustration finie (une carte, une rangée, un panneau, un socle…) :
        cle = id Figma ou nom du calque (kit.blocs(slug)). Posé en (x, y), coin haut gauche du bloc, ombres comprises."""
        frag = open(os.path.join(ICI, 'illustrations', slug + '.html'), encoding='utf8').read()
        el = _element(frag, cle)
        if el is None:
            raise KeyError(f'{slug} : aucun bloc « {cle} ». Blocs : {[(b[0], b[1]) for b in blocs(slug, 2)]}')
        b = next((b for b in ILLUSTRATIONS[slug]['blocs'] if cle in (b['figma'], b['nom'])), None)
        w, h = (b['largeur'], b['hauteur']) if b else (0, 0)
        # le bloc quitte sa place dans l'illustration : position remise à 0 dans son nouveau cadre
        def libere(m):
            st = re.sub(r'(?:^|;)\s*(?:position|left|top|flex|flex-shrink|align-self|min-width|min-height)\s*:[^;]*', '', m.group(1))
            return f'style="position:absolute;left:0;top:0;{st.lstrip(";")}"'
        el = re.sub(r'style="([^"]*)"', libere, el, count=1)
        return self._pose(el, slug, x, y, w, h, textes, styles, masquer, echelle, opacite, nom or (b['nom'] if b else cle))

    def _pose(self, frag, slug, x, y, w, h, textes, styles, masquer, echelle, opacite, nom):
        for avant, apres in (textes or {}).items():
            frag, k = self._remplace_texte(frag, avant, apres)
            if not k: raise KeyError(f'{slug} : aucun texte ni calque « {avant} »')
        if textes:   # badges, tags, pilules : ils suivent la longueur du nouveau texte, comme dans Figma
            frag = re.sub(r'width:[\d.]+px;(height:[\d.]+px);--hug:1', r'width:max-content;\1', frag)
        for cle, css in (styles or {}).items():
            frag = self._style(frag, cle, css, slug)
        for cle in (masquer or []):
            frag = self._style(frag, cle, 'display:none', slug)
        st = f'left:{x}px;top:{y}px;width:{w}px;height:{h}px'
        if echelle and echelle != 1: st += f';transform-origin:0 0;transform:scale({echelle})'
        if opacite is not None: st += f';opacity:{opacite}'
        self.calques.append(f'<div class="p" data-calque="{H.escape(nom)}" style="{st}">{frag}</div>')
        return self

    def _remplace_texte(self, frag, avant, apres):
        apres_html = H.escape(apres)
        motif = re.compile(r'(<div[^>]*class="t"[^>]*>)(.*?)(</div>)', re.S)
        compte = 0
        def f(m):
            nonlocal compte
            contenu = H.unescape(re.sub(r'<[^>]+>', '', m.group(2)))
            nom = re.search(r'data-nom="([^"]*)"', m.group(1))
            fig = re.search(r'data-figma="([^"]*)"', m.group(1))
            if compte == 0 and (contenu == avant or (nom and H.unescape(nom.group(1)) == avant) or (fig and fig.group(1) == avant)):
                compte += 1
                return m.group(1) + apres_html + m.group(3)
            return m.group(0)
        frag = motif.sub(f, frag)
        return frag, compte

    def _style(self, frag, cle, css, slug):
        motif = re.compile(r'<div[^>]*?data-(?:figma|nom)="' + re.escape(H.escape(cle, quote=True)) + r'"[^>]*?style="[^"]*')
        if not motif.search(frag):
            cal = [c['nom'] for c in PIECES[slug]['calques']] if slug in PIECES else [b['nom'] for b in ILLUSTRATIONS.get(slug, {}).get('blocs', [])]
            raise KeyError(f'{slug} : aucun calque « {cle} ». Calques : {cal}')
        def f(m):
            return m.group(0).rstrip(';') + ';' + css.rstrip(';') + ';'   # à la fin : remplace ce que la pièce définit déjà
        return motif.sub(f, frag, count=1)

    # -- icônes, textes, matière libre ---------------------------------------------------------
    def icone(self, nom, x, y, taille=16, couleur='#333333', trait=1.5):
        """Icône Heroicons outline (seule bibliothèque permise), trait 1,5 jamais modifié."""
        f = os.path.join(HERO, nom + '.svg')
        if not os.path.exists(f):
            proches = [n[:-4] for n in os.listdir(HERO) if nom.split('-')[0] in n][:12]
            raise KeyError(f'icône inconnue : {nom}. Proches : {proches}')
        s = open(f, encoding='utf8').read().replace('currentColor', couleur)
        s = re.sub(r'<svg ', f'<svg width="{taille}" height="{taille}" ', s, count=1)
        self.calques.append(f'<div class="p" data-calque="icône {nom}" style="left:{x}px;top:{y}px;width:{taille}px;height:{taille}px;line-height:0">{s}</div>')
        return self

    def texte(self, texte, x, y, role=None, style='', largeur=None, nom=None):
        """Texte en Inter Tight Medium (R32). role : titre-ligne, secondaire, micro, chiffre-cle, mono (kit.css)."""
        cl = f't t-{role}' if role else 't'
        st = f'left:{x}px;top:{y}px;' + (f'width:{largeur}px;' if largeur else 'white-space:pre;') + style
        self.calques.append(f'<div class="p {cl}" data-calque="{H.escape(nom or texte[:30])}" style="{st}">{H.escape(texte)}</div>')
        return self

    def html(self, fragment):
        """Matière libre : cartes, lignes squelette, traits… avec les classes et variables de kit.css (jamais de valeurs inventées)."""
        self.calques.append(fragment)
        return self

    # -- pièces à contenu variable (retours de Louis du 15/12) -----------------------------------
    def tag(self, texte, etat='bleu-coche', echelle=1.5):
        """Tag de la banque en fragment, pour une rangée en flex. etat : bleu-coche, gris-coche, gris-en-cours… 1.5 = texte de 13,5 px."""
        return self._flux('tag-' + etat, {'60+': texte}, echelle)

    def _flux(self, slug, textes=None, echelle=1):
        """Une pièce posée dans le flux (flex) au lieu d'être en absolu : boutons et tags d'une rangée. echelle : agrandit tout (R43)."""
        p = PIECES[slug]; frag = open(os.path.join(ICI, 'pieces', slug + '.html'), encoding='utf8').read()
        for a, b in (textes or {}).items():
            frag, k = self._remplace_texte(frag, a, b)
            if not k: raise KeyError(f'{slug} : aucun texte « {a} »')
        frag = re.sub(r'width:[\d.]+px;(height:[\d.]+px);--hug:1', r'width:max-content;\1', frag)
        frag = frag.replace('position:absolute;left:0;top:0', 'position:relative', 1)
        return f'<div style="position:relative;flex-shrink:0;min-height:{p["hauteur"]}px{f";zoom:{echelle}" if echelle != 1 else ""}">{frag}</div>'

    def telephone(self, x, y, hauteur=420, heure='9:41', date=None, notification=None, contenu=None, deborde=0, echelle=1, fondu=70):
        """Téléphone de la DA (6110:784). (x, y) = coin haut gauche du contour ; 385 px de large, hauteur visible au choix.
        505 ou plus : téléphone entier ; moins : il descend en fondu (fondu=0 : coupé net, seulement si le bord de la case le coupe).
        date='Lundi 14 décembre' : écran verrouillé (grande heure ; l'heure de la barre du haut disparaît, jamais écrite deux fois).
        notification=dict(titre, texte (html), quand='maintenant', icone='calendar-days', principal='Je confirme', secondaire='Déplacer', couleur='#9747FF' (icône), bas=il.tag(...) à la place des boutons).
        deborde=40 : la notification sort de 40 px de chaque côté. contenu=html : posé dans l'écran, sous la barre, marges de 24 px.
        Tout est en flux sous la caméra : rien ne la touche, les marges sont égales. Ne jamais poser un texte à la main dessus."""
        h = min(hauteur, 505)
        masque = (f'-webkit-mask-image:linear-gradient(#000 {h - fondu}px,transparent {h}px);mask-image:linear-gradient(#000 {h - fondu}px,transparent {h}px);'
                  if h < 505 and fondu else '')
        barre = '' if date else (f'<div style="position:absolute;left:0;top:16.5px;width:126px;text-align:center;font:600 15.3px/19.8px \'SF Pro\',Inter,sans-serif;color:#060606">{H.escape(heure)}</div>')
        tel = (f'<div style="position:absolute;left:0;top:0;width:385px;height:{h}px;overflow:hidden;{masque}">'
               '<div style="position:absolute;left:0;top:0;width:383px;height:503px;border:1px solid rgba(214,208,200,.5);border-radius:49px"></div>'
               '<div style="position:absolute;left:5px;top:4px;width:373px;height:491px;border:1px solid #D6D0C8;border-radius:44px"></div>'
               '<div style="position:absolute;left:8px;top:7px;width:369px;height:487px;border-radius:40px;background:#EFEBE7;overflow:hidden">'
               f'<div style="position:absolute;left:8px;top:0;width:353px;height:48.5px">{barre}'
               '<img alt="" src="pieces/sous/6110-498.png" style="position:absolute;left:226.8px;top:0;width:127px;height:49px;max-width:none"></div>'
               '<img alt="" src="pieces/sous/6110-546.png" style="position:absolute;left:136.8px;top:12.5px;width:96px;height:28px;max-width:none"></div></div>')
        corps = ''
        if date:
            corps += (f'<div style="text-align:center;padding-top:16px"><div class="t" style="font-size:17px;line-height:22px;color:#595959">{H.escape(date)}</div>'
                      f'<div class="t" style="font-size:60px;line-height:64px;letter-spacing:-.03em;color:#1A1A1A">{H.escape(heure)}</div></div>')
        if contenu: corps += f'<div style="margin:16px 32px 0">{contenu}</div>'
        if notification:
            n = notification; m = 24 - deborde if deborde else 24
            ic = ''
            if n.get('icone'):
                ic = self.carre_flux(n['icone'], 36, n.get('couleur', '#333333'))   # petit carré blanc (R56)
            b = f'<div style="margin-top:16px;display:flex">{n["bas"]}</div>' if n.get('bas') else ''
            if n.get('principal') or n.get('secondaire'):
                b = ('<div style="display:flex;gap:8px;margin-top:16px">'
                     + (self._flux('bouton-noir', {'Contact us': n['principal']}) if n.get('principal') else '')
                     + (self._flux('bouton-sable', {'Join Waitlist': n['secondaire']}) if n.get('secondaire') else '') + '</div>')
            corps += (f'<div class="carte" style="margin:24px {m - 8 if not deborde else -deborde}px 0;padding:20px;box-sizing:border-box;position:relative{"" if deborde else ";box-shadow:0 10px 22px rgba(96,65,36,.1),0 30px 34px rgba(96,65,36,.07)"}">'
                      f'<div style="display:flex;align-items:center;gap:10px">{ic}<span class="t" style="font-size:17px;line-height:22px;font-weight:600;color:#1A1A1A;flex:1">{H.escape(n["titre"])}</span>'
                      f'<span class="t" style="font-size:14px;line-height:20px;color:#707070">{H.escape(n.get("quand", "maintenant"))}</span></div>'
                      f'<p class="t" style="margin:12px 0 0;font-size:17px;line-height:25px;color:#333333;white-space:normal;text-wrap:pretty">{_insecables(n["texte"])}</p>{b}</div>')
        # 64 px : bas de la caméra (47 px) + 17 px d'air, la même place que l'écran blanc de la pièce Figma
        self.calques.append(f'<div class="p" data-calque="Téléphone" style="left:{x}px;top:{y}px;width:385px;height:{h}px;transform-origin:0 0;transform:scale({echelle})">'
                            f'{tel}<div style="position:absolute;left:0;top:{64 if not date else 47}px;width:385px">{corps}</div></div>')
        return self

    def _visuel(self, contenu, couleur, t):
        f = os.path.join(ICI, 'pieces', 'logos', contenu + '.png')
        if os.path.exists(f):
            return f'<img alt="" src="pieces/logos/{contenu}.png" style="width:{t}px;height:{t}px;display:block">'
        f = os.path.join(HERO, contenu + '.svg')
        if not os.path.exists(f): raise KeyError(f'ni logo ni icône Heroicons : {contenu}. Logos : {logos()}')
        s = open(f, encoding='utf8').read().replace('currentColor', couleur)
        return re.sub(r'<svg ', f'<svg width="{t}" height="{t}" style="display:block" ', s, count=1)

    def tuile(self, contenu, x, y, taille=48, couleur='#F0803C', opacite=None):
        """Tuile à plaque (6110:778), contenu libre. Rare : un seul objet important, posé sur le fond. Dans une carte, une rangée
        ou une liste : il.carre (R56). L'ombre est sur le carré blanc intérieur, la plaque n'en porte pas (Louis, 15/12)."""
        k = taille / 44.81; o = f';opacity:{opacite}' if opacite is not None else ''
        self.calques.append(
            f'<div class="p" data-calque="Tuile · {contenu}" style="left:{x}px;top:{y}px;width:44.81px;height:44.81px;transform-origin:0 0;transform:scale({k:.4f}){o}">'
            '<div style="position:absolute;inset:0;border-radius:12.8px;background:#EFEBE7;box-shadow:inset 0 0 0 .9px #DCD1C8,inset -4.6px -4.6px 9.1px rgba(163,148,136,.25),inset 4.6px 4.6px 4.6px #fff"></div>'
            '<div style="position:absolute;inset:0;border-radius:12.8px;background:rgba(255,255,255,.5);box-shadow:inset 0 0 0 .8px #C5C5C5,0 0 0 4.07px rgba(217,217,218,.25)"></div>'
            '<div style="position:absolute;left:6.4px;top:6.4px;width:32px;height:32px;box-sizing:border-box;border-radius:6.4px;border:2.74px solid transparent;'
            'background:linear-gradient(#F6F4F2,#FEFEFE) padding-box,linear-gradient(#fff,#F0ECE8) border-box;display:flex;align-items:center;justify-content:center;'
            'box-shadow:0 0 .2px .2px rgba(0,0,0,.07),0 0 .2px .6px rgba(0,0,0,.05),0 2.5px 2.7px -1.2px rgba(0,0,0,.25),0 .8px 3.3px .8px rgba(0,0,0,.12),0 0 0 3.66px rgba(125,104,86,.14)">'
            + self._visuel(contenu, couleur, 18) + '</div></div>')
        return self

    def carre(self, contenu, x, y, taille=40, couleur='#333333', opacite=None):
        """Petit carré blanc choisi par Louis le 15/12 (6245:466) : L'ICÔNE PAR DÉFAUT dans une carte, une rangée, une liste (R56).
        (x, y, taille) = le carré blanc lui-même. L'ombre est sur le blanc ; autour, un contour brun à 14 % d'opacité (jamais une couleur fixe : il se voit sur tout fond). Le même pour toutes les icônes de l'image."""
        self.calques.append(f'<div class="p" data-calque="Carré · {contenu}" style="left:{x}px;top:{y}px{f";opacity:{opacite}" if opacite is not None else ""}">{self.carre_flux(contenu, taille, couleur)}</div>')
        return self

    def carre_flux(self, contenu, taille=40, couleur='#333333'):
        """Le même carré blanc en fragment HTML, pour une rangée en flex."""
        k = taille / 25.714
        return (f'<div style="position:relative;flex-shrink:0;width:{taille}px;height:{taille}px"><div style="position:absolute;left:0;top:0;width:25.714px;height:25.714px;box-sizing:border-box;border-radius:6.4px;border:2.2px solid transparent;'
                f'transform-origin:0 0;transform:scale({k:.4f});background:linear-gradient(#F8F6F4,#FEFEFE) padding-box,linear-gradient(#fff,#F0ECE8) border-box;display:flex;align-items:center;justify-content:center;'
                'box-shadow:0 0 .2px .2px rgba(0,0,0,.07),0 0 .2px .6px rgba(0,0,0,.05),0 2.5px 2.7px -1.2px rgba(0,0,0,.25),0 .8px 3.3px .8px rgba(0,0,0,.12),0 0 0 3.66px rgba(125,104,86,.14)">'
                + self._visuel(contenu, couleur, 14) + '</div></div>')

    def iphone(self, x, y, largeur=300, hauteur=440, heure='9:41', contenu='', voisins=True, ecart=24, fondu=90):
        """Vrai téléphone (6251:386) pour une illustration ISOLÉE (hero, étape seule), avec ses emplacements pâles de chaque côté
        (scène de Louis 6248:257). (x, y) = coin haut gauche du téléphone. contenu : html en px réels, largeur utile = largeur × 0,86,
        posé sous la barre d'état. voisins : False, ou combien d'emplacements de chaque côté (True = 1). Le bas se fond."""
        k = largeur / 243; h = min(hauteur, round(433 * k)); n = int(voisins)
        m = f'-webkit-mask-image:linear-gradient(#000 {h - fondu}px,transparent {h}px);mask-image:linear-gradient(#000 {h - fondu}px,transparent {h}px)' if fondu else ''
        for i in range(1, n + 1):
            haut = 37 * k * .6 * i; pas = i * (largeur + ecart)
            for sx in (x - pas, x + pas):
                self.calques.append(f'<div class="p" data-calque="Emplacement de téléphone" style="left:{sx}px;top:{y + haut:.0f}px;width:{largeur}px;height:{h - haut:.0f}px;box-sizing:border-box;border-radius:{36.85 * k:.0f}px {36.85 * k:.0f}px 0 0;'
                    f'border:1px solid #D6D0C8;border-bottom:0;background:linear-gradient(#FFFFFF,rgba(241,237,234,.35));opacity:{.8 / i:.2f};-webkit-mask-image:linear-gradient(#000 20%,transparent);mask-image:linear-gradient(#000 20%,transparent)"></div>')
        self.calques.append(f'<div class="p" data-calque="iPhone" style="left:{x}px;top:{y}px;width:{largeur}px;height:{h}px;overflow:hidden;{m}">'
            f'<img alt="" src="pieces/iphone-vide.png" style="position:absolute;left:0;top:0;width:{largeur}px;max-width:none">'
            f'<div style="position:absolute;left:{20 * k:.1f}px;top:{13.3 * k:.1f}px;width:{36 * k:.1f}px;text-align:center;font:600 {11.1 * k:.1f}px/{15 * k:.1f}px Inter,sans-serif;color:#000">{H.escape(heure)}</div>'
            f'<div style="position:absolute;left:{17 * k:.1f}px;right:{17 * k:.1f}px;top:{42 * k:.1f}px">{contenu}</div></div>')
        return self

    def rond(self, contenu, x, y, taille=44, couleur='#333333', opacite=None):
        """Rond bombé de la banque (un élément de 6175:437) : un outil connu (logo) ou une icône importante, seul ou en rangée."""
        k = taille / 44; o = f';opacity:{opacite}' if opacite is not None else ''
        self.calques.append(
            f'<div class="p" data-calque="Rond · {contenu}" style="left:{x}px;top:{y}px;width:44px;height:44px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;'
            f'transform-origin:0 0;transform:scale({k:.4f});box-shadow:0 21px 8px rgba(74,58,41,.03),0 12px 7px rgba(74,58,41,.1),0 5px 5px rgba(74,58,41,.16),0 1px 3px rgba(74,58,41,.19),'
            f'0 3.7px 3.7px rgba(74,58,41,.05),0 1.2px 1.2px rgba(74,58,41,.15),0 0 0 4.9px rgba(184,166,148,.1){o}">' + self._visuel(contenu, couleur, 24) + '</div>')
        return self

    def avatar(self, n, x, y, taille=40, gris=False, opacite=None):
        """Un seul portrait de la banque (n = 0 à 3, fond de couleur), rond. gris=True pour un état passé ou en attente."""
        o = f';opacity:{opacite}' if opacite is not None else ''
        self.calques.append(f'<img class="p" data-calque="Avatar {n}" alt="" src="pieces/avatars/avatar-{n}.png" style="left:{x}px;top:{y}px;width:{taille}px;height:{taille}px;'
                            f'border-radius:50%;object-fit:cover{";filter:grayscale(1)" if gris else ""}{o}">')
        return self

    def controle(self, hero=False):
        """Ce qui mérite une deuxième lecture (pas des interdits) : marque répétée, surlignage, hero trop chargé ou trop petit."""
        f = '\n'.join(self.calques); a = []
        n = len(re.findall(r'data-piece="pastille-de-marque"', f))
        if n > 1: a.append(f'pastille de marque posée {n} fois : une seule, au centre de l\'idée ; ailleurs le nom écrit, un tag ou rien')
        if n and re.search(r'scale\(0\.[0-7]\d*,0\.[0-7]\d*\)[^>]*>\s*<div data-piece="pastille-de-marque"', f): a.append('pastille de marque réduite en petit repère : elle perd son rôle d\'objet central')
        s = len(re.findall(r'class="[^"]*surligne-', f))
        if s: a.append(f'{s} surlignage(s) : sans lui, l\'idée se comprend-elle ? si oui, le retirer')
        if hero:
            txt = [t for t in re.findall(r'>([^<>]+)<', f) if t.strip()]
            tailles = []   # taille réelle : l'agrandissement de la pièce compte
            for c in self.calques:
                m = re.match(r'<div[^>]*?scale\(([\d.]+)', c); e = float(m.group(1)) if m else 1
                z = 1   # zoom d'un tag dans une rangée : vaut pour les textes de ce tag
                for zz, fs in re.findall(r'zoom:([\d.]+)|font-size:([\d.]+)px', c):
                    if zz: z = float(zz)
                    else: tailles.append(round(float(fs) * e * z, 1)); z = 1
            if len(txt) > 24: a.append(f'hero : {len(txt)} textes, sans doute trop (R48)')
            if len(txt) < 6: a.append(f'hero : {len(txt)} textes seulement, « pas assez d\'infos » ? (R48)')
            if tailles and max(tailles) > 24: a.append(f'hero : texte de {max(tailles):g} px, plus fort qu\'une interface (repère : 15 à 20 px, R48)')
            if self.w != 946: a.append(f'hero : {self.w} px de large ; la grille demande 946 (R48)')
            if tailles and min(tailles) < 13: a.append(f'hero : texte de {min(tailles):g} px, illisible à cette place')
        return a

    # -- sortie ---------------------------------------------------------------------------------
    def fragment(self):
        fond = (f'background:{self.fond};' if self.fond else '') + ('overflow:clip;' if self.fermee else '')
        return (f'<div class="illu" data-nom="{H.escape(self.nom)}" {f'data-boucle="{self._attente()}" ' if self._attente() else ''}style="width:{self.w}px;height:{self.h}px;{fond}">\n  '
                + '\n  '.join(self.calques) + '\n</div>')

    def page(self, autonome=True, fond_page='#F7F5F3', marge=0):
        css = open(os.path.join(ICI, 'kit.css'), encoding='utf8').read()
        corps = self.fragment()
        if autonome:
            css = css_autonome(css)
            corps = re.sub(r'src="((?:pieces|illustrations)/[^"]+)"', lambda m: f'src="{_data(os.path.join(ICI, m.group(1)))}"', corps)
        else:
            base = 'file:///' + ICI.replace(os.sep, '/') + '/'
            css = css.replace("url('polices/", f"url('{base}polices/")
            corps = corps.replace('src="pieces/', f'src="{base}pieces/').replace('src="illustrations/', f'src="{base}illustrations/')
        js = f'<script>{open(os.path.join(ICI, "anim.js"), encoding="utf8").read()}</script>' if self.anime() and not self._fige else ''
        return (f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{H.escape(self.nom)}</title>'
                f'<style>{css}\nbody{{margin:0;padding:{marge}px;background:{fond_page}}}</style></head><body>\n{corps}\n{js}</body></html>')

    def ecrire(self, chemin, autonome=True, **k):
        os.makedirs(os.path.dirname(os.path.abspath(chemin)), exist_ok=True)
        open(chemin, 'w', encoding='utf8').write(self.page(autonome, **k))
        return chemin

    def rendu(self, png, echelle=2, fond_page='#F7F5F3', marge=40):
        """Capture Chrome (x2) de l'illustration avec une marge pour voir les ombres qui débordent."""
        f = os.path.join(_tmp(), 'illu.html'); self._fige = True      # capture = état final
        open(f, 'w', encoding='utf8').write(self.page(False, fond_page=fond_page, marge=marge)); self._fige = False
        return capture(f, png, self.w + 2 * marge, self.h + 2 * marge, echelle)


def css_autonome(css):
    """kit.css avec les polices intégrées ; une police absente de polices/ (DM Mono, Switzer) reste en local() ou repli."""
    def f(m):
        c = os.path.join(ICI, 'polices', m.group(1))
        return f"url('{_data(c)}')" if os.path.exists(c) else "local('absente')"
    return re.sub(r"url\('polices/([^']+)'\)", f, css)

def _data(chemin):
    t = mimetypes.guess_type(chemin)[0] or ('font/ttf' if chemin.endswith('.ttf') else 'application/octet-stream')
    return f'data:{t};base64,' + base64.b64encode(open(chemin, 'rb').read()).decode()

def chrome():
    for c in CHROMES:
        if os.path.exists(c): return c
    raise FileNotFoundError('Chrome ou Edge introuvable')

def capture(html, png, w, h, echelle=2):
    png = os.path.abspath(png)
    os.makedirs(os.path.dirname(png), exist_ok=True)
    if os.path.exists(png): os.remove(png)
    # Sans --disable-gpu : le rendu logiciel de Chrome perd des tuiles de 512 px quand de grandes ombres
    # (filtres SVG) se superposent ; le rendu GPU est celui d'un vrai navigateur.
    subprocess.run([chrome(), '--headless=new', '--hide-scrollbars', '--allow-file-access-from-files',
                    f'--user-data-dir={_tmp()}', f'--window-size={int(w)},{int(h)}', f'--force-device-scale-factor={echelle}',
                    '--virtual-time-budget=5000', f'--screenshot={png}', 'file:///' + os.path.abspath(html).replace(os.sep, '/')],
                   capture_output=True, timeout=180)
    return png

def page_capture(html_path, png, largeur=1440, hauteur=900, echelle=1):
    """Capture d'une page web entière (mise en page)."""
    return capture(html_path, png, largeur, hauteur, echelle)
