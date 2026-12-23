#!/usr/bin/env python3
"""Twee ontwerpvoorstellen voor de WordPress-sites 'Lood Fase2'.
Zelfde inhoud en koppenvolgorde als de bestaande site, alleen de vormgeving verschilt.
Gebruik: python3 bouw.py   (schrijft ../ontwerp-1, ../ontwerp-2 en ../index.html)
"""
import os, html
import inhoud as I

HIER = os.path.dirname(os.path.abspath(__file__))
UIT = os.path.dirname(HIER)
E = html.escape
TELLINK = 'tel:+31' + I.TEL.replace(' ', '')[1:]

def svg(d, extra=''):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>{d}</svg>'
IC = {
 'tel': svg('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>'),
 'bel': '<span class="i247" aria-hidden="true"></span>',
 'check': svg('<path d="M4 12.5l5 5L20 6.5"/>', ' stroke-width="2.6"'),
 'druppel': svg('<path d="M12 2.5s6.5 6.8 6.5 11.5a6.5 6.5 0 0 1-13 0C5.5 9.3 12 2.5 12 2.5z"/>'),
 'afvoer': svg('<path d="M4 4h16M7 4v5a5 5 0 0 0 10 0V4M12 14v3a3 3 0 0 0 3 3h5"/>'),
 'vlam': svg('<path d="M12 22a7 7 0 0 0 7-7c0-4-3-6-4-10-2 2-3 4-3 6-1-1-2-2-2-4-3 3-5 5-5 8a7 7 0 0 0 7 7z"/>'),
 'klok': svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 'ster': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 6.1 6.6.9-4.8 4.6 1.2 6.6L12 17.6l-5.9 3.1 1.2-6.6L2.5 9.5l6.6-.9z"/></svg>',
 'plus': svg('<path d="M12 5v14M5 12h14"/>'),
 'menu': svg('<path d="M3 6h18M3 12h18M3 18h18"/>'),
 'pin': svg('<path d="M12 21s7-6.2 7-11a7 7 0 0 0-14 0c0 4.8 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>'),
}
GOOGLE = f'<img class="glogo" src="{I.BRON}Google-logo.webp" width="512" height="512" alt="Google logo" loading="lazy">'
STERREN = '<span class="sterren" role="img" aria-label="5 van 5 sterren">' + IC['ster'] * 5 + '</span>'

def p(lijst):
    return ''.join(f'<p>{E(x)}</p>' for x in lijst)

def kop_html(logo):
    menu = ''.join(f'<li><a href="{h}">{E(n)}</a></li>' for n, h in I.MENU)
    return f'''<a class="skip" href="#inhoud">Naar de inhoud</a>
<header class="kop"><div class="wrap kop-in">
<a class="merk" href="#top" aria-label="{E(I.H1)}, naar boven"><img src="../media/{logo}" width="336" height="240" alt="{E(I.H1)} logo"><span><b>Loodgieter</b><i>{E(I.PLAATS)}</i></span></a>
<nav id="menu" aria-label="Hoofdmenu"><ul>{menu}</ul></nav>
<a class="kop-bel" href="{TELLINK}">{IC['bel']}<span>{I.TEL}</span></a>
<button class="menuknop" type="button" aria-expanded="false" aria-controls="menu" aria-label="Menu">{IC['menu']}</button>
</div></header>'''

def usp_html():
    return '<ul class="usp">' + ''.join(f'<li>{IC["check"]}<span>{E(u)}</span></li>' for u in I.USP) + '</ul>'

def reviews_html():
    kaarten = ''.join(f'<figure class="review">{STERREN}<blockquote><p>{E(t)}</p></blockquote><figcaption>{E(n)}</figcaption></figure>' for t, n in I.REVIEWS)
    return f'''<section class="sectie reviews" id="reviews"><div class="wrap">
<div class="reviews-kop"><div><h2>{E(I.REV_KOP)}</h2><p>{E(I.REV_SUB)}</p></div>
<div class="cijfer">{GOOGLE}<b>{I.REV_CIJFER}</b><div>{STERREN}<small>{E(I.H1)} op Google</small></div></div></div>
<div class="reviews-rij">{kaarten}</div>
</div></section>'''

def spoed_html():
    return f'''<section class="spoed" id="spoed"><div class="wrap"><div class="spoed-in">
<div><h2>{E(I.SPOED_KOP)}</h2><p>{E(I.SPOED_TEKST)}</p></div>
<a class="knop knop-bel groot" href="{TELLINK}">{IC['bel']}<span>{I.TEL}</span></a>
</div></div></section>'''

def diensten_html():
    lijst = ''.join(f'<li>{IC["check"]}<span>{E(d)}</span></li>' for d in I.DIENSTEN)
    blokken = ''
    for b in I.BLOKKEN:
        blokken += f'''<article class="blok" id="{b['id']}">
<div class="blok-kop"><span class="icoon">{IC[b['icoon']]}</span><h3>{E(b['kop'])}</h3><div class="fotoplek" role="img" aria-label="{E(I.BLOKFOTO_ALT[b['id']])}">Foto volgt</div></div>
<div class="blok-tekst">{p(b['tekst'])}
<div class="uitleg"><h4>{E(b['vraag'])}</h4>{p(b['antwoord'])}</div></div>
</article>'''
    return f'''<section class="sectie diensten" id="diensten"><div class="wrap">
<div class="diensten-kop"><h2>{E(I.DIENST_KOP)}</h2><p>{E(I.DIENST_TEKST)}</p></div>
<ul class="dienstlijst">{lijst}</ul>
</div></section>
<section class="sectie blokken"><div class="wrap">{blokken}</div></section>'''

def sinds_html(foto):
    return f'''<section class="sectie sinds"><div class="wrap sinds-in">
<img src="../media/team3-760.webp" srcset="../media/team3-760.webp 760w, ../media/team3-1152.webp 1152w" sizes="(min-width:900px) 600px, 92vw" width="1152" height="648" alt="Het team van {E(I.H1)}" loading="lazy">
<div><h2>{E(I.SINDS_KOP)}</h2>{p(I.SINDS)}</div>
</div></section>'''

def kosten_html():
    return f'''<section class="sectie kosten"><div class="wrap kosten-in">
<div><h2>{E(I.KOSTEN_KOP)}</h2>{p(I.KOSTEN)}</div>
<aside class="hulp"><p>{E(I.KOSTEN_HULP)}</p><a class="knop knop-bel" href="{TELLINK}">{IC['bel']}<span>{I.TEL}</span></a><a class="knop knop-lijn" href="#contact">Offerte aanvragen</a></aside>
</div></section>'''

def voordelen_html():
    li = ''.join(f'<li>{IC["check"]}<div><b>{E(a)}</b> - {E(b)}</div></li>' for a, b in I.VOORDELEN)
    return f'''<section class="sectie voordelen"><div class="wrap"><h2>{E(I.VOORDEEL_KOP)}</h2><ul class="voordeel">{li}</ul></div></section>'''

def vragen_html():
    d = ''.join(f'<details{" open" if i == 0 else ""}><summary><h3>{E(v)}</h3>{IC["plus"]}</summary><div>{p(a)}</div></details>' for i, (v, a) in enumerate(I.VRAGEN))
    return f'''<section class="sectie vragen" id="vragen"><div class="wrap vragen-in"><h2>{E(I.VRAAG_KOP)}</h2><div class="vraaglijst">{d}</div></div></section>'''

def voet_html(logo):
    partners = ''.join(f'<li><img src="{I.BRON}{f}" width="{w}" height="{h}" alt="{E(n)} Partner {E(I.H1)}" loading="lazy"></li>' for n, f, w, h in I.PARTNERS)
    pin = f'<img class="pin" src="{I.BRON}{I.PINNEN[1]}" width="{I.PINNEN[2]}" height="{I.PINNEN[3]}" alt="{E(I.PINNEN[0])}" loading="lazy">'
    info = f'<li>{IC["pin"]}<span>{E(I.INFO[0])}</span></li><li>{IC["tel"]}<a href="{TELLINK}">{I.TEL}</a></li><li>{IC["klok"]}<span>{E(I.INFO[2])}</span></li>'
    return f'''<section class="sectie partners"><div class="wrap"><h2>{E(I.PARTNER_KOP)}</h2><p>{E(I.PARTNER_TEKST)}</p><ul class="partnerlijst">{partners}</ul></div></section>
<footer class="voet" id="contact"><div class="wrap voet-in">
<div class="formulier"><h2>{E(I.CONTACT_KOP)}</h2><p>{E(I.CONTACT_TEKST)}</p>
<form onsubmit="return false"><label>Naam<input type="text" name="naam" autocomplete="name"></label><label>Telefoon<input type="tel" name="telefoon" autocomplete="tel"></label><label>E-mail<input type="email" name="email" autocomplete="email"></label><label class="breed">Bericht<textarea name="bericht" rows="4"></textarea></label><button class="knop knop-bel" type="submit">Verstuur bericht</button></form></div>
<div class="voet-kol"><div><h2>{E(I.OVER_KOP)}</h2><p>{E(I.OVER)}</p>{pin}</div>
<div><h2>{E(I.INFO_KOP)}</h2><ul class="info">{info}</ul></div></div>
</div>
<div class="wrap voet-onder"><img src="../media/{logo}" width="336" height="240" alt="" loading="lazy"><span>Copyright {E(I.H1)} 2026</span><span class="concept">Ontwerpvoorstel door AVORO. Teksten en koppen zijn gelijk aan de huidige site.</span></div>
</footer>
<div class="belbalk"><a class="knop knop-bel" href="{TELLINK}">{IC['bel']}<span>{I.TEL}</span></a><a class="knop" href="#contact">Offerte</a></div>
<script>document.querySelector('.menuknop').addEventListener('click',function(){{var o=document.body.classList.toggle('menu-open');this.setAttribute('aria-expanded',o)}});document.querySelectorAll('#menu a').forEach(function(a){{a.addEventListener('click',function(){{document.body.classList.remove('menu-open')}})}});</script>'''

def hero1():
    return f'''<section class="hero" id="top"><div class="wrap hero-in">
<div class="hero-tekst"><h1>{E(I.H1)}</h1><p class="leus">{E(I.LEUS)}</p>
<div class="knoppen"><a class="knop knop-bel groot" href="{TELLINK}">{IC['bel']}<span>{I.TEL}</span></a><a class="knop knop-lijn groot" href="#contact">Offerte aanvragen</a></div></div>
<p class="intro">{E(I.INTRO)}</p>
</div>
<div class="wrap"><div class="hero-foto"><img src="../media/team-mensen-1152.webp" srcset="../media/team-mensen-760.webp 760w, ../media/team-mensen-1152.webp 1152w" sizes="(min-width:1200px) 1156px, 94vw" width="1152" height="501" alt="{E(I.H1)}" fetchpriority="high">
<div class="hero-score">{GOOGLE}<b>{I.REV_CIJFER}</b><div>{STERREN}<small>op Google</small></div></div></div>
{usp_html()}</div></section>'''

def hero2():
    return f'''<section class="hero" id="top">
<div class="wrap hero-in"><div class="hero-titel"><h1>{E(I.H1)}</h1><p class="leus">{E(I.LEUS)}</p></div>
<div class="knoppen"><a class="knop knop-bel groot" href="{TELLINK}">{IC['bel']}<span>{I.TEL}</span></a><a class="knop knop-lijn groot" href="#contact">Offerte aanvragen</a></div></div>
<div class="hero-beeld"><img src="../media/team2-breed-1152.webp" srcset="../media/team2-breed-760.webp 760w, ../media/team2-breed-1152.webp 1152w" sizes="100vw" width="1152" height="605" alt="{E(I.H1)}" fetchpriority="high"></div>
<div class="wrap">{usp_html()}<p class="intro">{E(I.INTRO)}</p></div></section>'''

def hero3():
    return f'''<section class="hero" id="top"><div class="wrap hero-in">
<div class="hero-tekst"><h1>{E(I.H1)}</h1><p class="leus">{E(I.LEUS)}</p>
<div class="knoppen"><a class="knop knop-bel groot" href="{TELLINK}">{IC['bel']}<span>{I.TEL}</span></a><a class="knop knop-lijn groot" href="#contact">Offerte aanvragen</a></div>
<div class="hero-score">{GOOGLE}<b>{I.REV_CIJFER}</b><div>{STERREN}<small>op Google</small></div></div></div>
<div class="hero-foto"><img src="../media/team2-hoog-1152.webp" srcset="../media/team2-hoog-700.webp 700w, ../media/team2-hoog-1152.webp 1152w" sizes="(min-width:900px) 600px, 92vw" width="1152" height="743" alt="{E(I.H1)}" fetchpriority="high"></div>
</div></section>
<section class="onderhero"><div class="wrap">{usp_html()}<p class="intro">{E(I.INTRO)}</p></div></section>'''

def pagina(nr, hero, logo, logo_voet, fonts):
    css = open(os.path.join(HIER, f'stijl{nr}.css'), encoding='utf-8').read()
    pre = ''.join(f'<link rel="preload" href="../media/{f}" as="font" type="font/woff2" crossorigin>' for f in fonts)
    return f'''<!DOCTYPE html>
<html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{E(I.TITEL)}</title>
{pre}
<link rel="icon" type="image/png" href="../media/favicon.png">
<style>{css}</style></head><body>
{kop_html(logo)}
<main id="inhoud">
{hero}
{reviews_html()}
{spoed_html()}
{diensten_html()}
{sinds_html('team')}
{kosten_html()}
{voordelen_html()}
{vragen_html()}
</main>
{voet_html(logo_voet)}
</body></html>'''

def schrijf(pad, tekst):
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    open(pad, 'w', encoding='utf-8').write(tekst)

schrijf(os.path.join(UIT, 'ontwerp-1', 'index.html'), pagina(1, hero1(), 'logo.webp', 'logo-wit.webp', ['bricolage-grotesque-latin-wght-normal.woff2', 'figtree-latin-wght-normal.woff2']))
schrijf(os.path.join(UIT, 'ontwerp-2', 'index.html'), pagina(2, hero2(), 'logo-wit.webp', 'logo-wit.webp', ['barlow-condensed-latin-700-normal.woff2', 'barlow-latin-400-normal.woff2']))
schrijf(os.path.join(UIT, 'ontwerp-3', 'index.html'), pagina(3, hero3(), 'logo.webp', 'logo-wit.webp', ['red-hat-display-latin-wght-normal.woff2', 'red-hat-text-latin-wght-normal.woff2']))
schrijf(os.path.join(UIT, 'ontwerp-4', 'index.html'), pagina(4, hero3(), 'logo.webp', 'logo-wit.webp', ['plus-jakarta-sans-latin-wght-normal.woff2']))
schrijf(os.path.join(UIT, 'index.html'), f'''<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>Ontwerpvoorstellen loodgietersites</title>
<style>body{{margin:0;font:17px/1.6 system-ui,sans-serif;background:#f3f7fb;color:#0b2545}}main{{max-width:900px;margin:0 auto;padding:48px 20px}}h1{{font-size:30px;margin:0 0 8px}}p{{margin:0 0 28px;max-width:60ch}}.rij{{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}}a{{display:block;padding:28px;background:#fff;border:1px solid #d5e1ee;border-radius:14px;color:inherit;text-decoration:none}}a:hover{{border-color:#1586dc}}a.donker{{background:#061a33;color:#fff;border-color:#061a33;border-radius:2px}}a.blauw{{background:#1380dc;color:#fff;border-color:#1380dc;border-radius:28px}}b{{display:block;font-size:22px;margin-bottom:6px}}</style></head><body><main>
<h1>Twee ontwerpvoorstellen</h1><p>Beide voorstellen gebruiken de bestaande teksten van loodgieter-aalden.nl. Koppen, tekst en volgorde zijn gelijk aan de huidige site; alleen de vormgeving is nieuw.</p>
<div class="rij"><a class="donker" href="ontwerp-2/"><b>Ontwerp A: donker</b>Donkerblauw en strak, met grote smalle koppen en rechte lijnen.</a><a class="blauw" href="ontwerp-3/"><b>Ontwerp B: helder blauw</b>Wit met het blauw van het logo, ronde bogen en stevige letters.</a></div></main></body></html>''')
print('klaar')
