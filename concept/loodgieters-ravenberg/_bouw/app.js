{
const doc = document.documentElement;
const opslaan = (k, v) => { try { sessionStorage.setItem(k, v); } catch (e) {} };

// kleurensets en fotoknop (blijven bewaard bij doorklikken)
const K = [['', 'Nachtblauw', '#07111f', '#0a63b8'], ['origineel', 'Nachtblauw en oranje (origineel)', '#07111f', '#ea5f01'], ['groen', 'Diepgroen en messing', '#0c1f1b', '#c9a04a'], ['antraciet', 'Antraciet en wit', '#141516', '#ffffff'], ['licht', 'Licht en blauw', '#f4f6f9', '#0a63b8'], ['steen', 'Steen en groen', '#eeede8', '#1d5a4c'], ['wit', 'Wit en zwart', '#ffffff', '#111111']];
const kb = document.querySelector('.kleuren');
if (kb) {
  kb.insertAdjacentHTML('beforeend', K.map(k => `<button type="button" data-k="${k[0]}" aria-label="${k[1]}" title="${k[1]}" aria-pressed="false"><i style="background:${k[2]}"></i><i style="background:${k[3]}"></i></button>`).join('') + '<button type="button" class="fotoknop" aria-pressed="true">Foto\'s</button>');
  const zet = k => {
    if (k) doc.dataset.kleur = k; else delete doc.dataset.kleur;
    kb.querySelectorAll('button[data-k]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.k === k)));
    opslaan('rvKleur', k);
  };
  zet(doc.dataset.kleur || '');
  const fk = kb.querySelector('.fotoknop');
  fk.setAttribute('aria-pressed', String(!doc.classList.contains('zonder')));
  kb.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b === fk) { const uit = doc.classList.toggle('zonder'); fk.setAttribute('aria-pressed', String(!uit)); opslaan('rvFoto', uit ? 'uit' : 'aan'); return; }
    zet(b.dataset.k);
  });
}

// menu op mobiel
const mm = document.getElementById('mobmenu'), mk = document.querySelector('.menuknop');
if (mm && mk) {
  const dicht = () => { mm.classList.remove('open'); mk.setAttribute('aria-expanded', 'false'); document.body.style.overflow = ''; mk.focus(); };
  mk.addEventListener('click', () => { mm.classList.add('open'); mk.setAttribute('aria-expanded', 'true'); document.body.style.overflow = 'hidden'; mm.querySelector('a').focus(); });
  mm.querySelector('.mob-dicht').addEventListener('click', dicht);
  mm.addEventListener('click', e => { if (e.target.closest('a')) { mm.classList.remove('open'); document.body.style.overflow = ''; } });
  addEventListener('keydown', e => { if (e.key === 'Escape' && mm.classList.contains('open')) dicht(); });
}

// uitklapmenu diensten
const ni = document.querySelector('.nav-item');
if (ni) {
  const b = ni.querySelector('button');
  b.addEventListener('click', () => { const o = ni.classList.toggle('open'); b.setAttribute('aria-expanded', String(o)); });
  document.addEventListener('click', e => { if (!ni.contains(e.target)) { ni.classList.remove('open'); b.setAttribute('aria-expanded', 'false'); } });
  ni.addEventListener('keydown', e => { if (e.key === 'Escape') { ni.classList.remove('open'); b.setAttribute('aria-expanded', 'false'); b.focus(); } });
}

// plaats zoeken
document.querySelectorAll('[data-zoeker]').forEach(f => f.addEventListener('submit', e => {
  e.preventDefault();
  const v = f.querySelector('input').value.trim().toLowerCase().replace(/['’]/g, '').replace(/\s+/g, '-');
  if (!v) return;
  const opties = [...f.querySelectorAll('option')].map(o => o.value);
  const hit = opties.find(o => o.toLowerCase().replace(/\s+/g, '-') === v) || opties.find(o => o.toLowerCase().startsWith(v.replace(/-/g, ' ')));
  location.href = hit ? 'loodgieter-' + hit.toLowerCase().replace(/\s+/g, '-') + '.html' : 'werkgebied.html';
}));

// offerteformulier (concept)
const of = document.getElementById('offerteform');
if (of) of.addEventListener('submit', e => { e.preventDefault(); of.hidden = true; const b = document.getElementById('bedankt'); b.hidden = false; b.setAttribute('tabindex', '-1'); b.focus(); });

// AVORO-pil. Begint pas te bewegen na de eerste aanraking, scroll of toets (of na 8 s), zodat hij het laden niet vertraagt.
const av = document.querySelector('.avoro-pill');
if (av) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const W = () => doc.clientWidth, H = () => doc.clientHeight;
  const B = () => { const m = W() < 821, w = av.offsetWidth, h = av.offsetHeight; return { x0: 8, x1: Math.max(8, W() - w - 8), y0: m ? 74 : 96, y1: Math.max(m ? 74 : 96, H() - h - (m ? 130 : 96)) }; };
  let b, x = 14, y = 96, vx = Math.cos(.62), vy = Math.sin(.62), hold = false, last = 0, sp = 36, gestart = false;
  const put = () => { av.style.setProperty('--ax', x.toFixed(1) + 'px'); av.style.setProperty('--ay', y.toFixed(1) + 'px'); };
  const step = t => { const dt = last ? Math.min(.05, (t - last) / 1000) : 0; last = t; if (!hold) { x += vx * sp * dt; y += vy * sp * dt;
    if (x <= b.x0) { x = b.x0; vx = Math.abs(vx); } else if (x >= b.x1) { x = b.x1; vx = -Math.abs(vx); }
    if (y <= b.y0) { y = b.y0; vy = Math.abs(vy); } else if (y >= b.y1) { y = b.y1; vy = -Math.abs(vy); } put(); } requestAnimationFrame(step); };
  const start = () => {
    if (gestart) return; gestart = true;
    b = B(); sp = W() < 821 ? 36 : 48;
    if (reduce) { x = b.x1; y = b.y0; put(); return; }
    ['pointerenter', 'focus'].forEach(e => av.addEventListener(e, () => { hold = true; }));
    ['pointerleave', 'blur'].forEach(e => av.addEventListener(e, () => { hold = false; }));
    addEventListener('resize', () => { b = B(); sp = W() < 821 ? 36 : 48; x = Math.min(Math.max(x, b.x0), b.x1); y = Math.min(Math.max(y, b.y0), b.y1); });
    requestAnimationFrame(step);
  };
  ['pointerdown', 'pointermove', 'touchstart', 'scroll', 'keydown'].forEach(e => addEventListener(e, start, { once: true, passive: true }));
  setTimeout(start, 8000);
}
}
document.querySelectorAll('.reviews-nav').forEach(n => { const l = n.previousElementSibling; n.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; l.scrollBy({ left: Number(b.dataset.rv) * l.clientWidth * .9, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }); });
