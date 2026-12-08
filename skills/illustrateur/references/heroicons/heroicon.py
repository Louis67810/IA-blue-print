"""Donne le SVG d'une icône Heroicons outline (v2.2.0, MIT), prêt pour import_svg.

    python heroicon.py envelope #333333          -> SVG sur la sortie
    python heroicon.py --liste calendar          -> noms qui contiennent « calendar »

Couleur : #333333 dans une pastille plate (détail d'interface), une couleur de la DA
dans un rond blanc ou une tuile (élément important). Trait 1,5 : ne pas le changer.
"""
import os, sys
sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outline")
def svg(nom, couleur="#333333"):
    s = open(os.path.join(ICI, nom + ".svg"), encoding="utf-8").read()
    return s.replace('stroke="currentColor"', f'stroke="{couleur}"').replace(' aria-hidden="true" data-slot="icon"', "").strip()
if __name__ == "__main__":
    if sys.argv[1] == "--liste":
        print("\n".join(n[:-4] for n in sorted(os.listdir(ICI)) if sys.argv[2] in n))
    else:
        print(svg(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "#333333"))
