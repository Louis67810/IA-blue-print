"""Construire une vraie page web dans la DA (12/12) : HTML sémantique, flux normal, responsive, animations.

    import os, sys; sys.path.insert(0, os.path.expanduser('~/.claude/skills/mise-en-page/web/site')); import site_web as site
    s = site.Site('Écoute', cta=('Essayer la démo', '#demo'))           # UN appel principal pour toute la page
    s.nav([('Produit', '#produit'), ('Exemples', '#exemples'), ('FAQ', '#faq')])
    s.hero(badge='L’IA pour les équipes produit', titre='Que demandent vraiment vos clients ?',
           texte='…', secondaire=('Voir les exemples', '#exemples'), illustration=illu_hero)   # kit.Illu
    s.bento('exemples', surtitre='Deux exemples', titre='…', cases=[dict(icone='inbox', etiquette='Collecte',
            titre='…', texte='…', illustration=illu)])
    s.faq('faq', surtitre='Questions fréquentes', titre='…', texte='…', questions=[('…', '…')],
          contact='Une question ? …', contact_bouton=('Écrire à l’équipe', 'mailto:…'))
    s.appel(surtitre='Essayer sur un exemple', titre='…', texte='…', secondaire=('Lire la FAQ', '#faq'))
    s.pied(titre='…', description='…', colonnes={'Produit': [('Collecte', '#exemples')]}, mentions=[…])
    s.ecrire('sortie/index.html')                  # un seul fichier, polices, images et illustrations intégrées
    s.captures('sortie/', largeurs=(1440, 900, 390))   # contrôle aux trois largeurs

Règles tenues par le code (LISEZ-MOI.md) : un seul appel principal répété (même texte partout), au plus un
bouton secondaire par section, un seul séparateur entre deux sections, rails continus portés par la page,
vide avant le pied sombre, apparition au défilement.
"""
import base64, html as H, mimetypes, os, re, sys, tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(ICI))), 'illustrateur', 'web')
sys.path.insert(0, KIT)
import kit  # noqa: E402

# icônes reprises des fiches : flèche du hero (R2), chevron des boutons (R7, R8, R9), chevron de la FAQ (R7)
FLECHE = '<svg width="12" height="11" viewBox="0 0 12 11" fill="none"><path d="M.75 5.5h10.5M6.75 10l4.5-4.5L6.75 1" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHEVRON_BTN = '<svg width="22" height="22" viewBox="0 0 22 22" fill="none"><path d="M9.16 15.46a1.05 1.05 0 0 1 0-1.48l3.45-3.45-3.45-3.45a1.05 1.05 0 0 1 1.48-1.48l4.19 4.19c.41.41.41 1.07 0 1.48l-4.19 4.19c-.41.41-1.07.41-1.48 0z" fill="currentColor"/></svg>'
CHEVRON_G = '<svg width="22" height="22" viewBox="0 0 22 22" fill="none"><path d="M12.84 6.54a1.05 1.05 0 0 1 0 1.48L9.39 11.47l3.45 3.45a1.05 1.05 0 0 1-1.48 1.48l-4.19-4.19a1.05 1.05 0 0 1 0-1.48l4.19-4.19c.41-.41 1.07-.41 1.48 0z" fill="currentColor"/></svg>'
CHEVRON = '<svg width="12" height="7" viewBox="0 0 12 7" fill="none" aria-hidden="true"><path d="M.75.75l5 5 5-5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
LOGO = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M4 13V7.5a4 4 0 0 1 8 0V13M2.5 13h11" stroke="#fff" stroke-width="1.7" stroke-linecap="round"/></svg>'

def e(t):
    """Échappe le texte et pose les espaces insécables du français (avant : ; ? ! », après «)."""
    s = H.escape(str(t), quote=True)
    s = re.sub(r' ([:;?!»])', '\u202f\\1', s).replace('« ', '«\u202f')
    return s


def _data(chemin):
    t = mimetypes.guess_type(chemin)[0] or 'application/octet-stream'
    return f'data:{t};base64,' + base64.b64encode(open(chemin, 'rb').read()).decode()


def avatars(n=4):
    """Les portraits de la rangée de contact de la fiche R7 (data URI), pour faq(avatars=…)."""
    return [_data(os.path.join(ICI, 'assets', f'avatar-{i}.png')) for i in range(4, 4 + n)]


def icone(nom, taille=16):
    f = os.path.join(kit.HERO, nom + '.svg')
    if not os.path.exists(f):
        raise KeyError(f'icône inconnue : {nom} (Heroicons outline)')
    s = open(f, encoding='utf8').read()
    return re.sub(r'<svg ', f'<svg width="{taille}" height="{taille}" aria-hidden="true" ', s, count=1)



# -- fenêtre de navigateur (Figma « Règles de design », 6360:4795, « Fenêtre de site (6075:389) ») ---------------------
# Seul l'écran (le carré de la vidéo) et les contours suivent la taille : l'onglet, les trois points et le titre gardent
# leur taille et leur place. Valeurs du Figma (fenêtre 754 × 435) :
FEN = dict(marge_g=5.27, marge_d=6.23, corps_haut=40.42, marge_b=6, rayon=21.1,      # contour du corps (trait #DAD5CD)
           onglet_g=76.49, onglet_d=265.08, onglet_haut=7.25, rayon_onglet=8.57,     # onglet + congés de raccord
           trait=1.24)


def chemin_fenetre(w, h):
    """Contour d'une seule pièce (corps + onglet) pour une fenêtre de w × h px. Trait « intérieur » : axe décalé de
    la moitié du trait. Le même calcul existe dans site.js (la fenêtre se redessine si sa taille change)."""
    s = FEN['trait'] / 2
    x0, y0, x1, yb = FEN['marge_g'] + s, FEN['corps_haut'] + s, w - FEN['marge_d'] - s, h - FEN['marge_b'] - s
    r, rt, rf = FEN['rayon'] - s, FEN['rayon_onglet'] - s, FEN['rayon_onglet'] + s
    a, b, ty = FEN['onglet_g'] + s, FEN['onglet_d'] - s, FEN['onglet_haut'] + s
    n = lambda v: f'{v:.2f}'.rstrip('0').rstrip('.')
    return (f'M{n(x0)} {n(y0 + r)}A{n(r)} {n(r)} 0 0 1 {n(x0 + r)} {n(y0)}H{n(a - rf)}A{n(rf)} {n(rf)} 0 0 0 {n(a)} {n(y0 - rf)}'
            f'V{n(ty + rt)}A{n(rt)} {n(rt)} 0 0 1 {n(a + rt)} {n(ty)}H{n(b - rt)}A{n(rt)} {n(rt)} 0 0 1 {n(b)} {n(ty + rt)}'
            f'V{n(y0 - rf)}A{n(rf)} {n(rf)} 0 0 0 {n(b + rf)} {n(y0)}H{n(x1 - r)}A{n(r)} {n(r)} 0 0 1 {n(x1)} {n(y0 + r)}'
            f'V{n(yb - r)}A{n(r)} {n(r)} 0 0 1 {n(x1 - r)} {n(yb)}H{n(x0 + r)}A{n(r)} {n(r)} 0 0 1 {n(x0)} {n(yb - r)}Z')


class Fenetre:
    """Fenêtre de navigateur qui encadre une vidéo, une image, une illustration du kit ou du HTML.
    contenu : chemin .mp4/.webm (vidéo en boucle, muette), .png/.jpg/.webp/.svg (image), un kit.Illu, ou un fragment HTML.
    largeur / hauteur : taille de la fenêtre entière (754 × 435 dans le Figma). Changer la hauteur ne change que l'écran.
    S'utilise comme une illustration : hero(illustration=Fenetre(...)), une case de bento, ou s.html(Fenetre(...).html())."""

    def __init__(self, contenu, titre='', largeur=754, hauteur=435, nom=None, cadrage='cover', affiche=None):
        if hauteur < 120 or largeur < 320:
            raise ValueError('fenêtre : 320 × 120 au moins (l\'onglet et les points ont une taille fixe)')
        self.contenu, self.titre, self.w, self.h = contenu, titre, largeur, hauteur
        self.nom = nom or (f'Fenêtre de navigateur : {titre}' if titre else 'Fenêtre de navigateur')
        self.cadrage, self.affiche = cadrage, affiche

    def _ecran(self):
        c = self.contenu
        if hasattr(c, 'fragment'):                                   # illustration du kit : mise à l'échelle de l'écran
            return f'<div class="fenetre__illu" style="--w:{c.w};--h:{c.h}">{c.fragment()}</div>'
        if isinstance(c, str) and c.lstrip().startswith('<'):
            return c
        ext = os.path.splitext(c)[1].lower()
        src = _data(c) if os.path.exists(c) else c
        if ext in ('.mp4', '.webm', '.mov'):
            aff = f' poster="{_data(self.affiche) if self.affiche and os.path.exists(self.affiche) else e(self.affiche or "")}"' if self.affiche else ''
            return (f'<video src="{src}" autoplay muted loop playsinline preload="metadata"{aff} '
                    f'style="object-fit:{self.cadrage}"></video>')
        return f'<img src="{src}" alt="" style="object-fit:{self.cadrage}">'

    def fragment(self, fluide=False, proportion=False):
        cl = 'fenetre' + (' fenetre--fluide' if fluide else ' illu') + (' fenetre--proportion' if proportion else '')
        taille = (f'--fh:{self.h}px;--fr:{self.w}/{self.h}' if fluide else f'width:{self.w}px;height:{self.h}px')
        return (f'<div class="{cl}" style="{taille}" data-fenetre>'
                f'<svg class="fenetre__contour" viewBox="0 0 {self.w} {self.h}" aria-hidden="true"><path d="{chemin_fenetre(self.w, self.h)}"/></svg>'
                f'<span class="fenetre__points" aria-hidden="true"><i></i><i></i><i></i></span>'
                f'<span class="fenetre__titre">{e(self.titre)}</span>'
                f'<div class="fenetre__ecran">{self._ecran()}</div></div>')

    def html(self, largeur_max=None, proportion=False):
        """Version libre (hors case d'illustration) : prend toute la largeur dispo (largeur_max px au plus).
        proportion=False : la hauteur reste celle demandée. proportion=True : la fenêtre garde largeur/hauteur quand
        elle rétrécit (téléphone), l'onglet et les points gardent leur taille réelle ; c'est la forme du hero."""
        m = f' style="max-width:{largeur_max}px;margin-inline:auto"' if largeur_max else ''
        return f'<div class="fenetre-place"{m}>{self.fragment(fluide=True, proportion=proportion)}</div>'


# -- réservation d'un appel (hero famille 2, « le fondamental montré tel quel », voir ../../references/heros.md) ------------
class Reservation:
    """Carte de réservation qui marche : qui / durée / ce qu'on verra, calendrier du mois, créneaux du jour choisi,
    confirmation, nom + e-mail, « C'est réservé ». Rien n'est envoyé : action= reçoit une URL (Calendly, formulaire…)
    si le client en a une, sinon la carte reste une démo locale (le dire au client).
    S'utilise dans le hero (hero(illustration=Reservation(...), boutons=False)) ou dans une section (s.html(r.html()))."""

    def __init__(self, qui, role, titre, duree, lieu, points, creneaux=('9:00', '9:30', '10:30', '11:00', '14:00', '15:30', '16:30'),
                 jours=(1, 2, 3, 4, 5), semaines=3, portrait=None, action=None, fuseau='Europe/Paris',
                 feries=('01-01', '05-01', '05-08', '07-14', '08-15', '11-01', '11-11', '12-25')):
        self.qui, self.role, self.titre, self.duree, self.lieu, self.points = qui, role, titre, duree, lieu, points
        self.creneaux, self.jours, self.semaines, self.portrait, self.action, self.fuseau = creneaux, jours, semaines, portrait, action, fuseau
        self.feries = feries   # jours fériés fixes (MM-JJ) ; ajouter les mobiles (Pâques…) à la main si la période les couvre

    def html(self):
        import json
        conf = e(json.dumps({'creneaux': list(self.creneaux), 'jours': list(self.jours), 'semaines': self.semaines,
                             'action': self.action or '', 'titre': self.titre, 'duree': self.duree, 'feries': list(self.feries)}))
        img = f'<img src="{self.portrait}" alt="">' if self.portrait else f'<span>{e(self.qui[:1])}</span>'
        pts = ''.join(f'<li>{e(p)}</li>' for p in self.points)
        return (f'<div class="resa" data-resa="{conf}">'
                f'<aside class="resa__qui"><div class="resa__portrait">{img}</div><p class="resa__nom">{e(self.qui)}</p>'
                f'<p class="resa__role">{e(self.role)}</p><h2 class="resa__titre">{e(self.titre)}</h2>'
                f'<p class="resa__info">{icone("clock", 16)}{e(self.duree)}</p><p class="resa__info">{icone("video-camera", 16)}{e(self.lieu)}</p>'
                f'<p class="resa__sous">Ce qu’on verra</p><ul class="resa__points">{pts}</ul></aside>'
                f'<div class="resa__cal"><div class="resa__mois"><p class="resa__mois-nom" aria-live="polite"></p>'
                f'<button type="button" class="resa__fl" data-pas="-1" aria-label="Mois précédent">{CHEVRON_G}</button>'
                f'<button type="button" class="resa__fl" data-pas="1" aria-label="Mois suivant">{CHEVRON_BTN}</button></div>'
                f'<div class="resa__sem" aria-hidden="true"><span>lun.</span><span>mar.</span><span>mer.</span><span>jeu.</span><span>ven.</span><span>sam.</span><span>dim.</span></div>'
                f'<div class="resa__jours" role="grid" aria-label="Jours disponibles"></div>'
                f'<p class="resa__fuseau">{icone("globe-europe-africa", 14)}Heure de Paris ({e(self.fuseau)})</p></div>'
                f'<div class="resa__creneaux"><p class="resa__jour-choisi">Choisissez un jour</p><div class="resa__liste" role="list"></div></div>'
                f'<form class="resa__form" hidden><p class="resa__recap"></p>'
                f'<label>Nom<input name="nom" autocomplete="name" required></label>'
                f'<label>E-mail professionnel<input name="email" type="email" autocomplete="email" required></label>'
                f'<div class="resa__form-btns"><button type="button" class="btn btn--secondaire resa__retour">Retour</button>'
                f'<button class="btn btn--principal">Confirmer la démo</button></div></form>'
                f'<div class="resa__ok" hidden role="status"><span class="resa__coche">{icone("check", 22)}</span>'
                f'<p class="resa__ok-titre">C’est réservé</p><p class="resa__ok-texte"></p><button type="button" class="resa__autre">Changer de créneau</button></div>'
                f'<noscript><p class="resa__sansjs">Pour réserver, écrivez-nous : l’agenda a besoin de JavaScript.</p></noscript></div>')

    def hero_html(self):
        return f'<div class="hero__objet" data-anim="zoom" style="--i:3">{self.html()}</div>'

# -- textures du hero : TOUJOURS générées par le script de Louis (illustration-systeme/motifs), jamais des fichiers figés --
MOTIFS = os.path.normpath(os.path.join(ICI, '..', '..', '..', 'illustration-systeme', 'motifs'))
_TEX = {}

def textures_hero(hauteur=713, largeur_tuiles=419, fond='#F7F5F3'):
    """Tuiles bleues (tuiles.panneau, rendu vérifié au pixel contre le Figma 6360:4660 / 6360:4689) et barres de lumière
    (ombres de store 6360:4731 / 6360:4732 exportées de la landing Nodal v3, opacité 66 % déjà comprise).
    Retourne des data URI : tuiles gauche, tuiles droite, lumière gauche, lumière droite."""
    cle = (hauteur, largeur_tuiles, fond)
    if cle not in _TEX:
        sys.path.insert(0, MOTIFS)
        import tuiles
        sv = lambda s: 'data:image/svg+xml;base64,' + base64.b64encode(s.encode('utf-8')).decode()
        # comme chez Louis : la gauche commence 20 px au-dessus du bord, la droite 40 px (les rangées ne tombent pas ensemble)
        tg = tuiles.panneau(largeur_tuiles, hauteur, cote='gauche', fond=fond, debut=-20, apercu=True)[0]
        td = tuiles.panneau(largeur_tuiles, hauteur, cote='droite', fond=fond, debut=-40, apercu=True)[0]
        d = os.path.join(MOTIFS, 'donnees')
        _TEX[cle] = (sv(tg), sv(td), _data(os.path.join(d, 'lumiere-hero-gauche.png')), _data(os.path.join(d, 'lumiere-hero-droite.png')))
    return _TEX[cle]


class Site:
    def __init__(self, marque, cta, titre_page=None, description='', langue='fr', logo=None):
        """marque : nom du produit. cta=(texte, lien) : L'appel principal de toute la page. Il est répété tel quel
        (nav, hero, appel final) : jamais un autre texte pour la même action, jamais un deuxième appel principal."""
        self.marque, self.cta, self.langue = marque, cta, langue
        # logo : chemin d'un SVG (ou SVG en texte) du vrai logo du client, posé nu à côté du nom (comme dans Figma :
        # marque 15 px, 8 px d'écart, nom Inter 600 20 px). Sans logo : la pastille bleue générique.
        if logo and os.path.exists(str(logo)):
            logo = open(logo, encoding='utf-8').read()
        self.logo = logo
        self.titre_page = titre_page or marque
        self.description = description
        self.blocs = []          # (type, html) ; type 'sep' pour les séparateurs
        self.nav_html = ''
        self.pied_html = ''
        self.secondaires = []

    # -- briques ---------------------------------------------------------------------------------
    def _logo(self):
        if self.logo:
            return f'<span class="marque__logo" aria-hidden="true">{self.logo}</span>'
        return f'<i>{LOGO}</i>'

    def _btn(self, lien, sorte='principal', icone=''):
        """Boutons des fiches : 47 px, Inter 500 15 px. icone : FLECHE (hero), CHEVRON_BTN (FAQ, appel, pied) ou rien (nav)."""
        texte, href = lien
        if sorte == 'principal' and texte != self.cta[0]:
            raise ValueError(f'appel principal « {texte} » : la page n’en a qu’un, « {self.cta[0]} ». '
                             'Une autre action est un bouton secondaire (ou un lien).')
        cl = f'btn btn--{sorte}' + (' btn--icone' if icone else '')
        ic = f'<span class="btn__icone" aria-hidden="true">{icone}{icone}</span>' if icone else ''   # deux copies : glissement au survol
        return f'<a class="{cl}" href="{e(href)}">{e(texte)}{ic}</a>'

    def _principal(self, icone=CHEVRON_BTN, sorte='principal'):
        return self._btn(self.cta, sorte, icone)

    def _secondaire(self, lien, sorte='secondaire'):
        if not lien: return ''
        self.secondaires.append(lien[0])
        return self._btn(lien, sorte)

    def _illu(self, illu, classe='', kmin=0, foyer=None):
        """Emplacement d'illustration : une kit.Illu (ou un fragment déjà fait). Taille fixe du kit, mise à l'échelle."""
        if illu is None: return ''
        frag = illu.fragment()
        frag = re.sub(r'src="((?:pieces|illustrations)/[^"]+)"', lambda m: f'src="{_data(os.path.join(KIT, m.group(1)))}"', frag)
        att = (f' data-kmin="{kmin}"' if kmin else '') + (f' data-foyer="{foyer}"' if foyer is not None else '')
        return (f'<div class="illu-case {classe}"{att} style="--w:{illu.w};--h:{illu.h}" role="img" aria-label="{e(illu.nom)}">{frag}</div>')

    def separateur(self, sorte='ligne'):
        """'ligne' (trait plein avec jointures sur les rails) ou 'bande' (bande hachurée, là où la DA en montre).
        Jamais deux séparateurs de suite : le second remplace le premier."""
        h = '<div class="trait" aria-hidden="true"></div>' if sorte == 'ligne' else '<div class="bande" aria-hidden="true"></div>'
        if self.blocs and self.blocs[-1][0] == 'sep':
            self.blocs[-1] = ('sep', h)
        else:
            self.blocs.append(('sep', h))
        return self

    # -- sections --------------------------------------------------------------------------------
    def nav(self, liens, lien_discret=None, forme='souligne', actif=None):
        """liens=[(texte, '#ancre')] : 3 à 5 au plus. lien_discret=(texte, lien) : « Se connecter », bouton sable.
        forme='souligne' (Botwise) : liens à gauche après le logo, survol bleu + barre bleue dessous.
        forme='pastille' (Figma 6360:4827, Nodal) : liens dans une gélule sable au centre, pastille blanche qui glisse
        sous le lien survolé et revient au lien actif (la section lue)."""
        if forme not in ('souligne', 'pastille'):
            raise ValueError("navigation : forme 'souligne' ou 'pastille'")
        if len(liens) > 5:
            raise ValueError('navigation : 5 liens au plus')
        # actif : texte du lien de la page en cours (ex. 'Blog' sur un article) ; sinon la pastille suit la section lue
        li = ''.join(f'<li><a href="{e(h)}"{" aria-current=page" if t == actif else ""}>{e(t)}</a></li>' for t, h in liens)
        li += f'<li class="nav__cta-mobile"><a href="{e(self.cta[1])}">{e(self.cta[0])}</a></li>'
        disc = f'<a class="btn btn--secondaire nav__lien-discret" href="{e(lien_discret[1])}">{e(lien_discret[0])}</a>' if lien_discret else ''
        self.nav_html = (
            f'<header class="nav rails{" nav--pastille" if forme == "pastille" else ""}"><div class="c"><a class="marque" href="#haut" aria-label="{e(self.marque)}, accueil">{self._logo()}{e(self.marque)}</a>'
            f'<nav class="nav__nav" aria-label="Principale"><ul class="nav__liens">{li}</ul></nav>'
            f'<div class="nav__actions">{disc}{self._principal(icone="")}'
            f'<button class="nav__menu" aria-label="Menu" aria-expanded="false"><span></span></button></div></div></header>')
        return self

    def hero(self, titre, texte, badge=None, secondaire=None, illustration=None, decor=True, echelle_mini=.6, foyer=None, boutons=True, illustration_mobile=None):
        """Hero (R2). Le seul h1 de la page ; l'appel principal (flèche) et un secondaire au plus. Le décor (tuiles,
        lumières) fait 713 px entre les rails, sous la nav ; trait plein dessous ; l'illustration est à cheval.
        echelle_mini : sur téléphone l'illustration ne descend pas sous cette échelle, recadrée sur son foyer.
        illustration_mobile : une autre illustration (≈ 400 px de large) sous 600 px, quand un recadrage ferait perdre l'info clé (états au bout des rangées)."""
        dec = ''
        if decor:   # un seul arrière-plan : tuiles + lumières générés par le script ; decor=False si une illustration prend le fond
            tg, td, lg, ld = textures_hero()
            dec = (f'<div class="hero__decor" aria-hidden="true"><div class="c">'
                   f'<img class="tg" src="{tg}" alt=""><img class="td" src="{td}" alt="">'
                   f'<img class="lg" src="{lg}" alt=""><img class="ld" src="{ld}" alt="">'
                   f'</div></div>')
        b = f'<p class="badge" data-anim>{e(badge)}</p>' if badge else ''
        if hasattr(illustration, 'hero_html'):   # famille 2 : l'objet de la page lui-même (réservation, offres, outil…)
            illu = illustration.hero_html()
        elif isinstance(illustration, Fenetre):   # fenêtre : jamais recadrée ni réduite, elle suit la largeur (onglet à taille réelle)
            illu = f'<div class="hero__illu" data-anim="zoom" style="--i:4;width:min({illustration.w}px,100%)">{illustration.html(proportion=True)}</div>'
        else:
            # l'illustration du hero garde sa largeur réelle (jusqu'au cadre), elle n'est réduite que si l'écran est plus étroit
            lw = f'width:min({int(illustration.w)}px,100%)' if illustration is not None and getattr(illustration, 'w', None) else ''
            illu = f'<div class="hero__illu{" hero__illu--large" if illustration_mobile else ""}" data-anim="zoom" style="--i:4;{lw}">{self._illu(illustration, kmin=echelle_mini, foyer=foyer)}</div>' if illustration else ''
            if illustration_mobile: illu += f'<div class="hero__illu hero__illu--mobile" data-anim="zoom" style="--i:4">{self._illu(illustration_mobile)}</div>'
        self.blocs.append(('section', (
            f'<section class="hero" id="haut">{dec}<div class="c"><div class="hero__texte">{b}'
            f'<h1 class="h1" data-anim style="--i:1">{e(titre)}</h1><p class="chapo" data-anim style="--i:2">{e(texte)}</p>'
            + (f'<div class="boutons" data-anim style="--i:3">{self._secondaire(secondaire)}{self._principal(FLECHE)}</div>' if boutons else '')
            + f'</div>{illu}</div>'
            f'</section>')))
        return self

    def _entete(self, surtitre, titre, texte):
        s = f'<p class="surtitre">{e(surtitre)}</p>' if surtitre else ''
        t = f'<p class="chapo">{e(texte)}</p>' if texte else ''
        return f'<header class="entete" data-anim>{s}<h2 class="h2">{e(titre)}</h2>{t}</header>'

    def _grille(self, id, entete, cases_html, col, bandes=True):
        """Grille à traits (L10) : bande hachurée en haut et en bas (pleine entre les rails, tirets au-delà),
        traits intérieurs d'un seul tenant, jointure blanche là où un trait vertical touche une bande."""
        n = len(cases_html); lignes = -(-n // col)
        jo = ''.join(f'<i class="jointure" style="left:{100 * k / col:.4f}%;top:{y}"></i>'
                     for k in range(1, col) for y in ('0', '100%'))
        jo += ''.join(f'<i class="jointure" style="left:{x};top:calc(100% + 15px)"></i>' for x in ('0', '100%')) if bandes else ''
        haut = '<div class="bande" aria-hidden="true"></div>' if bandes else '<div class="trait" aria-hidden="true"></div>'
        self.blocs.append(('section', f'<section class="grille-section" id="{e(id)}">{entete}{haut}'
                                      f'<div class="grille grille--{col}" style="--col:{col}"><div class="grille__cases">{"".join(cases_html)}</div>'
                                      f'<div class="grille__joints" aria-hidden="true">{jo}</div></div>{haut}</section>'))

    def bento(self, id, titre, cases, surtitre=None, texte=None):
        """Bento 2 × n à traits (L10). cases=[dict(icone, etiquette, titre, texte, illustration)] : 2 ou 4."""
        h = []
        for i, c in enumerate(cases):
            ic = icone(c['icone']) if c.get('icone') else ''
            il = f'<div class="case__illu">{self._illu(c.get("illustration"))}</div>' if c.get('illustration') else ''
            h.append(f'<article class="case" data-anim style="--i:{i % 2}">{il}'
                     f'<div class="case__texte"><p class="etiquette">{ic}{e(c.get("etiquette", ""))}</p>'
                     f'<h3 class="h3">{e(c["titre"])}</h3><p class="texte">{e(c["texte"])}</p></div></article>')
        self._grille(id, self._entete(surtitre, titre, texte), h, 2)
        return self

    def avant_apres(self, id, titre, avant, apres, surtitre=None, texte=None, lumieres=True, etiquettes=True):
        """Avant / après sur une ligne (L24, Figma 6182:52). avant, apres = dict(etiquette, icone, titre, texte, illustration 570 × 395).
        etiquettes : les deux onglets blancs de part et d'autre du trait (« Sans X » / « Avec X », « Problème » / « Solution »).
        lumieres : lueur rouge hachurée à gauche du trait, bleue à droite, seulement avec les étiquettes et quand les
        deux côtés s'opposent (lumieres=False pour « Pour vous » / « Vos patients »). Un outil, pas une obligation : voir
        brief-illustration/references/regles.md R50. L'illustration laisse libres les 130 × 75 px du haut contre le trait."""
        lumieres = lumieres and etiquettes   # jamais de lueur sans étiquette (avis de Louis, 15/12)
        def cote(c, sens, ic):
            img = lambda n, cl: f'<img class="{cl}" alt="" aria-hidden="true" src="{_data(os.path.join(ICI, "assets", n))}">'
            lu = img(f'lumiere-{sens}.png', 'aa__lumiere') if lumieres else ''
            et = (f'<p class="aa__etiquette"><span>{icone(c.get("icone") or ic, 18)}{e(c["etiquette"])}</span>'
                  f'{img(f"etiquette-pied-{sens}.svg", "aa__pied")}{img(f"etiquette-pli-{sens}.svg", "aa__pli")}</p>') if etiquettes else ''
            return (f'<article class="case aa__case aa__case--{sens}" data-anim>{lu}<div class="case__illu">{self._illu(c.get("illustration"))}</div>{et}'
                    f'<div class="case__texte"><h3 class="h3">{e(c["titre"])}</h3><p class="texte">{e(c["texte"])}</p></div></article>')
        self._grille(id, self._entete(surtitre, titre, texte),
                     [cote(avant, 'avant', 'exclamation-triangle'), cote(apres, 'apres', 'rocket-launch')], 2)
        return self

    def etapes(self, id, titre, etapes, illustration=None, surtitre=None, texte=None, auto=None, barre='bas'):
        """Onglets d'étapes + carte coupée en deux (L20). etapes=[dict(icone, onglet, titre, texte, illustration=None)] : 3 ou 4.
        illustration : commune à toutes, ou une par étape. La case de droite est colorée, donc FERMÉE : rien n'en sort, ni objet ni ombre.
        auto=6 : les onglets avancent seuls toutes les 6 s quand la section est visible (pause au survol et au clavier, arrêt au clic).
        barre : 'bas' (trait bleu qui se remplit), 'fond' (l'onglet se teinte de gauche à droite), 'icone' (un anneau autour de l'icône)."""
        n = len(etapes); u = e(id)
        on = ''.join(f'<button class="et__onglet" role="tab" id="{u}-o{i}" aria-controls="{u}-p{i}" aria-selected="{str(i == 0).lower()}">'
                     f'<span class="et__ic">{icone(x["icone"], 18)}<svg class="et__anneau" viewBox="0 0 34 34" aria-hidden="true"><circle cx="17" cy="17" r="16" pathLength="100"/></svg></span>{e(x["onglet"])}<i class="et__plein" aria-hidden="true"></i></button>' for i, x in enumerate(etapes))
        pa = ''.join(f'<div class="et__panneau" role="tabpanel" id="{u}-p{i}" aria-labelledby="{u}-o{i}"{" hidden" if i else ""}>'
                     f'<p class="etiquette">Étape {i + 1:02d}</p><h3 class="h3">{e(x["titre"])}</h3><p class="texte">{e(x["texte"])}</p></div>' for i, x in enumerate(etapes))
        il = (f'<div class="et__vue">{self._illu(illustration)}</div>' if illustration is not None else
              ''.join(f'<div class="et__vue" data-etape="{u}-p{i}"{" hidden" if i else ""}>{self._illu(x.get("illustration"))}</div>' for i, x in enumerate(etapes)))
        self.blocs.append(('section', f'<section class="grille-section" id="{u}">{self._entete(surtitre, titre, texte)}<div class="bande" aria-hidden="true"></div>'
            f'<div class="c et" data-anim{f' data-auto="{auto}" data-barre="{barre}"' if auto else ""}><div class="et__onglets" role="tablist" style="--n:{n}">{on}</div>'
            f'<div class="et__carte"><div class="et__texte">{pa}</div><div class="et__illu case--fermee">{il}</div></div></div><div class="bande" aria-hidden="true"></div></section>'))
        return self

    def cartes(self, id, titre, cartes, surtitre=None, texte=None, numeros=True):
        """Trois cartes texte à traits (étapes, avantages). cartes=[dict(titre, texte)]."""
        h = [f'<article class="carte" data-anim style="--i:{i}">' + (f'<p class="carte__num">{i + 1:02d}</p>' if numeros else '')
             + f'<h3 class="h3">{e(c["titre"])}</h3><p class="texte">{e(c["texte"])}</p></article>' for i, c in enumerate(cartes)]
        self._grille(id, self._entete(surtitre, titre, texte), h, 3)
        return self

    def faq(self, id, titre, questions, surtitre='Questions fréquentes', texte=None, contact=None, contact_bouton=None, avatars=(), appel=True):
        """FAQ (R7) : rails sur toute la section, trait sous l'en-tête, colonne de 946 px, la première question ouverte.
        Rangée du bas : avatars, phrase, un secondaire (contact_bouton) et l'appel principal (appel=True)."""
        self.faq_qr = list(questions)
        it = ''.join(f'<details class="faq__item"{" open" if i == 0 else ""}><summary>{e(q)}{CHEVRON}</summary>'
                     f'<div class="faq__reponse"><p>{e(r)}</p></div></details>' for i, (q, r) in enumerate(questions))
        av = ''.join(f'<img src="{a}" alt="">' for a in avatars)
        ct = ''
        if contact:
            ct = (f'<div class="faq__contact">{f"<div class=avatars>{av}</div>" if av else ""}<p>{e(contact)}</p>'
                  f'<div class="boutons">{self._secondaire(contact_bouton)}{self._principal() if appel else ""}</div></div>')
        self.blocs.append(('section', f'<section class="faq" id="{e(id)}">{self._entete(surtitre, titre, texte)}'
                                      f'<div class="trait" aria-hidden="true"></div>'
                                      f'<div class="faq__liste" data-anim>{it}{ct}</div><div class="trait" aria-hidden="true"></div></section>'))
        return self

    # -- article de blog (hero famille 5 « spécial » : pas de visuel, le contenu est le sujet ; voir ../../references/heros.md)
    def article(self, titre, chapo, categorie, auteur, date_iso, date_texte, lecture, contenu, fil=(('Blog', '#blog'),),
                maj_iso=None, maj_texte=None, image_partage=None, url=None):
        """Page d'article SEO. En-tête centré sous la nav (fil d'Ariane, catégorie, h1 unique, chapô, auteur · date · lecture),
        un seul trait plein dessous ; puis deux colonnes entre les rails : sommaire collant (généré depuis les h2) | texte
        de 680 px max. contenu = liste de blocs :
          ('h2', id, texte) · ('h3', texte) · ('p', html) · ('liste', [html…]) · ('etapes', [(titre, html)…])
          ('encadre', titre, html) · ('tableau', [entêtes], [[cellules]…]) · ('figure', illu_kit, légende)
          ('appel', titre, texte)  -> encart avec l'appel principal de la page (un seul par article)
        auteur = (nom, rôle, photo data URI ou None). Les textes 'p' acceptent <strong>, <em>, <a href>, jamais de style."""
        import json
        self.article_meta = dict(titre=titre, chapo=chapo, auteur=auteur[0], date=date_iso, maj=maj_iso or date_iso,
                                 image=image_partage, url=url, fil=fil, categorie=categorie)
        nom, role, photo = auteur
        av = f'<img src="{photo}" alt="">' if photo else f'<span>{e(nom[:1])}</span>'
        fil_html = ''.join(f'<li><a href="{e(l)}">{e(n)}</a></li>' for n, l in fil) + f'<li aria-current="page">{e(categorie)}</li>'
        maj = f' · <span>Mis à jour le <time datetime="{e(maj_iso)}">{e(maj_texte)}</time></span>' if maj_iso else ''
        tete = (f'<header class="art-tete"><nav class="fil" aria-label="Fil d’Ariane" data-anim><ol>{fil_html}</ol></nav>'
                f'<p class="badge" data-anim style="--i:1">{e(categorie)}</p>'
                f'<h1 class="h1" data-anim style="--i:2">{e(titre)}</h1><p class="chapo" data-anim style="--i:3">{e(chapo)}</p>'
                f'<div class="art-meta" data-anim style="--i:4"><span class="art-meta__av">{av}</span><span class="art-meta__qui">'
                f'<strong>{e(nom)}</strong><span>{e(role)}</span></span><span class="art-meta__info">'
                f'<time datetime="{e(date_iso)}">{e(date_texte)}</time> · <span>{e(lecture)} de lecture</span>{maj}</span></div></header>')
        som, corps, n_appel = [], [], 0
        for b in contenu:
            k = b[0]
            if k == 'h2':
                som.append(f'<li><a href="#{e(b[1])}">{e(b[2])}</a></li>')
                corps.append(f'<h2 id="{e(b[1])}">{e(b[2])}</h2>')
            elif k == 'h3':
                corps.append(f'<h3>{e(b[1])}</h3>')
            elif k == 'p':
                corps.append(f'<p>{b[1]}</p>')
            elif k == 'liste':
                corps.append('<ul>' + ''.join(f'<li>{x}</li>' for x in b[1]) + '</ul>')
            elif k == 'etapes':
                corps.append('<ol class="art-etapes">' + ''.join(f'<li><strong>{e(ti)}</strong><span>{x}</span></li>' for ti, x in b[1]) + '</ol>')
            elif k == 'encadre':
                corps.append(f'<aside class="art-encadre"><p class="art-encadre__titre">{e(b[1])}</p><p>{b[2]}</p></aside>')
            elif k == 'tableau':
                th = ''.join(f'<th scope="col">{e(x)}</th>' for x in b[1])
                tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in l) + '</tr>' for l in b[2])
                corps.append(f'<div class="art-tableau"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>')
            elif k == 'figure':
                corps.append(f'<figure class="art-figure"><div class="art-figure__case">{self._illu(b[1])}</div>'
                             f'<figcaption>{e(b[2])}</figcaption></figure>')
            elif k == 'appel':
                n_appel += 1
                assert n_appel == 1, 'un seul encart d’appel par article'
                corps.append(f'<aside class="art-appel"><p class="art-appel__titre">{e(b[1])}</p><p>{e(b[2])}</p>'
                             f'<div class="boutons">{self._principal()}</div></aside>')
            else:
                raise ValueError(f'bloc d’article inconnu : {k}')
        aside = (f'<aside class="art-som" aria-label="Sommaire"><p class="art-som__titre">Sommaire</p><ol>{"".join(som)}</ol>'
                 f'<div class="art-som__fin"><p>{e(nom)}</p><span>{e(role)}</span></div></aside>')
        self.blocs.append(('section', f'<article class="art"><div class="art-barre" aria-hidden="true"><i></i></div>{tete}'
                                      f'<div class="trait" aria-hidden="true"></div><div class="c art-corps">{aside}'
                                      f'<div class="art-texte">{"".join(corps)}</div></div><div class="trait" aria-hidden="true"></div></article>'))
        return self

    def _schema(self):
        """Données structurées (Article, fil d'Ariane, FAQ) pour le référencement."""
        import json
        m = getattr(self, 'article_meta', None)
        if not m:
            return ''
        g = [{'@type': 'BlogPosting', 'headline': m['titre'], 'description': m['chapo'], 'datePublished': m['date'],
              'dateModified': m['maj'], 'author': {'@type': 'Person', 'name': m['auteur']},
              'publisher': {'@type': 'Organization', 'name': self.marque}, 'inLanguage': self.langue}]
        if m['url']:
            g[0]['mainEntityOfPage'] = m['url']
        if m['image']:
            g[0]['image'] = m['image']
        el = [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': l} for i, (n, l) in enumerate(m['fil'])]
        el.append({'@type': 'ListItem', 'position': len(el) + 1, 'name': m['titre']})
        g.append({'@type': 'BreadcrumbList', 'itemListElement': el})
        if getattr(self, 'faq_qr', None):
            g.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}}
                                                         for q, r in self.faq_qr]})
        return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False).replace('</', '<\\/') + '</script>'

    def appel(self, titre, texte=None, surtitre=None, secondaire=None, decor=True):
        """Appel final (R8) : boîte sable de 505 px entre les rails, tuiles et lumières ; secondaire blanc + appel principal."""
        dec = ''
        if decor:
            a = lambda n: _data(os.path.join(ICI, 'assets', n))
            dec = (f'<div class="appel__decor" aria-hidden="true"><img class="tg" src="{a("appel-tuiles-g.svg")}" alt="">'
                   f'<img class="td" src="{a("appel-tuiles-d.svg")}" alt=""><img class="lg" src="{a("appel-lumiere-g.svg")}" alt="">'
                   f'<img class="ld" src="{a("appel-lumiere-d.svg")}" alt=""></div>')
        s = f'<p class="surtitre">{e(surtitre)}</p>' if surtitre else ''
        t = f'<p class="chapo">{e(texte)}</p>' if texte else ''
        self.blocs.append(('section', f'<section class="appel" id="appel"><div class="trait" aria-hidden="true"></div><div class="c appel__boite">{dec}<div class="entete" data-anim>{s}'
                                      f'<h2 class="h2">{e(titre)}</h2>{t}<div class="boutons">{self._secondaire(secondaire, "blanc")}'
                                      f'{self._principal()}</div></div></div><div class="trait" aria-hidden="true"></div></section>'))
        return self

    def html(self, fragment, separe=True):
        """Section libre déjà écrite en HTML propre (classes du système). Jamais d'absolu pour la mise en page."""
        self.blocs.append(('section', fragment))
        return self

    def pied(self, titre, description, colonnes, mentions, copyright, statut=None, lettre=None, actif=None, bouton=True):
        """Pied sombre (R9). colonnes={'Titre': [(texte, lien)]} : 3 au plus. lettre=(titre, phrase). actif : texte du
        lien en cours (blanc, barre bleue). bouton : l'appel principal en blanc sous la marque, comme la fiche."""
        if len(colonnes) > 3:
            raise ValueError('pied : 3 colonnes de liens au plus')
        let = ''
        if lettre:
            let = (f'<div class="lettre"><strong>{e(lettre[0])}</strong><p>{e(lettre[1])}</p>'
                   f'<form data-maquette><label class="sr" for="courriel">Votre e-mail</label>'
                   f'<input id="courriel" type="email" placeholder="Votre e-mail professionnel" required>'
                   f'<button class="btn btn--lueur" type="submit">S’abonner</button></form></div>')
        cols = ''.join(f'<div class="pied__col"><h3>{e(t)}</h3><ul>' + ''.join(
            f'<li><a href="{e(h)}"{" aria-current=page" if x == actif else ""}>{e(x)}</a></li>' for x, h in liens) + '</ul></div>'
                       for t, liens in colonnes.items())
        st = f'<p class="statut">{e(statut)}</p>' if statut else ''
        bt = self._principal(sorte='lueur') if bouton else ''
        ment = ''.join(f'<a href="{e(h)}">{e(t)}</a>' for t, h in mentions)
        self.pied_html = (
            f'<footer class="pied rails"><div class="c"><div class="pied__haut">'
            f'<p class="pied__titre">{e(titre)}</p>{let}</div><div class="pied__grille">'
            f'<div class="pied__marque"><a class="marque" href="#haut">{self._logo()}{e(self.marque)}</a><p>{e(description)}</p>{st}{bt}</div>'
            f'{cols}</div><div class="pied__bas"><p>{e(copyright)}</p><nav aria-label="Mentions">{ment}</nav></div>'
            f'<div class="pied__fond"></div></div></footer>')
        return self

    # -- sortie ----------------------------------------------------------------------------------
    def verifier(self):
        """Contrôles de la page : un h1, appel principal présent 2 à 4 fois, secondaires tous différents, pied présent."""
        corps = self.corps()
        n_h1 = corps.count('<h1')
        n_cta = corps.count('btn--principal') + corps.count(f'btn btn--lueur btn--icone" href="{e(self.cta[1])}')
        doublons = {s for s in self.secondaires if self.secondaires.count(s) > 1}
        pb = []
        if n_h1 != 1: pb.append(f'{n_h1} titres h1 (il en faut un)')
        if not 2 <= n_cta <= 5: pb.append(f'appel principal {n_cta} fois (2 à 5 : nav, hero, FAQ, appel final, pied)')
        if doublons: pb.append(f'boutons secondaires répétés : {doublons}')
        if not self.pied_html: pb.append('pas de pied de page')
        # dosage sur toute la page : des questions à se poser, pas des interdits (retours du 15/12)
        il = re.findall(r'<div class="illu-case.*?(?=<div class="illu-case|</section>|$)', corps, re.S)
        marque = sum('data-piece="pastille-de-marque"' in x for x in il); sur = sum('surligne-' in x for x in il)
        if marque > 1: pb.append(f'pastille de marque dans {marque} illustrations sur {len(il)} : la garder là où le produit est le sujet, au centre')
        if len(il) > 2 and sur > max(1, len(il) // 4): pb.append(f'surlignage dans {sur} illustrations sur {len(il)} : le garder là où un mot dans un long texte fait la preuve')
        return pb

    def corps(self):
        """Comme les fiches posées par page.py : chaque section porte ses propres traits ; entre deux sections, un vide
        de 120 px (--espace) ; un séparateur posé à la main (separateur) remplace ce vide. Un vide aussi avant le pied."""
        out, b = [], self.blocs
        for i, bloc in enumerate(b):
            if bloc[0] == 'sep':
                out.append(bloc[1]); continue
            if i and b[i - 1][0] == 'section':
                out.append('<div class="espace" aria-hidden="true"></div>')
            out.append(bloc[1])
        fin = '<div class="espace" aria-hidden="true"></div>' if self.pied_html else ''
        return f'{self.nav_html}<main class="page">{"".join(out)}{fin}</main>{self.pied_html}'

    def page(self):
        css = open(os.path.join(KIT, 'kit.css'), encoding='utf8').read()
        css = kit.css_autonome(css)       # polices intégrées + classes des illustrations (.illu …)
        sc = open(os.path.join(ICI, 'site.css'), encoding='utf8').read()
        css += '\n' + re.sub(r'url\("assets/([^"]+)"\)', lambda m: f'url("{_data(os.path.join(ICI, "assets", m.group(1)))}")', sc)
        js = open(os.path.join(ICI, 'site.js'), encoding='utf8').read()
        js = open(os.path.join(KIT, 'anim.js'), encoding='utf8').read() + js      # illustrations animées
        desc = f'<meta name="description" content="{e(self.description)}">' if self.description else ''
        return (f'<!DOCTYPE html><html lang="{self.langue}"><head><meta charset="utf-8">'
                f'<meta name="viewport" content="width=device-width, initial-scale=1">{desc}<title>{e(self.titre_page)}</title>{self._tete_seo()}'
                f'<style>{css}</style></head><body>{self.corps()}<script>{js}</script></body></html>')

    def _tete_seo(self):
        m = getattr(self, 'article_meta', None)
        if not m:
            return ''
        can = f'<link rel="canonical" href="{e(m["url"])}">' if m['url'] else ''
        img = f'<meta property="og:image" content="{e(m["image"])}">' if m['image'] else ''
        return (f'{can}<meta property="og:type" content="article"><meta property="og:title" content="{e(m["titre"])}">'
                f'<meta property="og:description" content="{e(self.description or m["chapo"])}">{img}'
                f'<meta property="article:published_time" content="{e(m["date"])}"><meta name="twitter:card" content="summary_large_image">'
                + self._schema())

    def ecrire(self, chemin):
        pb = self.verifier()
        if pb: print('À revoir :', '; '.join(pb))
        os.makedirs(os.path.dirname(os.path.abspath(chemin)), exist_ok=True)
        open(chemin, 'w', encoding='utf8').write(self.page())
        return chemin

    def captures(self, dossier, largeurs=(1440, 900, 390)):
        """Captures pleine page aux largeurs voulues, animations montrées : <dossier>/page-<l>.png.
        Playwright émule la vraie largeur (Chrome sans tête refuse une fenêtre de moins de ~500 px)."""
        f = self.ecrire(os.path.join(tempfile.mkdtemp(), 'index.html'))
        t = open(f, encoding='utf8').read().replace('<html lang', '<html data-capture lang')
        t = t.replace('</style>', '[data-capture] [data-anim],[data-capture] .lettres .l{opacity:1!important;transform:none!important;filter:none!important}</style>')
        open(f, 'w', encoding='utf8').write(t)
        os.makedirs(dossier, exist_ok=True)
        sortie = []
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='chrome')
            for l in largeurs:
                pg = nav.new_page(viewport={'width': l, 'height': 900}, reduced_motion='reduce')
                pg.goto('file:///' + f.replace(os.sep, '/')); pg.wait_for_timeout(400)
                deborde = pg.evaluate('document.documentElement.scrollWidth - innerWidth')
                if deborde > 0: print(f'{l} px : la page déborde de {deborde} px en largeur')
                png = os.path.join(dossier, f'page-{l}.png'); pg.screenshot(path=png, full_page=True); sortie.append(png)
            nav.close()
        return sortie
