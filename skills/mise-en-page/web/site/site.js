/* Système web Ruff : menu mobile, apparitions au défilement, FAQ animée, illustrations à l'échelle de leur case. */
(() => {
  const d = document, root = d.documentElement;
  root.classList.add('js');
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // navigation : ombre au défilement, menu mobile, lien actif selon la section visible
  const nav = d.querySelector('.nav');
  if (nav) {
    const btn = nav.querySelector('.nav__menu');
    const fermer = () => { nav.removeAttribute('data-ouvert'); btn && btn.setAttribute('aria-expanded', 'false'); };
    btn && btn.addEventListener('click', () => {
      const o = nav.toggleAttribute('data-ouvert'); btn.setAttribute('aria-expanded', String(o));
    });
    nav.querySelectorAll('.nav__liens a').forEach(a => a.addEventListener('click', fermer));
    nav.addEventListener('focusin', () => nav.classList.remove('cachee'));
    d.addEventListener('keydown', e => { if (e.key === 'Escape') fermer(); });
    // comme botwise : la barre se cache quand on descend (après 120 px), revient dès qu'on remonte ; jamais menu ouvert
    let avant = scrollY;
    const ombre = () => {
      const y = scrollY;
      nav.classList.toggle('defile', y > 8);
      if (!nav.hasAttribute('data-ouvert') && Math.abs(y - avant) > 4) nav.classList.toggle('cachee', y > avant && y > 120);
      if (y < 120) nav.classList.remove('cachee');
      avant = y;
    };
    addEventListener('scroll', ombre, { passive: true }); ombre();
    const liens = [...nav.querySelectorAll('.nav__liens a[href^="#"]')];
    const cibles = liens.map(a => { const h = a.getAttribute('href'); try { return h.length > 1 ? d.querySelector(h) : null; } catch (_) { return null; } }).filter(Boolean);
    if ('IntersectionObserver' in window && cibles.length) {
      const io = new IntersectionObserver(es => es.forEach(e => {
        if (!e.isIntersecting) return;
        liens.forEach(a => a.getAttribute('href') === '#' + e.target.id ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
        nav.dispatchEvent(new Event('actif'));
      }), { rootMargin: '-45% 0px -50% 0px' });
      cibles.forEach(c => io.observe(c));
    }

    // nav « pastille » : la pastille blanche glisse sous le lien survolé (ou au clavier), puis revient au lien actif.
    // Sans lien actif (haut de page), elle reste sous le premier lien, comme sur la maquette.
    const ul = nav.querySelector('.nav--pastille .nav__liens');
    if (ul) {
      const p = d.createElement('span'); p.className = 'nav__pastille'; p.setAttribute('aria-hidden', 'true');
      ul.prepend(p); ul.classList.add('glisse');
      const vrais = [...ul.querySelectorAll('li:not(.nav__cta-mobile) > a')];
      const poser = (a, sans) => {
        if (!a || !a.offsetWidth) return;
        if (sans) { p.style.transition = 'none'; requestAnimationFrame(() => p.style.transition = ''); }
        p.style.width = a.offsetWidth + 'px';
        p.style.transform = `translateX(${a.offsetLeft}px)`;
        p.classList.add('vu');
      };
      const actif = () => ul.querySelector('a[aria-current]') || vrais[0];
      vrais.forEach(a => { a.addEventListener('mouseenter', () => poser(a)); a.addEventListener('focus', () => poser(a)); });
      ul.addEventListener('mouseleave', () => poser(actif()));
      ul.addEventListener('focusout', e => { if (!ul.contains(e.relatedTarget)) poser(actif()); });
      nav.addEventListener('actif', () => { if (!ul.matches(':hover')) poser(actif()); });
      poser(actif(), true);
      addEventListener('resize', () => poser(actif(), true));
      d.fonts && d.fonts.ready.then(() => poser(actif(), true));
    }
  }

  // fenêtres de navigateur : le contour (corps + onglet) est redessiné à la taille réelle ; l'onglet ne bouge pas.
  // Même calcul que chemin_fenetre() dans site_web.py. Une illustration du kit posée dans l'écran y est mise à l'échelle.
  const F = { g: 5.27, d: 6.23, h: 40.42, b: 6, r: 21.1, og: 76.49, od: 265.08, oh: 7.25, ro: 8.57, t: 1.24 };
  const chemin = (w, h) => {
    const s = F.t / 2, x0 = F.g + s, y0 = F.h + s, x1 = w - F.d - s, yb = h - F.b - s, r = F.r - s, rt = F.ro - s, rf = F.ro + s,
      a = F.og + s, b = F.od - s, ty = F.oh + s, n = v => +v.toFixed(2);
    return `M${n(x0)} ${n(y0 + r)}A${n(r)} ${n(r)} 0 0 1 ${n(x0 + r)} ${n(y0)}H${n(a - rf)}A${n(rf)} ${n(rf)} 0 0 0 ${n(a)} ${n(y0 - rf)}` +
      `V${n(ty + rt)}A${n(rt)} ${n(rt)} 0 0 1 ${n(a + rt)} ${n(ty)}H${n(b - rt)}A${n(rt)} ${n(rt)} 0 0 1 ${n(b)} ${n(ty + rt)}` +
      `V${n(y0 - rf)}A${n(rf)} ${n(rf)} 0 0 0 ${n(b + rf)} ${n(y0)}H${n(x1 - r)}A${n(r)} ${n(r)} 0 0 1 ${n(x1)} ${n(y0 + r)}` +
      `V${n(yb - r)}A${n(r)} ${n(r)} 0 0 1 ${n(x1 - r)} ${n(yb)}H${n(x0 + r)}A${n(r)} ${n(r)} 0 0 1 ${n(x0)} ${n(yb - r)}Z`;
  };
  const fenetre = f => {
    const w = f.offsetWidth, h = f.offsetHeight, svg = f.querySelector('.fenetre__contour');
    if (!w || !h || !svg) return;
    svg.setAttribute('viewBox', `0 0 ${w} ${h}`); svg.firstElementChild.setAttribute('d', chemin(w, h));
    const il = f.querySelector('.fenetre__illu'), e = f.querySelector('.fenetre__ecran');
    if (il) { const k = Math.min(e.clientWidth / +il.style.getPropertyValue('--w'), e.clientHeight / +il.style.getPropertyValue('--h'));
      il.style.setProperty('--k', k); }
  };
  window.ajusterFenetre = fenetre;
  const fens = d.querySelectorAll('[data-fenetre]');
  if ('ResizeObserver' in window) { const ro = new ResizeObserver(es => es.forEach(x => fenetre(x.target))); fens.forEach(f => ro.observe(f)); }
  else fens.forEach(fenetre);

  // réservation : calendrier du mois, jours ouvrés dans les N semaines, créneaux du jour, confirmation, récapitulatif.
  d.querySelectorAll('[data-resa]').forEach(r => {
    const C = JSON.parse(r.dataset.resa), Q = s => r.querySelector(s);
    const auj = new Date(); auj.setHours(0, 0, 0, 0);
    const fin = new Date(auj); fin.setDate(fin.getDate() + 7 * C.semaines);
    const jf = new Intl.DateTimeFormat('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' });
    let mois = new Date(auj.getFullYear(), auj.getMonth(), 1), jour = null, heure = null;
    const mmjj = j => String(j.getMonth() + 1).padStart(2, '0') + '-' + String(j.getDate()).padStart(2, '0');
    const dispo = j => j > auj && j <= fin && C.jours.includes(((j.getDay() + 6) % 7) + 1) && !(C.feries || []).includes(mmjj(j));
    const premier = () => { const j = new Date(auj); do j.setDate(j.getDate() + 1); while (!dispo(j) && j <= fin); return j; };
    const creneaux = () => {
      const L = Q('.resa__liste'); L.innerHTML = ''; heure = null;
      Q('.resa__jour-choisi').textContent = jour ? cap(jf.format(jour)) : 'Choisissez un jour';
      if (!jour) return;
      // créneaux pris : variés mais stables selon le jour (démo locale)
      C.creneaux.forEach((h, k) => {
        if ((jour.getDate() * 7 + k * 3) % 5 === 0) return;
        const b = d.createElement('button'); b.type = 'button'; b.className = 'resa__c'; b.textContent = h; b.style.setProperty('--k', k);
        b.setAttribute('role', 'listitem'); b.setAttribute('aria-pressed', 'false');
        b.onclick = () => {
          L.querySelectorAll('.resa__c').forEach(x => x.setAttribute('aria-pressed', String(x === b))); heure = h;
          let ok = Q('.resa__ok-cta'); if (!ok) { ok = d.createElement('div'); ok.className = 'resa__ok-cta'; Q('.resa__creneaux').append(ok); }
          ok.innerHTML = '<button type="button" class="btn btn--principal">Continuer</button>';
          ok.firstChild.onclick = () => { const f = Q('.resa__form'); Q('.resa__recap').textContent = cap(jf.format(jour)) + ' à ' + heure; f.hidden = false; f.querySelector('input').focus(); };
        };
        L.append(b);
      });
      const ok = Q('.resa__ok-cta'); if (ok) ok.remove();
    };
    const cap = s => s.charAt(0).toUpperCase() + s.slice(1);
    const cal = () => {
      Q('.resa__mois-nom').textContent = new Intl.DateTimeFormat('fr-FR', { month: 'long', year: 'numeric' }).format(mois);
      const G = Q('.resa__jours'); G.innerHTML = '';
      const dec = (mois.getDay() + 6) % 7, n = new Date(mois.getFullYear(), mois.getMonth() + 1, 0).getDate();
      for (let i = 0; i < dec; i++) G.append(d.createElement('span'));
      for (let k = 1; k <= n; k++) {
        const j = new Date(mois.getFullYear(), mois.getMonth(), k), b = d.createElement('button');
        b.type = 'button'; b.className = 'resa__j' + (dispo(j) ? ' dispo' : '') + (+j === +auj ? ' auj' : ''); b.textContent = k;
        b.setAttribute('aria-label', jf.format(j) + (dispo(j) ? '' : ', indisponible'));
        if (dispo(j)) { b.setAttribute('aria-pressed', String(jour && +j === +jour)); b.onclick = () => { jour = j; cal(); creneaux(); }; }
        else b.disabled = true;
        G.append(b);
      }
      Q('[data-pas="-1"]').disabled = mois <= new Date(auj.getFullYear(), auj.getMonth(), 1);
      Q('[data-pas="1"]').disabled = new Date(mois.getFullYear(), mois.getMonth() + 1, 1) > fin;
    };
    r.querySelectorAll('.resa__fl').forEach(b => b.onclick = () => { mois = new Date(mois.getFullYear(), mois.getMonth() + +b.dataset.pas, 1); cal(); });
    Q('.resa__retour').onclick = () => { Q('.resa__form').hidden = true; };
    Q('.resa__autre').onclick = () => { Q('.resa__ok').hidden = true; creneaux(); };
    Q('.resa__form').onsubmit = ev => {
      ev.preventDefault(); const f = ev.target;
      if (C.action) { const u = new URL(C.action, location.href); u.searchParams.set('date', jour.toISOString().slice(0, 10)); u.searchParams.set('heure', heure); location.href = u; return; }
      f.hidden = true; const o = Q('.resa__ok'); o.hidden = false;
      Q('.resa__ok-texte').textContent = `${C.titre} · ${C.duree}, ${jf.format(jour)} à ${heure}. Le lien de la visio part à ${f.email.value}.`;
    };
    jour = premier(); if (jour.getMonth() !== mois.getMonth() && jour <= fin) mois = new Date(jour.getFullYear(), jour.getMonth(), 1);
    cal(); creneaux();
  });

  // article : barre de lecture + sommaire qui suit la lecture
  d.querySelectorAll('.art').forEach(art => {
    const barre = art.querySelector('.art-barre'), liens = [...art.querySelectorAll('.art-som a')];
    const titres = liens.map(a => d.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);
    const maj = () => {
      const r = art.querySelector('.art-texte').getBoundingClientRect(), h = r.height - innerHeight;
      barre.style.setProperty('--lu', Math.min(1, Math.max(0, -r.top / Math.max(1, h))));
      let i = 0; titres.forEach((t, k) => { if (t.getBoundingClientRect().top < 160) i = k; });
      liens.forEach((a, k) => k === i ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
    };
    addEventListener('scroll', maj, { passive: true }); addEventListener('resize', maj); maj();
  });

  // titres (comme botwise.framer.website) : découpés en lettres qui arrivent floues l'une après l'autre ;
  // le texte reste lisible par les lecteurs d'écran (aria-label), les mots ne se coupent jamais
  if (!calme) d.querySelectorAll('.h1, .h2').forEach(h => {
    if (h.closest('.pied')) return;
    const txt = h.textContent; h.setAttribute('aria-label', txt.replace(/\u202f/g, ' '));
    let j = 0;
    h.innerHTML = txt.split(/( +)/).map(m => /^ +$/.test(m) ? ' ' :
      '<span class="mot" aria-hidden="true">' + [...m].map(c => `<span class="l" style="--j:${j++}">${c.replace(/[&<>]/g, s => ({'&':'&amp;','<':'&lt;','>':'&gt;'})[s])}</span>`).join('') + '</span>').join('');
    h.classList.add('lettres'); h.setAttribute('data-anim', '');
  });

  // apparitions : chaque [data-anim] glisse en place quand il entre à l'écran (une seule fois)
  const anims = d.querySelectorAll('[data-anim]');
  if (calme || !('IntersectionObserver' in window)) anims.forEach(n => n.classList.add('vu'));
  else {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('vu'); io.unobserve(e.target); }
    }), { rootMargin: '0px 0px -8% 0px', threshold: .08 });
    anims.forEach(n => io.observe(n));
  }

  // illustrations du kit (taille fixe en px Figma) : mises à l'échelle de leur case, sans recadrage
  const cases = d.querySelectorAll('.illu-case');
  const echelle = c => {
    const cs = getComputedStyle(c), w = parseFloat(cs.getPropertyValue('--w')), h = parseFloat(cs.getPropertyValue('--h'));
    const cw = c.clientWidth, k0 = cw / w, k = Math.max(k0, parseFloat(c.dataset.kmin || 0));
    const recadre = k > k0 + 1e-3;
    c.classList.toggle('recadre', recadre);
    c.style.height = recadre ? (h * k) + 'px' : '';
    const fx = parseFloat(c.dataset.foyer || w / 2);
    const tx = recadre ? Math.min(0, Math.max(cw - w * k, cw / 2 - fx * k)) : 0;
    c.style.setProperty('--k', k); c.style.setProperty('--tx', tx + 'px');
  };
  if ('ResizeObserver' in window) { const ro = new ResizeObserver(es => es.forEach(e => echelle(e.target))); cases.forEach(c => ro.observe(c)); }
  else { cases.forEach(echelle); addEventListener('resize', () => cases.forEach(echelle)); }

  // étapes à onglets (L20)
  d.querySelectorAll('.et').forEach(s => {
    const on = [...s.querySelectorAll('.et__onglet')];
    const choisir = b => {
      const p = b.getAttribute('aria-controls');
      on.forEach(o => { o.setAttribute('aria-selected', o === b); o.tabIndex = o === b ? 0 : -1; });
      s.querySelectorAll('.et__panneau').forEach(x => { x.hidden = x.id !== p; });
      s.querySelectorAll('.et__vue[data-etape]').forEach(x => { x.hidden = x.dataset.etape !== p; if (!x.hidden && !calme) { x.animate([{ opacity: 0, transform: 'translateY(10px)' }, { opacity: 1, transform: 'none' }], { duration: 450, easing: 'cubic-bezier(.2,.7,.2,1)' }); window.Anim && x.querySelectorAll('.illu').forEach(Anim.rejouer); } });
      if (!calme) s.querySelectorAll('.et__panneau:not([hidden])').forEach(x => x.animate([{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }], { duration: 400, easing: 'cubic-bezier(.2,.7,.2,1)' }));
    };
    // avance seule : la barre de l'onglet se remplit, puis on passe au suivant. Survol ou clavier = pause, clic = la main à la personne.
    if (s.dataset.auto && !calme) {
      const D = +s.dataset.auto * 1000; let q = null, vue = false, survol = false, fini = false;
      const lancer = () => {
        const b = on.find(o => o.getAttribute('aria-selected') === 'true'), pl = b.querySelector('.et__plein'), an = b.querySelector('.et__anneau circle');
        q = s.dataset.barre === 'icone' ? an.animate([{ strokeDasharray: '0 100' }, { strokeDasharray: '100 100' }], { duration: D, fill: 'both' })
          : pl.animate([{ transform: 'scaleX(0)' }, { transform: 'none' }], { duration: D, fill: 'both' });
        q.onfinish = () => { q.cancel(); choisir(on[(on.indexOf(b) + 1) % on.length]); lancer(); };
        etat();
      };
      const etat = () => { if (!q || fini) return; vue && !survol ? q.play() : q.pause(); };
      s.arreterAuto = () => { fini = true; if (q) { q.onfinish = null; q.cancel(); q = null; } s.classList.add('et--main'); };
      s.addEventListener('mouseenter', () => { survol = true; etat(); }); s.addEventListener('mouseleave', () => { survol = false; etat(); });
      s.addEventListener('focusin', e => { if (e.target.matches(':focus-visible')) { survol = true; etat(); } }); s.addEventListener('focusout', () => { survol = false; etat(); });
      new IntersectionObserver(es => { vue = es[es.length - 1].isIntersecting; if (vue && !q && !fini) lancer(); else etat(); }, { threshold: .4 }).observe(s);
    }
    on.forEach((b, i) => {
      b.addEventListener('click', () => { s.arreterAuto && s.arreterAuto(); choisir(b); });
      b.addEventListener('keydown', ev => {
        const k = { ArrowRight: 1, ArrowLeft: -1 }[ev.key]; if (!k) return; s.arreterAuto && s.arreterAuto();
        const n = on[(i + k + on.length) % on.length]; choisir(n); n.focus();
      });
    });
  });

  // FAQ : une question ouverte à la fois, ouverture et fermeture en douceur
  d.querySelectorAll('.faq__item').forEach(item => {
    const sum = item.querySelector('summary'), corps = item.querySelector('.faq__reponse');
    sum.addEventListener('click', e => {
      e.preventDefault();
      const ouvrir = !item.open;
      if (ouvrir) item.parentElement.querySelectorAll('.faq__item[open]').forEach(o => o !== item && basculer(o, false));
      basculer(item, ouvrir);
    });
    function basculer(it, ouvrir) {
      const c = it.querySelector('.faq__reponse');
      if (calme) { it.open = ouvrir; return; }
      if (ouvrir) {
        it.open = true;
        const h = c.scrollHeight;
        c.animate([{ height: '0px', opacity: 0 }, { height: h + 'px', opacity: 1 }], { duration: 320, easing: 'cubic-bezier(.2,.7,.2,1)' });
      } else {
        const h = c.scrollHeight;
        const a = c.animate([{ height: h + 'px', opacity: 1 }, { height: '0px', opacity: 0 }], { duration: 260, easing: 'cubic-bezier(.2,.7,.2,1)' });
        a.onfinish = () => { it.open = false; };
      }
    }
  });

  // formulaire de lettre : pas d'envoi réel dans une maquette, on confirme sur place
  d.querySelectorAll('form[data-maquette]').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault(); const b = f.querySelector('button'); if (b) { b.textContent = 'Merci !'; b.disabled = true; }
  }));
})();
