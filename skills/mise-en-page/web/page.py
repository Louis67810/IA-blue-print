"""Composer une page web avec la banque de sections (l'équivalent de la phase B dans Figma).

    import sys; sys.path.insert(0, r'<chemin>/mise-en-page/web'); import page
    p = page.Page('Nodal')                                     # page 1440, fond #F7F5F3, rails
    p.section('R1', textes={'Escale': 'Nodal'})                # navigation
    p.section('R2', textes={'Le premier jour se prépare tout seul, la': '…'},
              illustrations={'Group 1597880889': 'sortie/04-A.html'})   # l'illustration remplace un calque
    p.espace(120)                                              # vide entre deux sections (110 à 150)
    p.section('L10', masquer=['Frame 2147260522'])
    p.section('R9')
    p.ecrire('sortie/page.html')                               # page autonome (images et polices intégrées)
    p.rendu('sortie/page.png', echelle=1)                      # capture pleine page

Une section = la copie exacte de la fiche Figma (banque 6182:5), convertie en HTML/CSS/SVG et vérifiée
contre le rendu Figma (sections.json : ecart_figma_pct). On la pose, on change ses textes, on masque ou on
recolore des calques, on met les illustrations dans ses emplacements : comme cloner la fiche dans Figma.
Codes : R1…R9 (famille R, fait foi), L03…L82 (voir sections.json, banque-sections.md).
"""
import html as H, json, os, re, sys, tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(os.path.dirname(os.path.dirname(ICI)), 'illustrateur', 'web')
sys.path.insert(0, KIT)
import kit  # noqa: E402  (polices, kit.css, capture, remplacement des textes)

SECTIONS = {s['code']: s for s in json.load(open(os.path.join(ICI, 'sections.json'), encoding='utf8'))}
LARGEUR = 1440


def liste(famille=None):
    """Les sections disponibles : (code, titre, largeur, hauteur, écart Figma %)."""
    return [(s['code'], s['titre'], s['largeur'], s['hauteur'], s.get('ecart_figma_pct'))
            for s in SECTIONS.values() if not famille or s['code'].startswith(famille)]


class Page:
    def __init__(self, nom='Page', fond='#F7F5F3', rails=True):
        self.nom, self.fond, self.rails = nom, fond, rails
        self.blocs = []   # (y, hauteur, html)
        self.y = 0

    def section(self, code, textes=None, styles=None, masquer=None, illustrations=None, x=None, nom=None):
        """Pose la section <code> sous la précédente.
        textes={'ancien texte' ou 'nom du calque' ou id: 'nouveau'} ; styles={calque: 'css'} ;
        masquer=[calque, …] ; illustrations={calque: kit.Illu ou chemin .html} (le calque est vidé et
        l'illustration posée à sa place, à sa taille) ; x : par défaut centrée dans 1440."""
        if code not in SECTIONS:
            raise KeyError(f'section inconnue : {code}. Voir page.liste().')
        s = SECTIONS[code]
        frag = open(os.path.join(ICI, 'sections', code + '.html'), encoding='utf8').read()
        outil = kit.Illu(1, 1)
        for avant, apres in (textes or {}).items():
            frag, k = outil._remplace_texte(frag, avant, apres)
            if not k:
                raise KeyError(f'{code} : aucun texte ni calque « {avant} ». Textes : {[t["texte"][:40] for t in s["textes"]]}')
        for cle, css in (styles or {}).items():
            frag = self._style(frag, cle, css, code)
        for cle in (masquer or []):
            frag = self._style(frag, cle, 'display:none', code)
        for cle, illu in (illustrations or {}).items():
            frag = self._illustration(frag, cle, illu, code)
        w, h = s['largeur'], s['hauteur']
        left = (LARGEUR - w) / 2 if x is None else x
        self.blocs.append((self.y, h, f'<div class="p sec" data-section="{code}" data-calque="{H.escape(nom or s["titre"])}" '
                                      f'style="left:{round(left, 2)}px;top:{round(self.y, 2)}px;width:{w}px;height:{h}px">{frag}</div>'))
        self.y += h
        return self

    def espace(self, h=120):
        """Vide vertical entre deux sections (grille-et-items.md : 110 à 150)."""
        self.y += h
        return self

    def html(self, fragment, hauteur=0):
        """Matière libre posée en absolu (coordonnées de page) ; hauteur > 0 la fait compter dans le flux."""
        self.blocs.append((self.y, hauteur, fragment))
        self.y += hauteur
        return self

    # -- interne ---------------------------------------------------------------------------------
    def _motif(self, cle):
        e = re.escape(H.escape(cle, quote=True))
        return re.compile(r'<div[^>]*?data-(?:figma|nom)="' + e + r'"[^>]*?style="')

    def _style(self, frag, cle, css, code):
        m = self._motif(cle)
        if not m.search(frag):
            raise KeyError(f'{code} : aucun calque « {cle} ». Calques : {[c["nom"] for c in SECTIONS[code]["calques"]][:40]}')
        return m.sub(lambda x: x.group(0) + css + ';', frag, count=1)

    def _illustration(self, frag, cle, illu, code):
        """Remplace le contenu du calque <cle> par l'illustration (Illu du kit, ou fichier .html d'une Illu)."""
        if isinstance(illu, kit.Illu):
            dedans = illu.fragment()
        else:
            t = open(illu, encoding='utf8').read()
            m = re.search(r'<body[^>]*>(.*)</body>', t, re.S)
            dedans = m.group(1) if m else t
        m = self._motif(cle).search(frag)
        if not m:
            raise KeyError(f'{code} : aucun calque « {cle} » pour l\'illustration.')
        # fin de la balise ouvrante, puis on vide son contenu jusqu'à la balise fermante correspondante
        debut = frag.index('>', m.end()) + 1
        prof, i = 1, debut
        for t in re.finditer(r'<(/?)div\b', frag[debut:]):
            prof += -1 if t.group(1) else 1
            if prof == 0:
                i = debut + t.start(); break
        return frag[:debut] + f'<div style="position:absolute;left:0;top:0">{dedans}</div>' + frag[i:]

    def corps(self):
        rails = ''
        if self.rails:
            rails = ''.join(f'<div class="p" data-calque="Rail" style="left:{x}px;top:0;width:1px;height:{self.y}px;background:#D6D0C8"></div>' for x in (150, 1289))
        return (f'<div class="illu page" data-nom="{H.escape(self.nom)}" style="width:{LARGEUR}px;height:{self.y}px;background:{self.fond}">'
                + rails + ''.join(b for _, _, b in self.blocs) + '</div>')

    def page(self, autonome=True):
        css = open(os.path.join(KIT, 'kit.css'), encoding='utf8').read()
        corps = self.corps()
        if autonome:
            css = kit.css_autonome(css)
            corps = re.sub(r'src="(sous/[^"]+)"', lambda m: f'src="{kit._data(os.path.join(ICI, "sections", m.group(1)))}"', corps)
        else:
            base = 'file:///' + ICI.replace(os.sep, '/') + '/sections/'
            css = css.replace("url('polices/", "url('file:///" + KIT.replace(os.sep, '/') + "/polices/")
            corps = corps.replace('src="sous/', f'src="{base}sous/')
        corps = corps.replace('src="pieces/', 'src="file:///' + KIT.replace(os.sep, '/') + '/pieces/') if not autonome else \
            re.sub(r'src="(pieces/[^"]+)"', lambda m: f'src="{kit._data(os.path.join(KIT, m.group(1)))}"', corps)
        return (f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width={LARGEUR}">'
                f'<title>{H.escape(self.nom)}</title><style>{css}\nbody{{margin:0;background:{self.fond}}} .page .t{{margin:0}} '
                f'.page *{{box-sizing:border-box}}</style></head><body>\n{corps}\n</body></html>')

    def ecrire(self, chemin, autonome=True):
        os.makedirs(os.path.dirname(os.path.abspath(chemin)), exist_ok=True)
        open(chemin, 'w', encoding='utf8').write(self.page(autonome))
        return chemin

    def rendu(self, png, echelle=1):
        f = os.path.join(tempfile.mkdtemp(), 'page.html')
        open(f, 'w', encoding='utf8').write(self.page(False))
        return kit.capture(f, png, LARGEUR, max(1, int(self.y)), echelle)
