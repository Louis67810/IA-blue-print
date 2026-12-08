def _paint_visible(p, k):
    """Une peinture qui laisse une trace : visible, opacité > 0, couleur non transparente ;
    pour les effets, seules les ombres peignent (un flou seul ne dessine rien)."""
    if not isinstance(p, dict) or p.get('visible', True) is False or p.get('opacity', 1) == 0: return False
    c = p.get('color')
    if isinstance(c, str) and len(c) == 9 and c.endswith('00'): return False
    if k == 'effect': return p.get('type') in ('DROP_SHADOW', 'INNER_SHADOW')
    return True

def peint(n, styles):
    """Le nœud dessine-t-il quelque chose ? (sinon l'export Figma échoue : « no visible layers »)"""
    if not n.get('visible', True) or n.get('opacity', 1) == 0: return False
    if n.get('deduped'): return True  # instance répétée : ses enfants ne sont pas dans le snapshot
    for k in ('fill', 'stroke', 'effect'):
        v = n.get(k)
        ps = styles.get(v, []) if isinstance(v, str) else (v if isinstance(v, list) else [])
        if any(_paint_visible(p, k) for p in ps):
            if k != 'stroke' or not isinstance(n.get('strokeWeight', 1), (int, float)) or n.get('strokeWeight', 1) > 0: return True
    if any(_paint_visible(p, 'fill') for p in n.get('fills') or []): return True
    return any(peint(c, styles) for c in n.get('children', []))
