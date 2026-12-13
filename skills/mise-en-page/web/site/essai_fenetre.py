"""Page d'essai du composant Fenêtre : curseurs hauteur / largeur, choix d'une image ou d'une vidéo à soi.
python essai_fenetre.py sortie.html"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import site_web as site

ICI = os.path.dirname(os.path.abspath(__file__))
s = site.Site('Nodal', cta=('Essayer', '#'), titre_page='Essai · Fenêtre de navigateur')
f = site.Fenetre(os.path.join(ICI, 'assets', 'fenetre-exemple.png'), titre='Nodal', largeur=754, hauteur=435)
s.html('''<section class="c" style="padding:60px 20px 120px">
<div class="entete"><p class="surtitre">Composant</p><h2 class="h2">Fenêtre de navigateur</h2>
<p class="chapo" style="margin-top:12px">Change la hauteur : seul l'écran grandit, l'onglet ne bouge pas.</p></div>
<form id="reglages" style="display:flex;flex-wrap:wrap;gap:14px 28px;justify-content:center;margin:36px auto 40px;font-size:15px">
 <label>Hauteur <input type="range" name="h" min="160" max="900" value="435"> <output>435</output> px</label>
 <label>Largeur <input type="range" name="w" min="320" max="1140" value="754"> <output>754</output> px</label>
 <label>Titre <input name="t" value="Nodal" style="width:120px"></label>
 <label>Image ou vidéo <input type="file" name="f" accept="image/*,video/*"></label>
</form>
<div id="scene" style="width:754px;max-width:100%;margin-inline:auto">''' + f.fragment(fluide=True) + '''</div>
<pre id="code" style="margin:40px auto 0;max-width:760px;white-space:pre-wrap;font:13px/1.5 var(--police-mono);color:var(--texte)"></pre>
</section>
<script>
(()=>{const F=document.getElementById('reglages'),S=document.getElementById('scene'),fen=S.querySelector('.fenetre'),
  C=document.getElementById('code');
 const maj=()=>{const h=F.h.value,w=F.w.value;F.h.nextElementSibling.value=h;F.w.nextElementSibling.value=w;
  fen.style.setProperty('--fh',h+'px');S.style.width=w+'px';fen.querySelector('.fenetre__titre').textContent=F.t.value;
  C.textContent="site.Fenetre('ma-video.mp4', titre='"+F.t.value+"', largeur="+w+", hauteur="+h+")";};
 F.addEventListener('input',maj);
 F.f.addEventListener('change',()=>{const x=F.f.files[0];if(!x)return;const u=URL.createObjectURL(x),e=fen.querySelector('.fenetre__ecran');
  e.innerHTML=x.type.startsWith('video')?'<video src="'+u+'" autoplay muted loop playsinline style="object-fit:cover"></video>':'<img src="'+u+'" alt="" style="object-fit:cover">';});
 maj();})();
</script>''')
print(s.ecrire(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, 'essai-fenetre.html')))
