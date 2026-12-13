"""Styles DA du fichier Figma (relevés par get_styles le 08/12/2026) -> variables CSS de kit.css."""
C = {  # couleurs DA/…
 'sable-fond': '#F7F5F3', 'sable-creux': '#F3F0ED', 'sable-fonce': '#EFEBE7', 'trait': '#D6D0C8', 'cable': '#CECBCA',
 'squelette': '#ECE7E1', 'encre': '#1A1A1A', 'texte': '#595959', 'texte-secondaire': '#707070', 'bleu': '#4FB4F2',
 'bleu-tag': '#01A3E3', 'vert-curseur': '#22B45E', 'pastel-orange': '#F6DCC4', 'pastel-bleu': '#D6E0F5',
 'pastel-violet': '#E3DAF3', 'pastel-rose': '#F1D9D9', 'rouge-pale': '#FBE4E1', 'gris-icone': '#333333', 'blanc': '#FFFFFF'}
def r(c, a): return f'rgba({round(c[0]*255)},{round(c[1]*255)},{round(c[2]*255)},{round(a,4)})'
BRUN, PIL, BLEU, GRIS = (.3765, .2549, .1412), (.4078, .3529, .2902), (.0314, .2613, .4023), (.5608, .5608, .5608)
NUIT = (.0431, .1098, .2902)
O = {
 'carte-flottante': [(0, 10, 22, 0, r(BRUN, .1412)), (0, 41, 41, 0, r(BRUN, .1216)), (0, 91, 55, 0, r(BRUN, .0706)), (0, 163, 65, 0, r(BRUN, .0196))],
 'rangee': [(0, 25.9, 25.9, -12.95, r(NUIT, .0392)), (0, 6.48, 6.48, -3.24, r(NUIT, .0392)), (0, 12.95, 12.95, -6.48, r(NUIT, .0392)),
            (0, 3.24, 3.24, -1.62, r(NUIT, .0392)), (0, 1.08, 1.08, -.54, r(NUIT, .0392)), (0, 0, 0, 1.08, r((.0039, .2784, 1), .0392))],
 'pilule': [(0, 10, 22, 0, r(PIL, .4118)), (0, 41, 41, 0, r(PIL, .3608)), (0, 92, 55, 0, r(PIL, .2118)), (0, 163, 65, 0, r(PIL, .0588))],
 'pastille-de-marque': [(0, 1, 1, 0, r(BLEU, .251)), (0, 3, 3, 0, r(BLEU, .149)), (0, 5, 5, 0, r(BLEU, .051))],
 'jointure': [(0, 0, 1, 0, r(GRIS, .102)), (0, 1, 1, 0, r(GRIS, .0902)), (0, 3, 2, 0, r(GRIS, .051)), (0, 5, 2, 0, r(GRIS, .0118))],
 'curseur': [(1, 2, 2.5, 0, r((0, 0, 0), .2902)), (4, 8, 4, 0, r((0, 0, 0), .251)), (8, 17, 5.5, 0, r((0, 0, 0), .149))],
 'etiquette': [(0, 6, 14, 0, r((.102, .102, .102), .1608))],
 'relief-socle': [(0, 4.8, 5.65, 0, r((.8471, .8118, .7725), 1)), (0, 4.8, 0, 0, r((.8, .749, .698), 1)), (0, 4.24, 0, 0, r((.8863, .8588, .8314), 1)),
                  (0, 3.53, 0, 0, r((.8941, .8706, .8431), 1)), (0, 2.83, 0, 0, r((.9059, .8784, .8549), 1)), (0, 1.41, 0, 0, r((.9451, .9294, .9176), 1)),
                  (0, .71, 0, 0, r((.9529, .9412, .9294), 1)), ('inset', 0, .71, 0, 0, r((.9686, .9608, .9529), 1))],
 'relief-creux': [('inset', -1.84, -1.84, 4.3, 0, 'rgba(255,255,255,1)'), ('inset', 1.84, 1.84, 4.3, 0, r((.5333, .5882, .6392), .5804))],
}
TEXTES = {  # rôles (Inter Tight Medium partout, R32 ; tailles des styles DA/Texte)
 'titre-ligne': ("'Inter Tight'", 500, 14, 'normal', 0, 'encre'), 'secondaire': ("'Inter Tight'", 500, 11, 'normal', 0, 'texte-secondaire'),
 'micro': ("'Inter Tight'", 500, 9.5, 'normal', 0, 'texte'), 'chiffre-cle': ("'Inter Tight'", 600, 34, 'normal', -.03, 'encre'),
 'mono': ("'DM Mono', monospace", 500, 10, 'normal', 0, 'texte')}

def ombre(lst):
    out = []
    for o in lst:
        ins = o[0] == 'inset'
        x, y, b, s, c = o[1:] if ins else o
        out.append(f"{'inset ' if ins else ''}{x}px {y}px {b}px {s}px {c}")
    return ', '.join(out)

def css(polices='polices'):
    l = [f"@font-face{{font-family:'Inter Tight';src:url('{polices}/InterTight-VariableFont_wght.ttf') format('truetype');font-weight:100 900;font-display:block}}",
         f"@font-face{{font-family:'Inter';src:url('{polices}/InterVariable.ttf') format('truetype');font-weight:100 900;font-display:block}}",
         # DM Mono et Switzer : utilisées si installées ou déposées dans polices/ (sinon repli : mono système, Inter)
         f"@font-face{{font-family:'DM Mono';src:local('DM Mono Medium'),local('DMMono-Medium'),url('{polices}/DMMono-Medium.ttf') format('truetype');font-weight:500;font-display:block}}",
         f"@font-face{{font-family:'DM Mono';src:local('DM Mono'),local('DMMono-Regular'),url('{polices}/DMMono-Regular.ttf') format('truetype');font-weight:400;font-display:block}}",
         f"@font-face{{font-family:'Switzer';src:local('Switzer Variable'),local('Switzer'),url('{polices}/Switzer-Variable.ttf') format('truetype');font-weight:100 900;font-display:block}}",
         ':root{'] + [f'  --da-{k}:{v};' for k, v in C.items()] + [f'  --ombre-{k}:{ombre(v)};' for k, v in O.items()] + ['}']
    l += ['/* Une illustration = un cadre à la taille de l\'emplacement ; tout dedans est en position absolue, en px Figma. */',
          '.illu{position:relative;overflow:visible;font-family:\'Inter Tight\',sans-serif;font-weight:500;color:var(--da-encre);-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}',
          '.illu *{box-sizing:border-box}', '.illu .p{position:absolute}', '.illu img{display:block;max-width:none}',
          '.illu .t{margin:0}']
    for k, (f, w, s, lh, ls, col) in TEXTES.items():
        l.append(f'.illu .t-{k}{{font-family:{f};font-weight:{w};font-size:{s}px;line-height:{lh};letter-spacing:{ls}em;color:var(--da-{col})}}')
    l += ['/* Matières de base, pour fabriquer ce qui n\'est pas dans la banque (comme les styles DA/… dans Figma) */',
          '.illu .carte{background:#fff;border-radius:14px;box-shadow:var(--ombre-carte-flottante)}',
          '.illu .rangee{background:#fff;border-radius:12px;box-shadow:var(--ombre-rangee)}',
          '.illu .pilule{background:#fff;border-radius:999px;box-shadow:var(--ombre-pilule)}',
          '.illu .creux{background:var(--da-sable-creux);box-shadow:var(--ombre-relief-creux)}',
          '.illu .squelette{background:var(--da-squelette);border-radius:999px}',
          '.illu .trait{background:var(--da-cable)}',
          '/* Surlignage (fenêtre de notes 6019:267) : bandes de 16 px derrière le texte, 3 px avant la 1re lettre. Pour faire ressortir une info dans une interface. */',
          '.illu .t-liste{font-family:\'Inter Tight\';font-weight:500;font-size:11.5px;line-height:17.8px;letter-spacing:-0.03em;color:#333333}',
          '.illu .surligne-sable,.illu .surligne-indigo{-webkit-box-decoration-break:clone;box-decoration-break:clone;padding:1px 3px;margin:0 -3px;line-height:17.8px}',
          '.illu .surligne-sable{background:#F1DCC6}',
          '.illu .surligne-indigo{background:rgba(130,140,247,0.28)}']
    return '\n'.join(l) + '\n'

if __name__ == '__main__':
    import sys
    open(sys.argv[1], 'w', encoding='utf8').write(css())
