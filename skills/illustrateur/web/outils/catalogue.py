"""Planche des pièces du kit (catalogue.png) : chaque pièce avec son slug, groupées par famille.
    python outils/catalogue.py"""
import json, os
from PIL import Image, ImageDraw, ImageFont
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = sorted(json.load(open(os.path.join(K, 'pieces.json'), encoding='utf8')), key=lambda p: (p['famille'], p['slug']))
C, L, H = 6, 300, 250
try: f = ImageFont.truetype(os.path.join(K, 'polices', 'InterVariable.ttf'), 15)
except Exception: f = ImageFont.load_default()
rangs = (len(P) + C - 1) // C
pl = Image.new('RGB', (C * L, rangs * H), (247, 245, 243)); d = ImageDraw.Draw(pl)
for k, p in enumerate(P):
    x, y = (k % C) * L, (k // C) * H
    im = Image.open(os.path.join(K, 'pieces', p['slug'] + '.png')).convert('RGBA')
    im.thumbnail((L - 30, H - 60))
    pl.paste(im, (x + (L - im.size[0]) // 2, y + 10 + (H - 60 - im.size[1]) // 2), im)
    d.text((x + 10, y + H - 44), p['slug'], fill=(26, 26, 26), font=f)
    d.text((x + 10, y + H - 24), f"{p['famille']} · {p['largeur']:g}×{p['hauteur']:g}", fill=(112, 112, 112), font=f)
    d.rectangle((x, y, x + L - 1, y + H - 1), outline=(214, 208, 200))
pl.save(os.path.join(K, 'catalogue.png'))
print('catalogue.png', pl.size)
