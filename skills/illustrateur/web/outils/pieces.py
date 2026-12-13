"""Liste des pièces de la banque à exporter vers le web (composants + pièces à cloner + tags)."""
import json, glob, os, re, unicodedata

SNAP = os.path.join(os.getcwd(), '.figwright', 'snapshots')  # on lance les outils depuis le dossier de travail

# id -> (slug, nom lisible, famille). Les composants viennent de la page 6110:17.
EXTRAS = {
 '6264:308': ('tag-gris-texte', 'Tag gris · texte seul', 'tag'),
 '6264:332': ('tag-gris-point', 'Tag gris · point', 'tag'),
 '6264:237': ('tag-gris-coche', 'Tag gris · coche', 'tag'),
 '6264:241': ('tag-gris-en-cours', 'Tag gris · rond qui tourne', 'tag'),
 '6264:220': ('tag-bleu-texte', 'Tag bleu · texte seul', 'tag'),
 '6264:233': ('tag-bleu-point', 'Tag bleu · point', 'tag'),
 '6264:225': ('tag-bleu-coche', 'Tag bleu · coche', 'tag'),
 '6264:222': ('tag-violet-texte', 'Tag violet · texte', 'tag'),
 '6264:282': ('tag-violet-point', 'Tag violet · point', 'tag'),
 '6264:266': ('tag-violet-coche', 'Tag violet · coche', 'tag'),
 '6264:401': ('tag-orange-texte', 'Tag orange · texte', 'tag'),
 '6264:289': ('tag-orange-point', 'Tag orange · point', 'tag'),
 '6264:285': ('tag-orange-coche', 'Tag orange · coche', 'tag'),
 '6264:306': ('tag-vert-texte', 'Tag vert · texte', 'tag'),
 '6264:296': ('tag-vert-point', 'Tag vert · point', 'tag'),
 '6264:292': ('tag-vert-coche', 'Tag vert · coche', 'tag'),
 '6264:409': ('pastille-icone-plate', 'Pastille d\'icône plate (exemple enveloppe)', 'icone'),
 '6267:724': ('pastille-icone-vide', 'Pastille d\'icône plate vide', 'icone'),
 '6295:411': ('rond-blanc-icone', 'Rond blanc d\'icône (38 px)', 'icone'),
 '6295:501': ('tuile-fonction', 'Tuile de fonction (54 px + icône)', 'icone'),
 '6245:466': ('tuile-blanche-vide', 'Petite tuile blanche vide', 'icone'),
 '6245:449': ('tuile-plaque-sable', 'Plaque sable de tuile vide', 'icone'),
 '6245:450': ('tuile-pastille-blanche', 'Pastille blanche de tuile vide', 'icone'),
 '6295:425': ('lien-un-vers-plusieurs', 'Tracé « un vers plusieurs »', 'lien'),
 '6295:522': ('panneau-menu', 'Panneau de menu', 'contenant'),
 '6245:425': ('bouton-noir-chevron', 'Bouton noir à chevron', 'bouton'),
 '6245:423': ('bouton-noir', 'Bouton noir', 'bouton'),
 '6245:421': ('bouton-sable', 'Bouton sable', 'bouton'),
 '6245:461': ('pilule-blanche', 'Pilule blanche à pastille', 'etat'),
 '6244:309': ('coin-corne-haut', 'Coin corné (haut droite)', 'document'),
 '4001:1503': ('coin-corne-bas', 'Coin corné réaliste (bas droite)', 'document'),
 '6251:386': ('iphone-mail', 'iPhone réaliste · e-mail', 'appareil'),
 '4001:2256': ('iphone-conversation', 'iPhone réaliste · conversation', 'appareil'),
 '4001:2402': ('iphone-assistant', 'iPhone réaliste · assistant', 'appareil'),
 '6077:11': ('jointure-page', 'Jointure de grille (page)', 'page'),
 '6334:485': ('document-coin-corne', 'Document · coin corné réaliste (devis)', 'document'),
 '6019:267': ('fenetre-de-notes', 'Fenêtre de notes · double contour, onglets, points surlignés', 'contenant'),
 '6020:941': ('feuille-double-contour', 'Feuille blanche à double contour (vide)', 'contenant'),
 '6019:276': ('bouton-plus-notes', 'Bouton « + Notes » (sable)', 'bouton'),
 '6019:280': ('onglet-actif', 'Onglet actif (blanc bordé)', 'controle'),
}

def slugify(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def charger():
    """Renvoie {id: {node, styles, slug, nom, famille}} pour toutes les pièces trouvées dans les snapshots."""
    out = {}
    for f in sorted(glob.glob(os.path.join(SNAP, '*.json'))):
        ctx = json.load(open(f, encoding='utf8'))['context']
        styles = ctx['globalVars']['styles']
        def walk(n):
            nom = n.get('name', '')
            if n['type'] in ('COMPONENT',) and nom.startswith('DA /') or n['id'] in EXTRAS or n['type'] == 'COMPONENT_SET':
                if n['id'] in EXTRAS:
                    slug, lisible, fam = EXTRAS[n['id']]
                elif n['type'] == 'COMPONENT_SET':
                    walk_children(n); return
                else:
                    parts = [p.strip() for p in nom.split('/')]
                    fam, lisible = slugify(parts[1]), parts[-1]
                    slug = slugify(parts[-1])
                if n['id'] not in out:
                    out[n['id']] = dict(node=n, styles=styles, slug=slug, nom=lisible, famille=fam)
            if n['type'] == 'COMPONENT' and n.get('name', '').startswith('État='):
                v = n['name'].split('=')[1]
                out.setdefault(n['id'], dict(node=n, styles=styles, slug='interrupteur-' + slugify(v), nom='Interrupteur · ' + v, famille='controle'))
            walk_children(n)
        def walk_children(n):
            for c in n.get('children', []):
                walk(c)
        for n in ctx['nodes']:
            walk(n)
    return out

def a_du_texte(n):
    return n['type'] == 'TEXT' or any(a_du_texte(c) for c in n.get('children', []) if c.get('visible', True))

if __name__ == '__main__':
    p = charger()
    print(len(p))
    slugs = {}
    for i, d in p.items():
        slugs.setdefault(d['slug'], []).append(i)
        print(i, d['famille'], d['slug'], round(d['node']['width']), round(d['node']['height']), 'TEXTE' if a_du_texte(d['node']) else '')
    print('doublons', {k: v for k, v in slugs.items() if len(v) > 1})
