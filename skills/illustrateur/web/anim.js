/* Animations des illustrations Ruff (débuts du 15/12/2026). Voir ANIMATIONS.md.
   Le HTML montre toujours l'ÉTAT FINAL : sans script, ou si la personne a réduit les animations, rien ne manque.
   Scène = une .illu qui contient des [data-a], .courant ou .bascule. Elle joue quand elle est visible, s'arrête sinon. */
(() => {
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const DOUX = 'cubic-bezier(.2,.7,.2,1)', RESSORT = 'cubic-bezier(.34,1.45,.5,1)', AR = 'cubic-bezier(.65,0,.35,1)';
  const n = (e, k, v) => e.dataset[k] === undefined ? v : parseFloat(e.dataset[k]);
  // effets : [images clés, durée, courbe]
  const EFFETS = {
    fond: () => [[{ opacity: 0 }, { opacity: 1 }], .5, DOUX],
    monte: e => [[{ opacity: 0, transform: `translateY(${n(e, 'dy', 18)}px)` }, { opacity: 1, transform: 'none' }], .7, DOUX],
    glisse: e => [[{ opacity: n(e, 'de', 0), transform: `translate(${n(e, 'dx', 0)}px,${n(e, 'dy', 0)}px)` }, { opacity: 1, transform: 'none' }], .8, DOUX],
    deplace: e => [[{ transform: `translate(${n(e, 'dx', 0)}px,${n(e, 'dy', 0)}px)` }, { transform: 'none' }], 1, AR],
    pop: () => [[{ opacity: 0, transform: 'scale(.8)' }, { opacity: 1, transform: 'none' }], .5, RESSORT],
    net: () => [[{ opacity: 0, filter: 'blur(8px)' }, { opacity: 1, filter: 'blur(0)' }], .7, DOUX],
    presse: () => [[{ transform: 'none' }, { transform: 'scale(.95)', offset: .4 }, { transform: 'none' }], .35, 'ease-out'],
    remplit: () => [[{ transform: 'scaleX(0)' }, { transform: 'none' }], 1.2, AR],
    pulse: () => [[{ opacity: 0, transform: 'scale(.7)' }, { opacity: 1, offset: .3 }, { opacity: 0, transform: 'scale(1.5)' }], 1, 'ease-out'],
    sort: e => [[{ opacity: 1, transform: 'none' }, { opacity: 0, transform: `translate(${n(e, 'dx', 0)}px,${n(e, 'dy', -14)}px)` }], .5, DOUX],
  };
  class Scene {
    constructor(el) {
      this.el = el; this.A = []; this.boucle = n(el, 'boucle', 0); this.fin = 0; this.vue = false; this.elec = [];
      const aj = (x, kf, t, d, courbe, plus) => { const a = x.animate(kf, { delay: t * 1000, duration: d * 1000, easing: courbe || 'linear', fill: 'both', ...plus }); a.pause(); this.A.push(a); if (!plus) this.fin = Math.max(this.fin, t + d); return a; };
      el.querySelectorAll('[data-a]').forEach(e => { const f = EFFETS[e.dataset.a]; if (!f) return; const [k, d, c] = f(e); aj(e, k, n(e, 't', 0), n(e, 'd', d), c); });
      el.querySelectorAll('.bascule').forEach(b => { const t = n(b, 't', 1), [x, y] = b.children;
        aj(x, [{ opacity: 1, visibility: 'visible', transform: 'none' }, { opacity: 0, visibility: 'hidden', transform: 'scale(.94)' }], t, .25, DOUX);
        aj(y, [{ opacity: 0, transform: 'scale(.9)' }, { opacity: 1, transform: 'none' }], t + .12, .45, RESSORT); });
      el.querySelectorAll('[data-frappe]').forEach(e => { const t = n(e, 't', 0), v = n(e, 'frappe', .035);
        if (!e.dataset.pret) { e.dataset.pret = 1; e.setAttribute('aria-label', e.textContent); e.innerHTML = [...e.textContent].map(c => `<span aria-hidden="true">${c === '<' ? '&lt;' : c === '&' ? '&amp;' : c}</span>`).join(''); }
        [...e.children].forEach((s, i) => aj(s, [{ opacity: 0 }, { opacity: 1 }], t + i * v, .02)); });
      el.querySelectorAll('[data-voix]').forEach(e => [...e.children].forEach((b, i) =>
        aj(b, [{ transform: 'scaleY(.35)' }, { transform: 'scaleY(1)' }, { transform: 'scaleY(.5)' }, { transform: 'scaleY(.9)' }, { transform: 'scaleY(.35)' }], n(e, 't', 0) - 0 + (i % 5) * .11, 1.1 + (i % 3) * .2, 'ease-in-out', { iterations: n(e, 'voix', 0) || Infinity, fill: 'backwards' })));
      el.querySelectorAll('.courant').forEach(g => this.courant(g, aj));
    }
    courant(g, aj) {
      const t = n(g, 't', 0), d = n(g, 'duree', 1.9), rep = n(g, 'repos', 2), inf = g.dataset.boucle !== '0', tot = d + rep, sorte = g.dataset.sorte;
      const plus = inf ? { iterations: Infinity } : undefined, f = inf ? d / tot : 1, dur = inf ? tot : d;
      if (sorte === 'trace' || sorte === 'arc') g.querySelectorAll('[data-l]').forEach(p => aj(p, [{ strokeDasharray: '0 900', strokeDashoffset: 0 }, { strokeDasharray: '100 900', strokeDashoffset: 0 }], t, d, AR));
      else { const m = Math.max(...[...g.querySelectorAll('[data-l]')].map(p => +p.dataset.l)) / 2 + 3;   // part et finit entièrement hors du fil
      g.querySelectorAll('[data-l]').forEach(p => { const l = +p.dataset.l, o = c => l / 2 - c;   // c : centre du segment, 0 à 100
        const va = g.dataset.retour ? [{ strokeDashoffset: o(-m) }, { strokeDashoffset: o(100 + m), offset: f / 2 }, { strokeDashoffset: o(-m), offset: f }, { strokeDashoffset: o(-m) }]
          : [{ strokeDashoffset: o(-m), easing: g.dataset.courbe || 'cubic-bezier(.45,.05,.55,.95)' }, { strokeDashoffset: o(100 + m), offset: f }, { strokeDashoffset: o(100 + m) }];
        if (f === 1) va.pop();
        aj(p, va, t, dur, 'linear', plus); }); }
      const tu = g.parentNode.querySelector('feTurbulence');
      if ((sorte === 'electrique' || sorte === 'arc') && tu) this.elec.push([tu, g]);
    }
    cadrer() { this.elec.forEach(([tu, g]) => { const b = g.getBBox(), fi = tu.parentNode; if (b.width + b.height < 1) return;   // le filtre ne couvre que le fil : léger à redessiner
      [['x', b.x - 12], ['y', b.y - 12], ['width', b.width + 24], ['height', b.height + 24]].forEach(([k, v]) => fi.setAttribute(k, v)); }); }
    grain(now) { if (!this.vue) return; if (now - (this.g || 0) > 70) { this.g = now; this.elec.forEach(([t]) => t.setAttribute('seed', 1 + Math.floor(Math.random() * 900))); } requestAnimationFrame(x => this.grain(x)); }
    reprendre() { if (this.vue) return; this.vue = true; this.A.forEach(a => { if (a.playState === 'paused') a.play(); }); if (this.elec.length) this.cadrer(), requestAnimationFrame(x => this.grain(x));
      if (this.boucle && !this.m) this.m = setTimeout(() => { this.m = 0; if (this.vue) this.rejouer(); }, (this.fin + this.boucle) * 1000); }
    arreter() { this.vue = false; clearTimeout(this.m); this.m = 0; this.A.forEach(a => a.playState === 'running' && a.pause()); }
    remettre() { this.A.forEach(a => { a.pause(); a.currentTime = 0; }); }
    rejouer() { const doux = this.boucle ? this.el.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 250, fill: 'forwards' }) : null;
      const go = () => { this.arreter(); this.remettre(); if (doux) { this.el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 250 }); doux.cancel(); } this.reprendre(); };
      doux ? doux.onfinish = go : go(); }
  }
  const S = new Map();
  const init = racine => (racine || document).querySelectorAll('.illu').forEach(el => {
    if (calme || S.has(el) || !el.querySelector('[data-a],.courant,.bascule,[data-frappe],[data-voix]')) return;
    const s = new Scene(el); S.set(el, s);
    let vue = false, deja = false;   // au premier passage, on laisse 0,35 s à la section pour apparaître
    new IntersectionObserver(es => { vue = es[es.length - 1].isIntersecting; if (!vue) return s.arreter(); if (deja) return s.reprendre(); setTimeout(() => { if (vue) { deja = true; s.reprendre(); } }, 350); }, { threshold: .35 }).observe(el);
  });
  window.Anim = { init, rejouer: el => S.has(el) && S.get(el).rejouer(), scenes: S, calme };
  init();
})();
