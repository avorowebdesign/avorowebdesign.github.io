{
const doc = document.documentElement;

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

// plaats zoeken: de lijst met plaatsen wordt pas opgehaald als iemand het zoekveld gebruikt
const hier = new URL('.', document.currentScript ? document.currentScript.src : location.href);
let plaatsen = null;
const laad = () => plaatsen || (plaatsen = fetch(new URL('zoek.json', hier)).then(r => r.json()).catch(() => []));
document.querySelectorAll('[data-zoeker]').forEach(f => {
  const inp = f.querySelector('input'), dl = f.querySelector('datalist');
  inp.addEventListener('focus', () => laad().then(l => { if (dl && !dl.children.length) dl.innerHTML = l.map(p => '<option value="' + p[0].replace(/"/g, '&quot;') + '">').join(''); }), { once: true });
  f.addEventListener('submit', e => {
    e.preventDefault();
    const v = inp.value.trim().toLowerCase();
    if (!v) return;
    laad().then(l => {
      const kaal = s => s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g, '');
      const v2 = v.replace(/^st\.? /, 'sint ').replace(/^'?s[- ]hertogenbosch$|^hertogenbosch$/, 'den bosch').replace(/^'?s[- ]gravenhage$/, 'den haag');
      const pc = (v.match(/^\d{4}/) || [])[0], k = kaal(v2);
      const hit = pc ? l.find(p => (' ' + (p[2] || '') + ' ').includes(' ' + pc + ' '))
        : l.find(p => p[0].toLowerCase() === v) || l.find(p => kaal(p[0]) === k) || l.find(p => p[0].toLowerCase().startsWith(v)) || (k.length > 3 && l.find(p => kaal(p[0]).includes(k)));
      location.href = hit ? hit[1] : f.dataset.u;
    });
  });
});

// offerteformulier (concept)
const of = document.getElementById('offerteform');
if (of) of.addEventListener('submit', e => { e.preventDefault(); of.hidden = true; const b = document.getElementById('bedankt'); b.hidden = false; b.setAttribute('tabindex', '-1'); b.focus(); });

}
document.querySelectorAll('.reviews-nav').forEach(n => { const l = n.previousElementSibling; n.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; l.scrollBy({ left: Number(b.dataset.rv) * l.clientWidth * .9, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }); });
