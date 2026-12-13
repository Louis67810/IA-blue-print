"""Convertit un nœud Figma (snapshot design_diff de Figwright) en HTML/CSS fidèle.
- Les textes deviennent de vrais textes HTML (modifiables), dans la bonne police.
- Les cadres qui portent du texte deviennent des <div> (fond, dégradés, contours, rayons, ombres, auto-layout en flex).
- Tout sous-arbre sans texte devient le SVG exporté par Figma (exact), placé au pixel près (decalages.json).
"""
import json, math, os, re, html as H, itertools

_UID = itertools.count(1)

def a_fusion(f):
    """Le SVG utilise un mode de fusion (soft-light, multiply…) : en <img> il serait isolé et ne se mélangerait
    plus avec ce qui est dessous (grain de papier trop foncé). On l'intègre alors en ligne dans la page."""
    return f.endswith('.svg') and 'mix-blend-mode' in open(f, encoding='utf8').read()

def enligne(f, style, uid):
    """Le SVG recopié dans la page (ids préfixés pour ne pas se mélanger aux autres SVG en ligne)."""
    s = open(f, encoding='utf8').read()
    s = re.sub(r'<\?xml[^>]*>', '', s)
    p = 'e' + re.sub(r'\W', '', uid) + '_'
    s = re.sub(r'id="([^"]+)"', lambda m: f'id="{p}{m.group(1)}"', s)
    s = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{p}{m.group(1)})', s)
    s = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{p}{m.group(1)}"', s)
    return re.sub(r'<svg\b', f'<svg style="{style}" preserveAspectRatio="none"', s, count=1)

def sans_fusion(f):
    """Copie du SVG sans les couches de grain en mode de fusion (soft-light, overlay… à faible opacité).
    Dans Figma elles se mélangent au papier blanc et n'y changent presque rien ; dans Chrome, isolées
    par le masque, elles deviennent un voile gris. Écrit <nom>.web.svg à côté et le renvoie."""
    if not a_fusion(f) or f.endswith('.web.svg'): return f
    s = open(f, encoding='utf8').read()
    def garde(m):
        op = re.search(r'(?:fill-)?opacity="([\d.]+)"', m.group(0))
        return '' if op and float(op.group(1)) <= 0.15 else m.group(0)
    s = re.sub(r'<(?:rect|path)\b[^>]*mix-blend-mode:[^>]*/>', garde, s)
    s = re.sub(r'<(?:rect|path)\b[^>]*fill-opacity="0\.0\d*"[^>]*/>', '', s)  # quasi invisibles (1 %)
    # groupes de grain en fusion (overlay, soft-light… opacité ≤ 0,5) : SVG les isole toujours (même en ligne),
    # le grain devient gris foncé ; dans Figma il ne fait que nuancer la teinte dessous. On les retire.
    while True:
        m = re.search(r'<g\b[^>]*mix-blend-mode:(?:overlay|soft-light|screen|color-dodge|luminosity)[^>]*>', s)
        if not m: break
        op = re.search(r'opacity="([\d.]+)"', m.group(0))
        if op and float(op.group(1)) > 0.5: s = s[:m.start()] + m.group(0).replace('mix-blend-mode', 'x-fusion') + s[m.end():]; continue
        prof, i = 1, m.end()
        for t in re.finditer(r'<(/?)g\b[^>]*?(/?)>', s[m.end():]):
            if t.group(2): continue
            prof += -1 if t.group(1) else 1
            if prof == 0: i = m.end() + t.end(); break
        s = s[:m.start()] + s[i:]
    g = f[:-4] + '.web.svg'
    open(g, 'w', encoding='utf8').write(s)
    return g

def svg_en_ligne(f, style):
    """SVG Figma intégré dans le HTML, ids rendus uniques (plusieurs exports Figma partagent les mêmes ids)."""
    s = open(f, encoding='utf8').read()
    s = re.sub(r'<\?xml[^>]*>', '', s).strip()
    u = f'_w{next(_UID)}'
    ids = set(re.findall(r'\bid="([^"]+)"', s))
    for i in sorted(ids, key=len, reverse=True):
        s = s.replace(f'id="{i}"', f'id="{i}{u}"').replace(f'url(#{i})', f'url(#{i}{u})').replace(f'href="#{i}"', f'href="#{i}{u}"')
    return re.sub(r'<svg ', f'<svg style="{style}" ', s, count=1)

def rgba(c, op=1.0):
    c = c.lstrip('#')
    if len(c) == 6: c += 'FF'
    r, g, b, a = (int(c[i:i+2], 16) for i in (0, 2, 4, 6))
    a = a / 255 * op
    return f'rgba({r},{g},{b},{round(a,4)})' if a < 1 else f'#{c[:6]}'

def inv(t):
    (a, b, c), (d, e, f) = t
    det = a * e - b * d
    return [[e / det, -b / det, (b * f - c * e) / det], [-d / det, a / det, (c * d - a * f) / det]]

def app(m, x, y):
    return m[0][0] * x + m[0][1] * y + m[0][2], m[1][0] * x + m[1][1] * y + m[1][2]

def gradient(p, w, h):
    stops = p.get('gradientStops', [])
    op = p.get('opacity', 1)
    T = p.get('gradientTransform') or [[1, 0, 0], [0, 1, 0]]
    try: I = inv(T)
    except ZeroDivisionError: I = [[1, 0, 0], [0, 1, 0]]
    if p['type'] == 'GRADIENT_LINEAR':
        x0, y0 = app(I, 0, .5); x1, y1 = app(I, 1, .5)
        x0, y0, x1, y1 = x0 * w, y0 * h, x1 * w, y1 * h
        dx, dy = x1 - x0, y1 - y0
        if abs(dx) < 1e-9 and abs(dy) < 1e-9: dy = 1
        ang = math.atan2(dx, -dy)
        L = abs(w * math.sin(ang)) + abs(h * math.cos(ang)) or 1
        ux, uy = math.sin(ang), -math.cos(ang)
        cx, cy = w / 2, h / 2
        pr = lambda x, y: ((x - cx) * ux + (y - cy) * uy) / L + .5
        a0, a1 = pr(x0, y0), pr(x1, y1)
        s = ', '.join(f"{rgba(st['color'], op)} {round((a0 + st['position'] * (a1 - a0)) * 100, 2)}%" for st in stops)
        return f'linear-gradient({round(math.degrees(ang), 2)}deg, {s})'
    cx, cy = app(I, .5, .5); rx_, ry_ = app(I, 1, .5); bx, by = app(I, .5, 1)
    # les deux poignées (vecteurs des demi-axes, en px) ; un dégradé tourné (souvent de 90°) échange largeur et hauteur :
    # CSS ne tourne pas une ellipse, on prend sa demi-largeur et sa demi-hauteur
    v1 = ((rx_ - cx) * w, (ry_ - cy) * h); v2 = ((bx - cx) * w, (by - cy) * h)
    rx = math.hypot(v1[0], v2[0]); ry = math.hypot(v1[1], v2[1])
    s = ', '.join(f"{rgba(st['color'], op)} {round(st['position'] * 100, 2)}%" for st in stops)
    forme = 'conic' if p['type'] == 'GRADIENT_ANGULAR' else 'radial'
    if forme == 'conic':
        return f'conic-gradient(from 90deg at {round(cx*100,2)}% {round(cy*100,2)}%, {s})'
    return f'radial-gradient({round(rx,2)}px {round(ry,2)}px at {round(cx*100,2)}% {round(cy*100,2)}%, {s})'

POIDS = {'Thin': 100, 'ExtraLight': 200, 'Light': 300, 'Regular': 400, 'Medium': 500, 'SemiBold': 600, 'Semi Bold': 600,
         'Semibold': 600, 'Bold': 700, 'ExtraBold': 800, 'Black': 900}
FAMILLE = {'Inter Tight': "'Inter Tight'", 'Inter': "'Inter'", 'Inter Display': "'Inter'",
           'DM Mono': "'DM Mono', ui-monospace, 'Cascadia Mono', Consolas, monospace",
           'Switzer': "'Switzer', 'Inter', sans-serif",  # grille-et-items.md : Switzer s'écrit en Inter
           'SF Pro Text': "-apple-system, 'SF Pro Text', 'Inter'", 'Digital Numbers': "'Digital Numbers', monospace"}

def deplie(racine):
    """Les instances répétées arrivent « deduped » (sans enfants) dans le snapshot : on recopie les enfants
    de la première instance dépliée du même composant, avec les textes de textOverrides. Renvoie la liste
    des instances recopiées dont la taille diffère (à vérifier en capture)."""
    import copy
    modeles, a_verifier = {}, []
    def cherche(n):
        if n.get('mainComponentId') and n.get('children') and not n.get('deduped'):
            modeles.setdefault(n['mainComponentId'], n)
        for c in n.get('children', []): cherche(c)
    def remplit(n):
        if n.get('deduped') and not n.get('children') and n.get('mainComponentId') in modeles:
            m = modeles[n['mainComponentId']]
            n['children'] = copy.deepcopy(m['children'])
            for k in ('layout', 'fill', 'stroke', 'effect', 'cornerRadius', 'clipsContent', 'strokeWeight', 'strokeAlign'):
                if k in m and k not in n: n[k] = m[k]
            textes = {t.get('name'): t.get('characters') for t in (n.get('textOverrides') or [])}
            def pose(c):
                if c['type'] == 'TEXT' and c.get('name') in textes: c['characters'] = textes[c['name']]
                for e in c.get('children', []): pose(e)
            for c in n['children']: pose(c)
            if abs(m['width'] - n['width']) > .5 or abs(m['height'] - n['height']) > .5: a_verifier.append(n['id'])
        for c in n.get('children', []): remplit(c)
    cherche(racine); remplit(racine)
    return a_verifier

def ombre_entiere(f):
    """Figma coupe parfois l'export SVG avant la fin de l'ombre (région du filtre plus grande que l'image) :
    l'ombre s'arrête net au lieu de se fondre. On agrandit l'image jusqu'à la région des filtres.
    Renvoie (fichier, gauche, haut, droite, bas, largeur_svg, hauteur_svg), marges en unités du SVG."""
    if not f.endswith('.svg'): return f, 0, 0, 0, 0, 1, 1
    s = open(f, encoding='utf8').read()
    m = re.match(r'\s*<svg\b[^>]*?width="([\d.]+)"[^>]*?height="([\d.]+)"', s)
    if not m: return f, 0, 0, 0, 0, 1, 1
    W, Hh = float(m.group(1)), float(m.group(2))
    x0, y0, x1, y1 = 0.0, 0.0, W, Hh
    for fl in re.finditer(r'<filter\b[^>]*>', s):
        a = dict(re.findall(r'(\w+)="([^"]*)"', fl.group(0)))
        if a.get('filterUnits') != 'userSpaceOnUse': continue
        try:
            fx, fy, fw, fh = (float(a[k]) for k in ('x', 'y', 'width', 'height'))
        except (KeyError, ValueError):
            continue
        x0, y0, x1, y1 = min(x0, fx), min(y0, fy), max(x1, fx + fw), max(y1, fy + fh)
    l, h, r, b = -x0, -y0, x1 - W, y1 - Hh
    if max(l, h, r, b) < 0.5: return f, 0, 0, 0, 0, W, Hh
    nw, nh = W + l + r, Hh + h + b
    tete = m.group(0)
    tete2 = re.sub(r'width="[\d.]+"', f'width="{round(nw, 3)}"', tete, count=1)
    tete2 = re.sub(r'height="[\d.]+"', f'height="{round(nh, 3)}"', tete2, count=1)
    s2 = tete2 + s[len(tete):]
    s2 = re.sub(r'viewBox="[^"]*"', f'viewBox="{round(-l, 3)} {round(-h, 3)} {round(nw, 3)} {round(nh, 3)}"', s2, count=1)
    g = f[:-4] + '.ombre.svg'
    open(g, 'w', encoding='utf8').write(s2)
    return g, l, h, r, b, W, Hh


def fusion_du_calque(n, st):
    """Mode de fusion porté par le calque lui-même : Figma ne le met pas dans l'export (SVG ou PNG) du calque,
    on le pose donc sur le cadre HTML qui contient l'image (sinon un grain en overlay s'affiche à plein)."""
    b = n.get('blendMode')
    if not b or b in ('PASS_THROUGH', 'NORMAL') or any(s.startswith('mix-blend-mode') for s in st):
        return []
    return ['mix-blend-mode:' + b.lower().replace('_', '-')]


class Conv:
    def __init__(self, styles, decal, src_svg, src_sous):
        self.S, self.D, self.svg, self.sous = styles, decal, src_svg, src_sous
        self.manque = []

    def paints(self, n, cle):
        v = n.get(cle)
        if isinstance(v, str): v = self.S.get(v, [])
        if cle == 'fill' and not v: v = n.get('fills') or []
        return [p for p in (v or []) if isinstance(p, dict) and p.get('visible', True)]

    def effects(self, n):
        v = n.get('effect')
        v = self.S.get(v, []) if isinstance(v, str) else (n.get('effects') or [])
        return [e for e in v if e.get('visible', True)]

    def a_texte(self, n):
        return n['type'] == 'TEXT' or any(self.a_texte(c) for c in n.get('children', []) if c.get('visible', True))

    def fond(self, n, w, h):
        couches = []
        for p in reversed(self.paints(n, 'fill')):
            if p['type'] == 'SOLID':
                c = rgba(p['color'], p.get('opacity', 1)); couches.append(f'linear-gradient({c},{c})')
            elif p['type'].startswith('GRADIENT'):
                couches.append(gradient(p, w, h))
            else:
                self.manque.append(f"{n['id']} fond {p['type']}")
        return ', '.join(reversed(couches))

    def css_boite(self, n, w, h):
        st = []
        f = self.fond(n, w, h)
        if f: st.append(f'background:{f}')
        if n.get('cornerRadii'):
            cr = n['cornerRadii']
            if isinstance(cr, dict): cr = [cr.get(k, 0) for k in ('topLeft', 'topRight', 'bottomRight', 'bottomLeft')]
            st.append('border-radius:' + ' '.join(f'{r}px' for r in cr))
        elif n.get('cornerRadius'):
            st.append(f"border-radius:{n['cornerRadius']}px")
        ombres = []
        sw = n.get('strokeWeight', 0) or 0
        for p in self.paints(n, 'stroke'):
            if p['type'] != 'SOLID' or not sw: continue
            c = rgba(p['color'], p.get('opacity', 1))
            al = n.get('strokeAlign', 'INSIDE')
            if n.get('strokeWeights'):
                sw2 = n['strokeWeights']
                st.append(f"border-style:solid;border-color:{c};border-width:{sw2.get('top',0)}px {sw2.get('right',0)}px {sw2.get('bottom',0)}px {sw2.get('left',0)}px;box-sizing:border-box")
            elif al == 'INSIDE': ombres.append(f'inset 0 0 0 {sw}px {c}')
            elif al == 'OUTSIDE': ombres.append(f'0 0 0 {sw}px {c}')
            else: ombres += [f'inset 0 0 0 {sw/2}px {c}', f'0 0 0 {sw/2}px {c}']
        filtres = []
        for e in self.effects(n):
            t = e['type']
            if t in ('DROP_SHADOW', 'INNER_SHADOW'):
                o = e.get('offset', {})
                ombres.append(f"{'inset ' if t == 'INNER_SHADOW' else ''}{o.get('x',0)}px {o.get('y',0)}px {e.get('radius',0)}px {e.get('spread',0)}px {rgba(e['color'])}")
            elif t == 'LAYER_BLUR': filtres.append(f"blur({e['radius']/2}px)")
            elif t == 'BACKGROUND_BLUR': st.append(f"backdrop-filter:blur({e['radius']/2}px)")
        # Figma dessine les ombres portées sous les contours : l'ordre CSS = première au-dessus
        # cadre sans fond ni contour qui porte des ombres portées : dans Figma l'ombre suit la forme de ses enfants
        # (une carte arrondie) ; box-shadow dessinerait un rectangle à coins carrés autour. drop-shadow suit la forme.
        portees = [e for e in self.effects(n) if e['type'] == 'DROP_SHADOW']
        if (not f and ombres and n.get('children') and len(portees) == len(ombres)
                and not any(e.get('spread', 0) for e in portees)):
            filtres = [f"drop-shadow({e.get('offset',{}).get('x',0)}px {e.get('offset',{}).get('y',0)}px {e.get('radius',0)/2}px {rgba(e['color'])})"
                       for e in portees if rgba(e['color']) not in ('rgba(186,186,186,0.0)',) and not rgba(e['color']).endswith(',0.0)')] + filtres
            ombres = []
        if ombres:
            dedans = [o for o in ombres if o.startswith('inset')]; dehors = [o for o in ombres if not o.startswith('inset')]
            st.append('box-shadow:' + ', '.join(dedans + dehors))
        if filtres: st.append('filter:' + ' '.join(filtres))
        if n.get('clipsContent'): st.append('overflow:hidden')
        if n.get('opacity', 1) < 1: st.append(f"opacity:{round(n['opacity'],4)}")
        if n.get('blendMode') and n['blendMode'] not in ('PASS_THROUGH', 'NORMAL'):
            st.append('mix-blend-mode:' + n['blendMode'].lower().replace('_', '-'))
        return st

    def texte(self, n):
        ts = n.get('textStyle'); ts = self.S.get(ts, {}) if isinstance(ts, str) else {}
        seg = (n.get('segments') or [{}])[0] if isinstance(n.get('segments'), list) else {}
        fn = n.get('fontName') if isinstance(n.get('fontName'), dict) else seg.get('fontName') if isinstance(seg.get('fontName'), dict) else {}
        num = lambda k: n.get(k) if isinstance(n.get(k), (int, float, dict)) else seg.get(k)
        fam = fn.get('family') or ts.get('fontFamily', 'Inter')
        sty = fn.get('style') or ts.get('fontStyle', 'Regular')
        taille = num('fontSize') or ts.get('fontSize', 14)
        lh = num('lineHeight') or ts.get('lineHeight')
        ls = num('letterSpacing') or ts.get('letterSpacing')
        st = [f"font-family:{FAMILLE.get(fam, repr(fam) + ', sans-serif')}", f"font-weight:{POIDS.get(sty.replace(' Italic',''), 400)}", f'font-size:{taille}px']
        if 'Italic' in sty: st.append('font-style:italic')
        tc = n.get('textCase') if isinstance(n.get('textCase'), str) else seg.get('textCase') or ts.get('textCase')
        if tc in ('UPPER', 'LOWER', 'TITLE'): st.append('text-transform:' + {'UPPER': 'uppercase', 'LOWER': 'lowercase', 'TITLE': 'capitalize'}[tc])
        if isinstance(lh, dict) and lh.get('unit') == 'PIXELS': st.append(f"line-height:{lh['value']}px")
        elif isinstance(lh, dict) and lh.get('unit') == 'PERCENT': st.append(f"line-height:{lh['value']/100}")
        else: st.append('line-height:normal')
        if isinstance(ls, dict) and ls.get('value'):
            st.append(f"letter-spacing:{ls['value']/100}em" if ls.get('unit') == 'PERCENT' else f"letter-spacing:{ls['value']}px")
        cols = self.paints(n, 'fill')
        if cols and cols[0]['type'] == 'SOLID': st.append(f"color:{rgba(cols[0]['color'], cols[0].get('opacity',1))}")
        al = n.get('textAlignHorizontal', 'LEFT')
        st.append('text-align:' + {'LEFT': 'left', 'CENTER': 'center', 'RIGHT': 'right', 'JUSTIFIED': 'justify'}[al])
        ar = n.get('textAutoResize', 'NONE')
        # Une seule ligne dans Figma (pas de retour, hauteur d'une ligne) : ne jamais couper en HTML, même si
        # le navigateur mesure le texte un peu plus large (le snapshot ne donne pas toujours textAutoResize).
        lpx = lh['value'] if isinstance(lh, dict) and lh.get('unit') == 'PIXELS' else \
            lh['value'] / 100 * taille if isinstance(lh, dict) and lh.get('unit') == 'PERCENT' else 1.21 * taille
        une_ligne = '\n' not in (n.get('characters') or '') and isinstance(n.get('height'), (int, float)) \
            and n['height'] < 1.6 * lpx
        if ar == 'WIDTH_AND_HEIGHT' or une_ligne: st.append('white-space:pre')
        else: st.append('white-space:pre-wrap')
        if n.get('textAlignVertical') in ('CENTER', 'BOTTOM'):
            st += ['display:flex', 'flex-direction:column', 'justify-content:' + ('center' if n['textAlignVertical'] == 'CENTER' else 'flex-end')]
        if n.get('opacity', 1) < 1: st.append(f"opacity:{round(n['opacity'],4)}")
        return st, ar

    def css_segment(self, sg):
        st = []
        fn = sg.get('fontName') or {}
        if fn.get('family'): st.append(f"font-family:{FAMILLE.get(fn['family'], repr(fn['family']) + ', sans-serif')}")
        if fn.get('style'): st.append(f"font-weight:{POIDS.get(fn['style'].replace(' Italic',''), 400)}")
        if sg.get('fontSize'): st.append(f"font-size:{sg['fontSize']}px")
        lh = sg.get('lineHeight')
        if isinstance(lh, dict) and lh.get('unit') == 'PIXELS': st.append(f"line-height:{lh['value']}px")
        elif isinstance(lh, dict) and lh.get('unit') == 'PERCENT': st.append(f"line-height:{lh['value']/100}")
        ls = sg.get('letterSpacing')
        if isinstance(ls, dict): st.append(f"letter-spacing:{ls['value']/100}em" if ls.get('unit') == 'PERCENT' else f"letter-spacing:{ls['value']}px")
        f = [p for p in sg.get('fills') or [] if p.get('visible', True)]
        if f and f[0]['type'] == 'SOLID': st.append(f"color:{rgba(f[0]['color'], f[0].get('opacity',1))}")
        if sg.get('textDecoration') == 'UNDERLINE': st.append('text-decoration:underline')
        if sg.get('textDecoration') == 'STRIKETHROUGH': st.append('text-decoration:line-through')
        return ';'.join(st)

    def svg_de(self, i):
        for d in (self.sous, self.svg):
            ch = getattr(self, '_choix', {}).get(d)
            if ch is None:
                c = os.path.join(d, 'choix.json')
                ch = json.load(open(c)) if os.path.exists(c) else {}
                self.__dict__.setdefault('_choix', {})[d] = ch
            ext = '.png' if ch.get(i, {}).get('rendu') == 'png' else '.svg'
            f = os.path.join(d, i.replace(':', '-') + ext)
            if os.path.exists(f): return f

    def image(self, n):
        f = self.svg_de(n['id'])
        if not f:
            self.manque.append(f"{n['id']} pas de SVG"); return ''
        d = self.D.get(n['id'], {'dx': 0, 'dy': 0, 'W': n['width'], 'H': n['height']})
        f, l, h, r, b, sw, sh = ombre_entiere(sans_fusion(f))
        kx, ky = d['W'] / sw, d['H'] / sh
        L, T = round(-d['dx'] - l * kx, 3), round(-d['dy'] - h * ky, 3)
        W, Hh = round(d['W'] + (l + r) * kx, 3), round(d['H'] + (h + b) * ky, 3)
        if a_fusion(f) and '<pattern' not in open(f, encoding='utf8').read():
            # mode de fusion qui fait partie du dessin (hachures en color-dodge…) : en <img> le SVG est isolé et la
            # fusion ne voit que du vide ; en ligne dans la page, elle se mélange avec ce qui est dessous, comme dans Figma.
            return enligne(f, f'position:absolute;left:{L}px;top:{T}px;width:{W}px;height:{Hh}px;overflow:visible;pointer-events:none', n['id'])
        return f'<img alt="" src="{self.src(f)}" style="position:absolute;left:{L}px;top:{T}px;width:{W}px;height:{Hh}px;max-width:none;pointer-events:none">'

    def src(self, f):
        return f

    def place(self, n, parent, st, w, h):
        """Position (absolue ou dans le flux de l'auto-layout du parent) et taille."""
        lay = (parent or {}).get('layout')
        dans_flux = lay and self.flux(parent) and n.get('layoutPositioning') != 'ABSOLUTE'
        sh, sv = n.get('layoutSizingHorizontal', 'FIXED'), n.get('layoutSizingVertical', 'FIXED')
        if dans_flux:
            st.append('position:relative;flex-shrink:0')
            hor = lay['mode'] == 'HORIZONTAL'
            prim, cont = (sh, sv) if hor else (sv, sh)
            if prim == 'FILL': st.append('flex:1 1 0;min-width:0' if hor else 'flex:1 1 0;min-height:0')
            if cont == 'FILL': st.append('align-self:stretch')
            if sh == 'FIXED' or (sh != 'HUG' and not self.a_texte(n)): st.append(f'width:{w}px')
            if sv == 'FIXED' or (sv != 'HUG' and not self.a_texte(n)): st.append(f'height:{h}px')
        else:
            if parent is not None:
                ox, oy = (parent['x'], parent['y']) if parent['type'] in ('GROUP', 'BOOLEAN_OPERATION') else (0, 0)
                st.append(f"position:absolute;left:{round(n['x'] - ox, 3)}px;top:{round(n['y'] - oy, 3)}px")
            else: st.append('position:relative')
            if n['type'] == 'TEXT':
                if n.get('textAutoResize') != 'WIDTH_AND_HEIGHT': st.append(f'width:{w}px')
                if n.get('textAutoResize') == 'NONE': st.append(f'height:{h}px')
            elif self.hug_racine(n) and (parent is None or n.get('layoutSizingHorizontal') == 'HUG'):
                # taille exacte de Figma, mais kit.piece la libère (largeur auto) quand on change le texte
                st.append(f'width:{w}px;height:{h}px;--hug:1')
            else:
                st.append(f'width:{w}px;height:{h}px')
        if n.get('rotation') and n['type'] not in ('GROUP', 'BOOLEAN_OPERATION'):
            # un groupe n'a pas de repère à lui : ses enfants portent déjà leur propre rotation (sinon elle compte deux fois)
            st.append(f"transform:rotate({-n['rotation']}deg);transform-origin:0 0")

    def flux(self, n):
        """Un auto-layout est rendu en flex seulement s'il est simple (enfants = textes ou pièces sans texte,
        comme un tag, un bouton, une pilule) : le texte modifié fait alors grandir la pièce comme dans Figma.
        Sinon, chaque enfant garde la position calculée par Figma (rendu exact)."""
        if not n.get('layout'): return False
        enf = [c for c in n.get('children', []) if c.get('visible', True) and c.get('layoutPositioning') != 'ABSOLUTE']
        return all(c['type'] == 'TEXT' or not self.a_texte(c) for c in enf) and any(c['type'] == 'TEXT' for c in enf)

    def hug_racine(self, n):
        return self.flux(n) and any(c['type'] == 'TEXT' and (c.get('textAutoResize') == 'WIDTH_AND_HEIGHT' or c.get('layoutSizingHorizontal') == 'HUG') for c in n.get('children', []))

    def layout(self, n):
        lay = n.get('layout')
        if not lay: return []
        hor = lay['mode'] == 'HORIZONTAL'
        j = {'MIN': 'flex-start', 'CENTER': 'center', 'MAX': 'flex-end', 'SPACE_BETWEEN': 'space-between'}
        a = {'MIN': 'flex-start', 'CENTER': 'center', 'MAX': 'flex-end', 'BASELINE': 'baseline'}
        st = ['display:flex', f"flex-direction:{'row' if hor else 'column'}",
              f"padding:{lay.get('paddingTop',0)}px {lay.get('paddingRight',0)}px {lay.get('paddingBottom',0)}px {lay.get('paddingLeft',0)}px",
              f"gap:{max(0,lay.get('itemSpacing',0))}px", f"justify-content:{j.get(lay.get('primaryAxisAlignItems','MIN'),'flex-start')}",
              f"align-items:{a.get(lay.get('counterAxisAlignItems','MIN'),'flex-start')}", 'box-sizing:border-box']
        if lay.get('layoutWrap') == 'WRAP': st.append('flex-wrap:wrap')
        return st

    def noeud(self, n, parent=None):
        if n.get('visible', True) is False: return ''
        w, h = round(n['width'], 3), round(n['height'], 3)
        nom = H.escape(n.get('name', ''), quote=True)
        if n['type'] == 'TEXT':
            st, _ = self.texte(n)
            self.place(n, parent, st, w, h)
            segs = n.get('segments') if isinstance(n.get('segments'), list) else []
            if len(segs) > 1:
                txt = ''.join(f'<span style="{self.css_segment(sg)}">{H.escape(sg.get("characters","").replace(chr(0x2028), chr(10)))}</span>' for sg in segs)
            else:
                txt = H.escape(n.get('characters', '').replace(chr(0x2028), chr(10)))
            return f'<div data-figma="{n["id"]}" data-nom="{nom}" class="t" style="{";".join(st)}">{txt}</div>'
        if not self.a_texte(n) and n.get('rotation') and parent is not None:
            # l'export est déjà tourné : on le pose sur la boîte visuelle du nœud tourné (decalage.tourne)
            from decalage import tourne
            _, (mx, my) = tourne([], n)
            ox, oy = (parent['x'], parent['y']) if parent['type'] in ('GROUP', 'BOOLEAN_OPERATION') else (0, 0)
            d = self.D.get(n['id'], {})
            f = self.svg_de(n['id'])
            pos = f'position:absolute;left:{-d.get("dx",0)}px;top:{-d.get("dy",0)}px;width:{d.get("W",w)}px;height:{d.get("H",h)}px'
            img = '' if not f else f'<img alt="" src="{self.src(sans_fusion(f))}" style="{pos};max-width:none">'
            fz = ';'.join(fusion_du_calque(n, []))
            return f'<div data-figma="{n["id"]}" data-nom="{nom}" style="position:absolute;left:{round(n["x"]-ox+mx,3)}px;top:{round(n["y"]-oy+my,3)}px;{fz}">{img}</div>'
        if not self.a_texte(n):
            st = []
            self.place(n, parent, st, w, h)
            if not ('width' in ';'.join(st)): st.append(f'width:{w}px;height:{h}px')
            st += fusion_du_calque(n, st)
            # flou d'arrière-plan : l'export n'en garde que le voile ; le flou de ce qui est dessous se fait en CSS
            for e in self.effects(n):
                if e['type'] == 'BACKGROUND_BLUR':
                    r = n.get('cornerRadius') if isinstance(n.get('cornerRadius'), (int, float)) else 0
                    st.append(f"backdrop-filter:blur({e['radius']/2}px);border-radius:{r}px")
            return f'<div data-figma="{n["id"]}" data-nom="{nom}" style="{";".join(st)}">{self.image(n)}</div>'
        st = []
        self.place(n, parent, st, w, h)
        st += self.css_boite(n, w, h) + (self.layout(n) if self.flux(n) else [])
        if not n.get('layout'): pass
        enfants = ''.join(self.noeud(c, n) for c in n.get('children', []))
        g = (n.get('layout') or {}).get('itemSpacing', 0) if self.flux(n) else 0
        if g < 0:  # gap négatif : CSS ne le permet pas, marge négative sur les enfants suivants
            cote = 'margin-left' if n['layout']['mode'] == 'HORIZONTAL' else 'margin-top'
            st.append(f'--g:{g}px'); enfants = f'<style>[data-figma="{n["id"]}"]>*+*{{{cote}:{g}px}}</style>' + enfants
        # Figma dessine le contour par-dessus les enfants : on le pose en calque final
        return f'<div data-figma="{n["id"]}" data-nom="{nom}" style="{";".join(st)}">{enfants}</div>'
