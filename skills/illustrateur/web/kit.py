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
import base64, html as H, json, os, re, subprocess, tempfile, mimetypes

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
    def __init__(self, largeur, hauteur, fond=None, nom='Illustration'):
        self.w, self.h, self.fond, self.nom = largeur, hauteur, fond, nom
        self.calques = []
        self.n = 0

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
        fid = f'ombre-doc-{self.n}'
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
        gid = f'liaison-{self.n}'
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
        motif = re.compile(r'<div[^>]*?data-(?:figma|nom)="' + re.escape(H.escape(cle, quote=True)) + r'"[^>]*?style="')
        if not motif.search(frag):
            cal = [c['nom'] for c in PIECES[slug]['calques']] if slug in PIECES else [b['nom'] for b in ILLUSTRATIONS.get(slug, {}).get('blocs', [])]
            raise KeyError(f'{slug} : aucun calque « {cle} ». Calques : {cal}')
        def f(m):
            return m.group(0) + css + ';'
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

    # -- sortie ---------------------------------------------------------------------------------
    def fragment(self):
        fond = f'background:{self.fond};' if self.fond else ''
        return (f'<div class="illu" data-nom="{H.escape(self.nom)}" style="width:{self.w}px;height:{self.h}px;{fond}">\n  '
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
        return (f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{H.escape(self.nom)}</title>'
                f'<style>{css}\nbody{{margin:0;padding:{marge}px;background:{fond_page}}}</style></head><body>\n{corps}\n</body></html>')

    def ecrire(self, chemin, autonome=True, **k):
        os.makedirs(os.path.dirname(os.path.abspath(chemin)), exist_ok=True)
        open(chemin, 'w', encoding='utf8').write(self.page(autonome, **k))
        return chemin

    def rendu(self, png, echelle=2, fond_page='#F7F5F3', marge=40):
        """Capture Chrome (x2) de l'illustration avec une marge pour voir les ombres qui débordent."""
        f = os.path.join(tempfile.mkdtemp(), 'illu.html')
        open(f, 'w', encoding='utf8').write(self.page(False, fond_page=fond_page, marge=marge))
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
                    f'--user-data-dir={tempfile.mkdtemp()}', f'--window-size={int(w)},{int(h)}', f'--force-device-scale-factor={echelle}',
                    '--virtual-time-budget=5000', f'--screenshot={png}', 'file:///' + os.path.abspath(html).replace(os.sep, '/')],
                   capture_output=True, timeout=180)
    return png

def page_capture(html_path, png, largeur=1440, hauteur=900, echelle=1):
    """Capture d'une page web entière (mise en page)."""
    return capture(html_path, png, largeur, hauteur, echelle)
