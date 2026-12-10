"""Construit la landing Tacito (10/12) avec la banque de sections web (mise-en-page, phase B en page web).

    python construire.py            # page.html + page.png ; illustrations prises dans illustrations/<n°>.html si le fichier existe
    python construire.py --vide     # sans emplacements gris : les calques d'illustration encore vides restent vides

Contenu : contenu.md (textes passés par id de calque). Rien n'est refait à la main : chaque section vient de
web/sections/<code>.html via page.py ; les icônes sont des Heroicons (kit.Illu.icone) posées dans le calque
de l'icône d'origine ; un emplacement sans illustration est vidé et marqué d'un aplat gris nommé (phase B).
"""
import os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.expanduser('~/.claude/skills/mise-en-page/web')
sys.path.insert(0, WEB)
import page   # noqa: E402
import kit    # noqa: E402  (chargé par page.py)

ILLUS = os.path.join(ICI, 'illustrations')
VIDE = '--vide' in sys.argv

# n° -> (section, calque, largeur, hauteur)
EMPLACEMENTS = {
    '02-A': ('R2', '6182:309', 754, 612),
    '03-A': ('L24', '6182:6294', 570, 395),
    '03-B': ('L24', '6182:6399', 570, 395),
    '04-A': ('L10', '6182:1416', 568, 398),
    '04-B': ('L10', '6182:1481', 568, 398),
    '04-C': ('L10', '6182:1805', 568, 398),
    '04-D': ('L10', '6182:5112', 568, 398),
    '05-A': ('L20', '6182:6182', 569, 442),
    '07-A': ('L15', '6182:5991', 569, 597),
}


def emplacement(n):
    """L'illustration finale si elle existe, sinon un emplacement gris nommé (ou rien avec --vide)."""
    code, calque, w, h = EMPLACEMENTS[n]
    f = os.path.join(ILLUS, n + '.html')
    if os.path.exists(f):
        return f
    e = kit.Illu(w, h, nom=f'Emplacement {n}')
    if not VIDE:
        e.html(f'<div class="p" data-calque="Emplacement" style="left:0;top:0;width:{w}px;height:{h}px;'
               f'background:var(--da-squelette);border:1px dashed var(--da-trait);border-radius:12px"></div>')
        x = w - 220 if n == '03-B' else 24   # 03-B : l'étiquette « Après » couvre le coin gauche
        e.texte(f'Illustration · {w} × {h} · {n}', x, 20, role='secondaire')
    return e


def illus(code):
    return {cal: emplacement(n) for n, (c, cal, w, h) in EMPLACEMENTS.items() if c == code}


def icone(code, calque, nom, taille):
    """Heroicon au trait, de la couleur de l'icône d'origine de la fiche, à la taille du calque."""
    svg = os.path.join(WEB, 'sections', 'sous', calque.replace(':', '-') + '.svg')
    m = re.search(r'(?:stroke|fill)="(#[0-9A-Fa-f]{6})"', open(svg, encoding='utf8').read()) if os.path.exists(svg) else None
    couleur = m.group(1).upper() if m else '#4FB4F2'
    return kit.Illu(taille, taille, nom=f'icône {nom}').icone(nom, 0, 0, taille, couleur)


def icones(code, liste, taille):
    return {cal: icone(code, cal, nom, taille) for cal, nom in liste}


ESPACE = 120  # vide entre deux sections (grille-et-items.md : 110 à 150)

p = page.Page('Tacito')

# 01 · Navigation
p.section('R1', textes={
    '6182:223': 'Tacito', '6182:225': 'Méthode', '6182:226': 'Registre', '6182:227': 'Questions',
    '6182:228': 'Contact', '6182:230': 'Demander une démo'})

# 02 · Hero
p.section('R2', textes={
    '6182:306': 'Nouveau : la lettre de résiliation préremplie',
    '6182:298': 'Plus aucun contrat ne se renouvelle sans vous.',
    '6182:299': 'Tacito lit vos contrats, repère chaque date de préavis et prévient la bonne personne à temps. '
                'Vous choisissez : garder, renégocier ou résilier.',
    '6182:301': 'Ajouter mes contrats', '6182:337': 'Léa', '6182:342': 'Hugo'},
    illustrations=illus('R2'))
p.espace(ESPACE)

# 03 · Avant / après
p.section('L24', textes={
    '6182:6284': 'Constat', '6182:6285': 'Vos contrats vivent\nun peu partout',
    '6182:6392': 'Avant', '6182:6486': 'Après',
    '6182:6382': 'Des dates que personne ne voit',
    '6182:6383': 'Les PDF dorment dans les mails, et le contrat\nrepart pour un an au même prix.',
    '6182:6474': 'Un registre qui prévient à temps',
    '6182:6475': 'Chaque contrat a sa date limite, son responsable\net son rappel, au même endroit.'},
    illustrations=illus('L24'))
p.espace(ESPACE)

# 04 · Bénéfices
p.section('L10', textes={
    '6182:1411': 'Bénéfices', '6182:1412': 'Fini les renouvellements\nsurprises',
    '6182:1475': 'Alertes', '6182:1477': 'Prévenu avant la date limite',
    '6182:1478': 'Tacito calcule la date de préavis de chaque contrat et vous prévient assez tôt pour avoir le choix.',
    '6182:1798': 'Dépenses', '6182:1800': 'Chaque euro à sa place',
    '6182:1801': "Le montant annuel de chaque contrat s'affiche par fournisseur, par équipe et par date d'échéance.",
    '6182:5106': 'Équipe', '6182:5108': 'Un responsable par contrat',
    '6182:5109': "Chaque contrat a son responsable. S'il quitte l'entreprise, ses contrats passent à quelqu'un d'autre.",
    '6182:5220': 'Décision', '6182:5222': 'Le temps de renégocier',
    '6182:5223': "Prévenu tôt, vous comparez les offres et appelez le fournisseur avant qu'il soit trop tard."},
    illustrations={**illus('L10'), **icones('L10', [('6182:1470', 'bell'), ('6182:1794', 'banknotes'),
                                                     ('6182:5100', 'user-group'), ('6182:5212', 'scale')], 16)})
p.espace(ESPACE)

# 05 · Méthode
p.section('L20', textes={
    '6182:6126': 'En 4 étapes', '6182:6127': "Du PDF oublié\nà l'alerte utile",
    '6182:6128': 'Vous déposez vos contrats, Tacito lit les dates,\nvous validez, et les rappels partent seuls.',
    '6182:6138': 'Déposer', '6182:6145': 'Vérifier', '6182:6157': 'Assigner', '6182:6166': 'Décider',
    '6182:6172': 'étape 01', '6182:6174': 'Déposez\nvos contrats',
    '6182:6175': 'Glissez vos PDF ou transférez-les par e-mail :\nTacito relève dates, montant et fournisseur.',
    '6182:6177': 'Voir une démo'},
    illustrations={**illus('L20'), **icones('L20', [('6182:6134', 'arrow-up-tray'), ('6182:6141', 'check-badge'),
                                                     ('6182:6148', 'user-plus'), ('6182:6160', 'scale')], 18)})
p.espace(ESPACE)

# 06 · Bannière
p.section('L61', textes={
    '6182:9338': 'Retrouvez vos dates cachées',
    '6182:9339': 'Déposez dix contrats et voyez tout de suite lesquels arrivent bientôt à échéance.',
    '6182:9341': 'Commencer'})
p.espace(ESPACE)

# 07 · Registre (rangée de chiffres et sa bande masquées : la section s'arrête à 597)
p.section('L15', textes={
    '6182:5951': 'Registre', '6182:5953': 'Tous vos contrats,\nune seule liste',
    '6182:5954': 'Logiciels, assurances, locations, maintenance :\nchaque engagement est rangé et suivi.',
    '6182:5956': 'Voir un exemple', '6182:5974': 'Import sans ressaisie',
    '6182:5976': 'Vos PDF et vos tableurs actuels entrent tels quels',
    '6182:5983': 'Accès réglé équipe par équipe', '6182:5989': 'Filtres par échéance'},
    masquer=['6182:6091', '6182:6084'],
    styles={'6182:5955': 'width:auto !important'},   # le bouton suit son texte (plus long que « Get Started »)
    illustrations={**illus('L15'), **icones('L15', [('6182:5971', 'puzzle-piece'), ('6182:5979', 'shield-check'),
                                                     ('6182:5986', 'funnel')], 20)})
p.espace(597 - 744)   # la partie masquée (147) ne compte pas
p.espace(ESPACE)

# 08 · Questions
p.section('R7', textes={
    '6182:725': 'Ce que vous vous demandez\nsans doute déjà',
    '6182:726': 'La lecture des dates, les alertes, les données :\nles réponses courtes avant de vous lancer.',
    '6182:731': 'Tacito lit-il vraiment tous mes contrats ?',
    '6182:732': 'Il propose les dates, le montant et le préavis qu\'il trouve dans chaque PDF. Une personne '
                'les relit et les valide avant le premier rappel : rien ne part sans vérification.',
    '6182:735': 'Faut-il changer nos outils ?', '6182:738': 'Qui voit le montant de nos contrats ?',
    '6182:741': 'Comment le responsable est-il choisi ?', '6182:744': 'Et si la date de préavis est déjà passée ?',
    '6182:747': "Tacito convient-il aux baux et à l'énergie ?",
    '6182:753': 'Une autre question ? Écrivez-nous, on vous répond.',
    '6182:756': 'Voir une démo', '6182:761': 'Nous écrire'},
    masquer=['6182:764', '6182:765', '6182:766', '6182:767'],
    styles={'6182:725': 'left:370px !important;width:700px !important'})   # titre plus long que l'original : boîte élargie, toujours centrée
p.espace(ESPACE)

# 09 · Appel final
p.section('R8', textes={
    '6194:1531': 'Premier pas', '6194:1533': 'Le prochain préavis\nne passera pas',
    '6194:1534': 'Déposez vos contrats en cours : Tacito vous montre\nles prochaines dates limites à surveiller.',
    '6194:1537': 'Voir une démo', '6194:1539': 'Commencer'})
p.espace(ESPACE)

# 10 · Pied de page
p.section('R9', textes={
    '6182:830': 'Vos échéances,\nenfin sous les yeux.', '6182:831': 'Le mémo des échéances',
    '6182:832': 'Un conseil achats par mois, pour mieux renégocier.',
    '6182:845': 'Tacito', '6182:846': 'Le registre des contrats qui\nprévient avant le préavis.',
    '6182:856': 'Demander une démo',
    '6182:858': 'Alertes', '6182:859': 'Registre des contrats', '6182:860': 'Dépenses', '6182:861': 'Responsables',
    '6182:862': 'Lettres de résiliation', '6182:863': 'Import des contrats', '6182:864': 'Méthode',
    '6182:866': 'Guide des préavis', '6182:867': 'Modèles de lettres', '6182:869': 'Questions fréquentes',
    '6182:871': 'Nous écrire', '6182:874': 'Équipe', '6182:882': '© 2026 Tacito'},
    masquer=['6182:850', '6182:847', '6182:851'])

if __name__ == '__main__':
    p.ecrire(os.path.join(ICI, 'page.html'))
    p.rendu(os.path.join(ICI, 'page.png'))
    print('hauteur', p.y, '·', [(n, 'illustration' if isinstance(emplacement(n), str) else 'emplacement')
                                 for n in EMPLACEMENTS])
