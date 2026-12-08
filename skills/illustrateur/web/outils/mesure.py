"""Mesure, dans Chrome, la boîte de la géométrie de chaque SVG exporté de Figma (sans ombres ni filtres).
Sert à placer un SVG exporté exactement aux coordonnées Figma du nœud : left = x - bbox.x."""
import json, os, re, subprocess, sys, tempfile, glob
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

def mesure(fichiers):
    corps = []
    for i, f in enumerate(fichiers):
        s = open(f, encoding='utf8').read()
        s = re.sub(r'id="([^"]+)"', lambda m: f'id="k{i}_{m.group(1)}"', s)
        s = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#k{i}_{m.group(1)})', s)
        s = re.sub(r'href="#([^"]+)"', lambda m: f'href="#k{i}_{m.group(1)}"', s)
        corps.append(f'<div data-f="{os.path.basename(f)}">{s}</div>')
    js = """<script>
    const r={};document.querySelectorAll('div[data-f]').forEach(d=>{const s=d.querySelector('svg');
      const g=document.createElementNS('http://www.w3.org/2000/svg','g');
      [...s.childNodes].forEach(c=>{if(c.nodeName!=='defs')g.appendChild(c)});s.appendChild(g);
      let b;try{b=g.getBBox()}catch(e){b={x:0,y:0,width:0,height:0}}
      const R=s.getBoundingClientRect();const el=[];
      g.querySelectorAll('path,rect,circle,ellipse,line,image,polygon,polyline').forEach(e=>{if(e.closest('clipPath,mask,pattern,defs'))return;
        const q=e.getBoundingClientRect();el.push([+(q.x-R.x).toFixed(2),+(q.y-R.y).toFixed(2),+q.width.toFixed(2),+q.height.toFixed(2)])});
      r[d.dataset.f]={x:b.x,y:b.y,w:b.width,h:b.height,W:+s.getAttribute('width'),H:+s.getAttribute('height'),el:el.slice(0,400)}});
    document.body.innerHTML='<pre id=out>'+JSON.stringify(r)+'</pre>';</script>"""
    html = os.path.join(tempfile.mkdtemp(), 'm.html')
    open(html, 'w', encoding='utf8').write('<html><body>' + ''.join(corps) + js + '</body></html>')
    out = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--dump-dom', f'--user-data-dir={tempfile.mkdtemp()}',
                          '--virtual-time-budget=5000', 'file:///' + html.replace(os.sep, '/')], capture_output=True, text=True, encoding='utf8', timeout=300).stdout
    m = re.search(r'<pre id="out">(.*)</pre>', out, re.S)
    return json.loads(m.group(1).replace('&quot;', '"').replace('&amp;', '&'))

if __name__ == '__main__':
    res = {}
    fs = sorted(glob.glob('export/svg/*.svg') + glob.glob('export/sous/*.svg'))
    for k in range(0, len(fs), 40):
        res.update(mesure(fs[k:k+40]))
    json.dump(res, open('export/bbox.json', 'w'), indent=0)
    print(len(res))
