"""Quiz 3 : variantes d'animation. Chaque scène = une fonction qui rend une kit.Illu de 400 × 250."""
import sys, os
sys.path.insert(0, os.path.expanduser('~/.claude/skills/illustrateur/web')); import kit
BLEU, VERT, ORANGE, VIOLET = '#4FB4F2', '#26E891', '#F0803C', '#9747FF'
W, H = 400, 250

def S(boucle=2.5, w=W, h=H):
    il = kit.Illu(w, h); il.boucle = boucle; return il
def carte(il, x, y, l, h, contenu, plus=''):
    il.html(f'<div class="p carte" style="left:{x}px;top:{y}px;width:{l}px;height:{h}px;display:flex;align-items:center;gap:12px;padding:0 16px;font-size:16px;{plus}">{contenu}</div>'); return il

# 1. le courant dans un lien
COUDE = 'M96 80H190Q204 80 204 94V151Q204 165 218 165H300'
def lien(sorte, couleur, **k):
    il = S(0 if sorte != 'trace' else 2); il.courant(COUDE, couleur, sorte, t=.2, duree=1.5, repos=1, boucle=sorte != 'trace', **k)
    il.rond('gmail', 48, 56, 48); il.carre('inbox', 296, 141, 48); return il
# 2. quand le courant arrive
def arrivee(sorte):
    il = S(2); il.courant('M100 125H280', VERT, 'electrique', t=.2, duree=1.1, boucle=False); il.rond('shopify', 52, 101, 48)
    if sorte == 'tour': il.contour(272, 93, 64, 64, 32, VERT, t=1.15, duree=.8)
    if sorte == 'arc': il.contour(272, 93, 64, 64, 32, VERT, t=1.15, duree=.7, part=45)
    if sorte == 'onde':
        with il.temps('pulse', t=1.15, centre=(304, 125)): il.html(f'<div class="p" style="left:272px;top:93px;width:64px;height:64px;border-radius:50%;background:{VERT}55"></div>')
    if sorte == 'presse':
        with il.temps('presse', t=1.15, centre=(304, 125)): il.rond('gmail', 280, 101, 48)
    else: il.rond('gmail', 280, 101, 48)
    return il
# 3. rythme
def rythme(duree, repos, boucle=True):
    il = S(0 if boucle else 5); il.courant('M100 125H300', BLEU, 'segment', t=.2, duree=duree, repos=repos, boucle=boucle)
    il.rond('whatsapp', 52, 101, 48); il.carre('inbox', 296, 101, 48); return il
# 4. fusion de plusieurs outils
def fusion(sorte):
    il = S({'ensemble': 0, 'tour': 0, 'electrique': 2, 'reste': 2.5}[sorte]); L = ['shopify', 'whatsapp', 'instagram', 'gmail']; Y = [32, 94, 156, 218]
    for i, y in enumerate(Y):
        bras = f'M74 {y}C150 {y} 140 125 206 125'; plein = bras + 'H300'
        if sorte == 'ensemble': il.courant(bras, BLEU, t=.2, duree=1.1, repos=2)
        if sorte == 'tour': il.courant(plein, BLEU, t=.2 + i * .9, duree=1.3, repos=2.3)
        if sorte == 'electrique': il.courant(bras, VERT, 'segment', t=.2, duree=1, boucle=False)
        if sorte == 'reste': il.courant(plein, BLEU, 'trace', t=.2 + i * .6, duree=.9, boucle=False)
    if sorte == 'ensemble': il.courant('M206 125H300', BLEU, t=1.1, duree=.8, repos=2.3, epaisseur=2.5, longueur=60)
    if sorte == 'electrique':
        il.courant('M206 125H300', VERT, 'electrique', t=1, duree=.9, boucle=False, longueur=50); il.contour(292, 89, 72, 72, 36, VERT, t=1.65, duree=.8)
    for n, y in zip(L, Y): il.rond(n, 34, y - 20, 40)
    il.piece('pastille-de-marque', 276, 97); return il
# 6. un état change
def etat(sorte):
    il = S(2); av, ap = il.tag('En cours', 'gris-en-cours'), il.tag('Réglé')
    if sorte == 'pop': t = il.bascule(av, ap, 1.3)
    elif sorte == 'rouleau': t = (f'<div style="height:28px;width:96px;overflow:hidden;position:relative;direction:rtl"><div data-a="deplace" data-dy="36" data-t="1.3" data-d=".6" style="position:absolute;right:0;direction:ltr;top:-36px;display:flex;flex-direction:column;align-items:flex-end">'
                                  f'<div style="height:36px">{av}</div><div style="height:28px">{ap}</div></div></div>')
    else: t = f'<span style="display:inline-flex;align-items:center;gap:8px;font-size:14px;color:#333"><span style="width:24px;height:24px"></span>Réglé</span>'
    carte(il, 30, 93, 340, 64, f'<span style="width:38px"></span><span>Camille Roux</span><span style="margin-left:auto">{t}</span>'); il.avatar(2, 42, 106, 38)
    if sorte == 'coche':
        il.html(f'<div class="p" style="left:290px;top:113px;width:24px;height:24px;border-radius:50%;background:#EEEAE6"></div>')
        with il.temps('pop', t=1.2, centre=(302, 125)): il.html(f'<div class="p" style="left:290px;top:113px;width:24px;height:24px;border-radius:50%;background:{BLEU}"></div>')
        il.courant('M297 125.500L300.500 129L307.500 121.500', '#FFFFFF', 'trace', t=1.45, duree=.4, boucle=False, base=None, epaisseur=2)
    return il
# 7. une liste arrive
def liste(sorte):
    il = S(2.5)
    for i, (a, n, m) in enumerate(((2, 'Camille Roux', 'Où est mon plaid ?'), (0, 'Hugo Martin', 'Échanger ma chemise'), (1, 'Mehdi Benali', 'Renvoyer le tablier'))):
        y = 25 + i * 69; ef, t, kw = {'monte': ('monte', .3 + i * .35, {}), 'net': ('net', .3, {}), 'cote': ('glisse', .3 + i * .35, dict(dx=-40))}[sorte]
        with il.temps(ef, t=t, **kw):
            carte(il, 40, y, 320, 59, f'<span style="width:36px"></span><span>{n}<br><span style="font-size:13.5px;color:#777">{m}</span></span>', 'line-height:1.35;'); il.avatar(a, 52, y + 11, 36)
    return il
# 8. un chiffre avance
def chiffre(sorte):
    il = S(2); N = [14, 18, 22, 26, 30]; st = 'font-size:60px;line-height:64px;font-weight:600;letter-spacing:-.03em;font-variant-numeric:tabular-nums'
    if sorte == 'flou': n = f'<div style="{st}">' + il.bascule('14', '30', 1) + '</div>'
    else: n = f'<div style="height:64px;width:76px;overflow:hidden;position:relative;-webkit-mask:linear-gradient(transparent,#000 28%,#000 72%,transparent);mask:linear-gradient(transparent,#000 28%,#000 72%,transparent);{st}"><div data-a="deplace" data-dy="{64 * (len(N) - 1)}" data-t=".8" data-d="1.4" style="position:absolute;left:0;top:{-64 * (len(N) - 1)}px">' + ''.join(f'<div style="height:64px">{v}</div>' for v in N) + '</div></div>'
    il.html(f'<div class="p" style="left:0;top:{70 if sorte == "reglette" else 93}px;width:400px;display:flex;justify-content:center;align-items:baseline;gap:8px">{n}<span style="font-size:20px;color:#777">jours</span></div>')
    if sorte == 'reglette':
        il.html('<div class="p" style="left:60px;top:168px;width:280px;height:8px;border-radius:8px;background:#E6E0DA;overflow:hidden"><div data-a="deplace" data-dx="-120" data-t=".8" data-d="1.4" style="width:170px;height:8px;border-radius:8px;background:%s"></div></div>' % VIOLET)
        with il.temps('deplace', t=.8, d=1.4, dx=-120): il.html('<div class="p" style="left:217px;top:159px;width:26px;height:26px;border-radius:50%;background:#fff;box-shadow:0 2px 6px rgba(74,58,41,.3),0 0 0 1px rgba(74,58,41,.08)"></div>')
    return il
# 9. une réponse arrive
def reponse(sorte):
    il = S(2.5); b = 'border-radius:18px;padding:12px 16px;font-size:16px;line-height:1.4;'
    il.html(f'<div class="p" style="right:30px;top:40px;{b}background:#E9E4DF">Où est mon plaid ?</div>')
    txt = 'Il arrive demain, Camille.'; st = f'left:30px;top:118px;{b}background:#fff;box-shadow:var(--ombre-rangee)'
    if sorte == 'points':
        with il.temps('fond', t=.4, d=.3), il.temps('sort', t=1.4, d=.2, dy=0): il.html(f'<div class="p" style="{st};display:flex;gap:5px;align-items:center;height:46px">' + '<i style="width:7px;height:7px;border-radius:50%;background:#A9A29B"></i>' * 3 + '</div>')
        with il.temps('monte', t=1.6, dy=8, d=.5): il.html(f'<div class="p" style="{st}">{txt}</div>')
    elif sorte == 'lettres':
        with il.temps('fond', t=.4, d=.3): il.html(f'<div class="p" style="{st};white-space:pre"><span data-frappe=".04" data-t=".6">{txt}</span></div>')
    else:
        with il.temps('pop', t=.6, centre=(40, 165)): il.html(f'<div class="p" style="{st}">{txt}</div>')
    return il
# 10. la décision
def decision(sorte):
    il = S(2.5); t = 1.5 if sorte == 'curseur' else 1
    carte(il, 40, 45, 320, 150, '', ''); il.avatar(3, 58, 63, 40)
    il.html('<div class="p" style="left:110px;top:63px;font-size:16px;line-height:1.3">Jeanne Morel<br><span style="font-size:13.5px;color:#777">Retour après 35 jours</span></div>')
    bt = 'display:grid;place-items:center;width:136px;height:42px;border-radius:30px;font-size:15px'
    il.html(f'<div class="p" style="left:208px;top:133px;{bt};background:#F1EDE9">Refuser</div>')
    with il.temps('presse', t=t, centre=(126, 154)):
        il.html(f'<div class="p" style="left:58px;top:133px;{bt};background:#1A1A1A;color:#fff;overflow:hidden">'
                + (f'<span data-a="remplit" data-t="{t}" data-d=".7" style="position:absolute;inset:0;background:{BLEU}"></span>' if sorte == 'remplit' else '')
                + f'<span style="position:relative">{il.bascule("Accepter", "Accepté", t + (.7 if sorte == "remplit" else .3))}</span></div>')
    if sorte == 'curseur':
        with il.temps('glisse', t=.3, d=1.1, dx=130, dy=70): il.piece('curseur-nomme', 168, 160, textes={'Hugo': 'Vous'})
    return il
# 11. après l'histoire
def apres(sorte):
    il = S(2 if sorte == 'boucle' else 0); il.courant('M96 125H250', BLEU, t=.2, duree=1.1, repos=2, boucle=sorte == 'courant')
    il.rond('gmail', 48, 101, 48)
    with il.temps('pop', t=1.1, centre=(310, 125)): il.html(f'<div class="p" style="left:246px;top:106px">{il.tag("Réponse envoyée", "bleu-coche", 1.6)}</div>')
    return il

# (id, question, précision, [(lettre, nom, scène, options)])
Q = [
 ('courant', 'Le courant qui passe dans un lien', 'Deux choses sont branchées, quelque chose circule.', [
   ('Lueur bleue qui glisse', lien('segment', BLEU)), ('Fil électrique vert, comme dans ta banque', lien('electrique', VERT)), ('Point qui voyage', lien('perle', ORANGE)), ('Trait qui se dessine et reste', lien('trace', VIOLET))]),
 ('arrivee', 'Quand le courant arrive sur l’outil', 'Le moment où la connexion est faite.', [
   ('Le contour s’allume en entier', arrivee('tour')), ('Un arc seulement, comme ta tuile Gmail', arrivee('arc')), ('Une onde qui s’efface', arrivee('onde')), ('L’icône s’enfonce un peu', arrivee('presse'))]),
 ('rythme', 'Le rythme du courant', 'Pour un lien qui reste à l’écran.', [
   ('Lent, avec des pauses', rythme(1.8, 2)), ('Rapide, sans pause', rythme(.8, .1)), ('Un seul passage, puis plus rien', rythme(1.4, 0, False))]),
 ('fusion', 'Plusieurs outils qui se rejoignent', 'La fusion vers le produit.', [
   ('Tous ensemble, puis un seul courant', fusion('ensemble')), ('Chacun son tour', fusion('tour')), ('Ils fusionnent en courant électrique', fusion('electrique')), ('Les traits se colorent et restent', fusion('reste'))]),
 ('onglets', 'Brancher, Régler, Laisser faire : la progression', 'Les onglets avancent seuls toutes les 5 secondes. Un clic et ils s’arrêtent.', [
   ('Un trait sous l’onglet', 'bas'), ('L’onglet se remplit', 'fond'), ('Un anneau autour de l’icône', 'icone')]),
 ('etat', 'Un état qui change', '« En cours » devient « Réglé ».', [
   ('Le nouveau tag apparaît', etat('pop')), ('Le tag roule vers le haut', etat('rouleau')), ('La coche se dessine', etat('coche'))]),
 ('liste', 'Une liste qui arrive', '', [('L’une après l’autre, par le bas', liste('monte')), ('D’un coup, du flou au net', liste('net')), ('L’une après l’autre, par le côté', liste('cote'))]),
 ('chiffre', 'Un chiffre qui change', '', [('Les nombres défilent', chiffre('rouleau')), ('Défile avec la réglette', chiffre('reglette')), ('Remplacé d’un coup', chiffre('flou'))]),
 ('reponse', 'Une réponse qui arrive', '', [('Trois points, puis la réponse', reponse('points')), ('Elle s’écrit lettre par lettre', reponse('lettres')), ('La bulle apparaît', reponse('pop'))]),
 ('decision', 'Une décision prise', '', [('Le curseur vient cliquer', decision('curseur')), ('Le bouton s’enfonce seul', decision('seul')), ('Le bouton se remplit de bleu', decision('remplit'))]),
 ('apres', 'Une fois l’histoire finie', 'Que fait l’illustration quand tu restes devant ?', [
   ('Tout recommence', apres('boucle')), ('Elle s’arrête, seul le courant continue', apres('courant')), ('Elle s’arrête, et rejoue au survol', apres('survol'))]),
]
