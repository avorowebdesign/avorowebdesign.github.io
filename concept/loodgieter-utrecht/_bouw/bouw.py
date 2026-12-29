#!/usr/bin/env python3
"""Template voor de loodgietersites met meerdere pagina's (39 steden).
Gebruik: python3 -B bouw.py   (leest utrecht.py, schrijft de pagina's een map hoger)"""
import os, json, re, html
import utrecht as S
HIER = os.path.dirname(os.path.abspath(__file__)); UIT = os.path.dirname(HIER)
E = html.escape; P = S.PLAATS; NAAM = f'Loodgieter {P}'
TEL = 'tel:+31' + S.TEL.replace(' ', '')[1:]
DOMEIN = 'https://avoroweb.nl/concept/loodgieter-utrecht/'
def svg(d, w=2): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
IC = dict(check=svg('<path d="M4 12.5l5 5L20 6.5"/>', 2.6), druppel=svg('<path d="M12 2.5s6.5 6.8 6.5 11.5a6.5 6.5 0 0 1-13 0C5.5 9.3 12 2.5 12 2.5z"/>'),
 afvoer=svg('<path d="M4 4h16M7 4v5a5 5 0 0 0 10 0V4M12 14v3a3 3 0 0 0 3 3h5"/>'), vlam=svg('<path d="M12 22a7 7 0 0 0 7-7c0-4-3-6-4-10-2 2-3 4-3 6-1-1-2-2-2-4-3 3-5 5-5 8a7 7 0 0 0 7 7z"/>'),
 kraan=svg('<path d="M3 10h9a5 5 0 0 1 5 5v2h-4v-2a1 1 0 0 0-1-1H3zM8 10V6M5 6h6"/><path d="M15 20.5v.5"/>'), leiding=svg('<path d="M3 7h9a4 4 0 0 1 4 4v10M3 13h5a2 2 0 0 1 2 2v6M3 5v10M8 21h10"/>'),
 dak=svg('<path d="M3 12l9-8 9 8M6 10v10h12V10M12 13v3"/>'), klok=svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'), plus=svg('<path d="M12 5v14M5 12h14"/>'), menu=svg('<path d="M3 6h18M3 12h18M3 18h18"/>'),
 pin=svg('<path d="M12 21s7-6.2 7-11a7 7 0 0 0-14 0c0 4.8 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>'), neer=svg('<path d="M6 9l6 6 6-6"/>', 2.6), pijl=svg('<path d="M9 5l7 7-7 7"/>', 2.6))
BEL = '<span class="i247" aria-hidden="true"></span>'
STER = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 6.1 6.6.9-4.8 4.6 1.2 6.6L12 17.6l-5.9 3.1 1.2-6.6L2.5 9.5l6.6-.9z"/></svg>'
G = '<svg class="glogo" viewBox="0 0 48 48" role="img" aria-label="Google"><path fill="#EA4335" d="M24 9.5c3.5 0 6.7 1.2 9.2 3.6l6.9-6.9C35.9 2.4 30.5 0 24 0 14.6 0 6.5 5.4 2.6 13.2l8 6.2C12.5 13.7 17.8 9.5 24 9.5z"/><path fill="#4285F4" d="M47 24.6c0-1.6-.2-3.1-.4-4.6H24v9h12.9c-.6 3-2.2 5.5-4.8 7.2l7.7 6C44.4 38 47 32 47 24.6z"/><path fill="#FBBC05" d="M10.5 28.6a14.500 14.500 0 0 1 0-9.200l-8-6.200a24 24 0 0 0 0 21.600z"/><path fill="#34A853" d="M24 48c6.500 0 11.900-2.100 15.900-5.800l-7.700-6c-2.200 1.500-4.900 2.300-8.200 2.300-6.300 0-11.600-4.200-13.500-9.900l-8 6.200C6.500 42.600 14.600 48 24 48z"/></svg>'
def pag(d): return f"{d['slug']}-{S.SLUG}/"
def ps(l, R): return ''.join('<p>' + t.replace('{R}', R) + '</p>' for t in l)
def knop(c='knop-bel', g=''): return f'<a class="knop {c} {g}" href="{TEL}">{BEL}<span>{S.TEL}</span></a>'
def stappen(l): return '<ol class="stappen">' + ''.join(f'<li><b>{E(a)}</b><p>{E(b)}</p></li>' for a, b in l) + '</ol>'
def usp(): return '<ul class="usp">' + ''.join(f'<li>{IC["check"]}<span>{u}</span></li>' for u in ['24/7 bereikbaar', 'Prijsopgave vooraf', 'Ervaren loodgieters', 'Garantie op werkzaamheden']) + '</ul>'
def faq(l, kop='Veelgestelde vragen', c=''):
    d = ''.join(f'<details{" open" if i == 0 else ""}><summary><h3>{E(v)}</h3>{IC["plus"]}</summary><div><p>{E(a)}</p></div></details>' for i, (v, a) in enumerate(l))
    return f'<section class="sectie vragen {c}" id="vragen"><div class="wrap vragen-in"><h2>{kop}</h2><div class="vraaglijst">{d}</div></div></section>'
def reviews(): return '''<section class="sectie reviews" id="reviews"><div class="wrap"><h2>Ervaringen van onze klanten</h2><p style="margin-top:14px">Zo waren klanten te spreken over ons werk.</p>
<div class="reviews-rij"><div class="plek">Hier komt een echte review van een klant. De klant levert deze aan.</div><div class="plek">Hier komt een tweede echte review, liefst over een andere dienst.</div></div></div></section>'''
def spoedband(kop, tekst): return f'<section class="spoed" id="spoed"><div class="wrap"><div class="spoed-in"><div><h2>{kop}</h2>{tekst}</div>{knop(g="groot")}</div></div></section>'
def kop(R, hier):
    c = lambda p: ' aria-current="page"' if p == hier else ''
    sub = ''.join(f'<li><a href="{R}{pag(d)}"{c(pag(d))}>{d["naam"]} {P}</a></li>' for d in S.DIENSTEN if d['slug'] != 'spoed-loodgieter')
    sp = f'spoed-loodgieter-{S.SLUG}/'
    return f'''<a class="skip" href="#inhoud">Naar de inhoud</a>
<header class="kop"><div class="wrap kop-in"><a class="merk" href="{R or './'}" aria-label="{NAAM}, naar de homepage"><img src="{R}media/logo.webp" width="336" height="240" alt="Logo {NAAM}"><span><b>Loodgieter</b><i>{P}</i></span></a>
<nav id="menu" aria-label="Hoofdmenu"><ul><li><a href="{R or './'}"{c('')}>Home</a></li><li class="met-sub"><button type="button" aria-expanded="false" aria-controls="sub">Diensten {IC['neer']}</button><ul class="sub" id="sub">{sub}</ul></li><li><a href="{R}{sp}"{c(sp)}>Spoedservice 24/7</a></li><li><a href="{R}contact/"{c('contact/')}>Contact</a></li></ul></nav>
<a class="kop-bel" href="{TEL}">{BEL}<span>{S.TEL}</span></a><button class="menuknop" type="button" aria-expanded="false" aria-controls="menu" aria-label="Menu">{IC['menu']}</button></div></header>'''
def voet(R, formkop='Direct een loodgieter nodig?', contact=False):
    li = lambda l: '<ul>' + ''.join(f'<li><a href="{R}{h}">{n}</a></li>' for h, n in l) + '</ul>'
    return f'''<footer class="voet" id="contactformulier"><div class="wrap voet-in"><div><h2>{formkop}</h2><p>Bel <a class="tellink" href="{TEL}">{S.TEL}</a>. We zijn dag en nacht bereikbaar, ook in het weekend. Kan het wachten? Vul dan het formulier in.</p>
<div class="knoppen">{knop('knop-bel')}</div></div>
<form><label>Naam<input name="naam" autocomplete="name"></label><label>Telefoon<input type="tel" name="telefoon" autocomplete="tel"></label><label class="breed">E-mail<input type="email" name="email" autocomplete="email"></label><label class="breed">Waar kunnen we mee helpen?<textarea name="bericht" rows="4"></textarea></label><button class="knop" type="submit" style="color:#fff">Verstuur bericht</button><p class="melding" role="status" hidden>Dit is een voorbeeld, er wordt niets verstuurd. Op de echte site komt hier het bestaande formulier.</p></form></div>
<div class="wrap voet-links"><div><h2>Diensten</h2>{li([(pag(d), f"{d['naam']} {P}") for d in S.DIENSTEN])}</div>
<div><h2>Snel naar</h2>{li([('#over-ons', 'Over ons'), ('#kosten', 'Kosten'), ('#vragen' if R == '' else '#vragen', 'Veelgestelde vragen'), ('contact/', 'Contact'), ('sitemap/', 'Sitemap')])}</div>
<div><h2>Contactinformatie</h2><ul class="info"><li>{IC['pin']}<span>{P} en omgeving</span></li><li>{BEL_TEL}</li><li>{IC['klok']}<span>Ma - Zo: 24/7 dag en nacht</span></li></ul></div></div>
<div class="wrap voet-onder"><img src="{R}media/logo-wit.webp" width="336" height="240" alt="" loading="lazy"><span>© {NAAM} 2026</span></div></footer>
<div class="belbalk">{knop()}<a class="knop" href="#contactformulier">Offerte</a></div>
<a class="avoro-pill" href="https://avoroweb.nl" target="_blank" rel="noopener" aria-label="Concept door AVORO webdesign"><span class="avoro-pill__dot" aria-hidden="true"></span><span>Concept <span class="avoro-pill__long">door </span><b>AVORO</b><span class="avoro-pill__long"> webdesign</span></span></a>
<script src="{R}site.js" defer></script>'''
BEL_TEL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.800 19.800 0 0 1-8.600-3.100 19.500 19.500 0 0 1-6-6A19.800 19.800 0 0 1 2.100 4.200 2 2 0 0 1 4.100 2h3a2 2 0 0 1 2 1.700c.1 1 .4 1.900.7 2.800a2 2 0 0 1-.5 2.100L8 9.900a16 16 0 0 0 6 6l1.300-1.300a2 2 0 0 1 2.100-.4c.9.3 1.800.6 2.800.7a2 2 0 0 1 1.700 2z"/></svg>' + f'<a href="{TEL}">{S.TEL}</a>'
def schema(hier, titel, desc, dienst=None):
    bedrijf = {'@type': 'Plumber', '@id': DOMEIN + '#bedrijf', 'name': NAAM, 'telephone': '+31' + S.TEL.replace(' ', '')[1:], 'url': DOMEIN, 'areaServed': {'@type': 'City', 'name': P}}
    g = [bedrijf, {'@type': 'WebPage', 'url': DOMEIN + hier, 'name': titel, 'description': desc, 'inLanguage': 'nl'}]
    if hier: g.append({'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': DOMEIN}, {'@type': 'ListItem', 'position': 2, 'name': titel.split(' | ')[0], 'item': DOMEIN + hier}]})
    if dienst: g.append({'@type': 'Service', 'name': f"{dienst['naam']} {P}", 'serviceType': dienst['naam'], 'areaServed': {'@type': 'City', 'name': P}, 'provider': {'@id': DOMEIN + '#bedrijf'}})
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False) + '</script>'
def schrijf(hier, titel, desc, inhoud, dienst=None, **kw):
    R = '../' if hier else ''
    t = f'''<!DOCTYPE html>
<html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titel}</title><meta name="description" content="{E(desc)}"><meta name="robots" content="noindex, nofollow">
<link rel="preload" href="{R}media/red-hat-display-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="icon" type="image/png" href="{R}media/favicon-512.png"><meta property="og:type" content="website"><meta property="og:title" content="{titel}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{DOMEIN}media/loodgieter-utrecht-preview.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><link rel="stylesheet" href="{R}stijl.css">
{schema(hier, titel, desc, dienst)}</head><body>
{kop(R, hier)}
<main id="inhoud">
{inhoud(R)}
</main>
{voet(R, **kw)}
</body></html>'''
    os.makedirs(os.path.join(UIT, hier), exist_ok=True); open(os.path.join(UIT, hier, 'index.html'), 'w', encoding='utf-8').write(t)
def offerte(): return f'<div class="knoppen">{knop(g="groot")}<a class="knop knop-lijn groot" href="#contactformulier">Offerte aanvragen</a></div>'
def home(R):
    lijst = [('Water en afvoer', [('Lekkage opsporen', 'lekdetectie'), ('Afvoer ontstoppen', 'afvoer-ontstoppen'), ('Riool ontstoppen', 'riool-ontstoppen'), ('Wc ontstoppen', 'wc-ontstoppen'), ('Daklekkage verhelpen', 'daklekkage')]),
             ('Reparatie en installatie', [('Waterleiding repareren', '#waterleiding'), ('Sanitair repareren', '#sanitair'), ('Kraan vervangen', '#sanitair'), ('Radiator repareren', '#cv'), ('Leidingwerk aanleggen', '#waterleiding')])]
    dl = ''.join(f'<div><h3>{k}</h3><ul>' + ''.join(f'<li>{IC["check"]}<a href="{h if h[0] == "#" else R + h + "-" + S.SLUG + "/"}">{n}</a></li>' for n, h in l) + '</ul></div>' for k, l in lijst)
    bl = ''
    for b in S.BLOKKEN:
        m = f'<a class="meer" href="{R}{b["link"]}-{S.SLUG}/">{b["linktekst"]}</a>' if b['link'] else ''
        bl += f'<article class="blok" id="{b["id"]}"><div class="blok-kop"><img class="breed-foto" src="{R}media/{b["foto"]}.webp" width="1100" height="619" alt="{b["alt"]}" loading="lazy"><span class="icoon">{IC[b["ic"]]}</span><h3>{b["kop"]}</h3></div><div class="blok-tekst">{ps(b["t"], R)}{m}</div></article>'
    lok = ''.join(f'<h3>{k}</h3>{ps(t, R)}' for k, t in S.LOKAAL)
    vd = ''.join(f'<li>{IC["check"]}<div><b>{a}</b><br>{b}</div></li>' for a, b in S.WAAROM)
    return f'''<section class="hero" id="top"><div class="wrap hero-in"><div><h1>{NAAM}</h1><p class="leus">Een telefoontje en we zijn onderweg!</p>{offerte()}</div>
<div class="hero-foto"><img src="{R}media/team2-hoog-1152.webp" srcset="{R}media/team2-hoog-700.webp 700w, {R}media/team2-hoog-1152.webp 1152w" sizes="(min-width:900px) 560px, 92vw" width="1152" height="743" alt="Het team van {NAAM}" fetchpriority="high"><div class="hero-score">{G}<b>4,9</b><div><span class="sterren" aria-hidden="true">{STER*5}</span><small>op Google</small></div></div></div></div></section>
<section class="onderhero"><div class="wrap">{usp()}<div class="tekst"><h2>Uw loodgieter in {P}</h2>{ps(S.INTRO, R)}</div></div></section>
<div style="height:clamp(48px,7vw,90px)"></div>
{spoedband(f'Met spoed een loodgieter in {P} nodig?', ps(S.SPOED, R))}
<section class="sectie diensten" id="diensten"><div class="wrap"><div class="diensten-kop"><h2>Onze loodgieters&shy;diensten</h2><p>{S.DIENST_INTRO}</p></div><div class="dienstlijst">{dl}</div></div></section>
<section class="sectie blokken"><div class="wrap">{bl}</div></section>
<section class="sectie ijs lokaal" id="problemen"><div class="wrap"><div class="tekst"><h2>Veelvoorkomende loodgieters&shy;problemen in {P}</h2><p>{S.LOKAAL_INTRO}</p>{lok}</div></div></section>
<section class="sectie kosten" id="kosten"><div class="wrap kosten-in"><div><h2>Wat kost een loodgieter in {P}?</h2>{ps(S.KOSTEN, R)}</div><aside class="hulp"><p>Hulp nodig? Bel ons gerust.</p>{knop()}<a class="knop knop-lijn" href="#contactformulier">Offerte aanvragen</a></aside></div></section>
<section class="sectie ijs" id="werkwijze"><div class="wrap twee"><h2>Onze werkwijze</h2>{stappen(S.WERKWIJZE)}</div></section>
<section class="sectie" id="over-ons"><div class="wrap sinds-in sinds"><img src="{R}media/team3-760.webp" srcset="{R}media/team3-760.webp 760w, {R}media/team3-1152.webp 1152w" sizes="(min-width:900px) 560px, 92vw" width="1152" height="648" alt="Loodgieters van het team" loading="lazy"><div><h2>Over ons</h2>{ps(S.OVER, R)}</div></div></section>
<section class="sectie voordelen"><div class="wrap"><h2>Waarom kiezen voor onze loodgieters?</h2><ul class="voordeel">{vd}</ul></div></section>
{reviews()}
<section class="sectie ijs" id="werkgebied"><div class="wrap"><div class="tekst"><h2>Loodgieter in {P} en omgeving</h2>{ps(S.WERKGEBIED, R)}</div></div></section>
<section class="sectie" id="wanneer"><div class="wrap"><div class="tekst"><h2>Wanneer schakelt u een loodgieter in {P} in?</h2>{ps(S.WANNEER, R)}</div></div></section>
{faq(S.VRAGEN, c='ijs')}
<section class="sectie" style="text-align:center"><div class="wrap"><h2>Merken waarmee wij werken</h2><p style="margin-top:12px">Voor reparaties en vervanging gebruiken we onderdelen van bekende merken.</p><ul class="merken">{''.join(f'<li>{m}</li>' for m in S.MERKEN)}</ul></div></section>'''
def kruimel(R, n): return f'<nav aria-label="Kruimelpad" style="display:block;position:static;background:none;border:0;padding:0"><ol class="kruimel" style="list-style:none;padding:0;margin-top:0"><li><a href="{R}" style="display:inline;padding:0;font:inherit;background:none">Home</a></li><li aria-current="page">{n}</li></ol></nav>'
def hero(R, h1, leus, foto=None, alt=''):
    f = f'<div class="hero-foto"><img src="{R}media/{foto}.webp" width="1100" height="710" alt="{alt}" fetchpriority="high"></div>' if foto else ''
    return f'<section class="hero dienst" id="top"><div class="wrap hero-in"{"" if foto else " style=grid-template-columns:1fr"}><div>{kruimel(R, h1)}<h1>{h1}</h1><p class="leus">{leus}</p>{offerte()}</div>{f}</div></section>'
def dienst(d):
    n = f"{d['naam']} {P}"
    def f(R):
        oz = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in d['oorz'])
        tp = ''.join(f'<li>{IC["check"]}<span>{t}</span></li>' for t in d['tips'])
        an = ''.join(f'<a href="{R}{pag(x)}">{x["naam"]} {IC["pijl"]}</a>' for x in S.DIENSTEN if x is not d)
        band = 'Ruikt u gas?' if d['slug'] == 'spoed-loodgieter' else f'Spoedservice in {P}'
        sp = d['spoed'].replace('Ruikt u gas? ', '')
        return f'''{hero(R, n, d['leus'], d['foto'], d['alt'])}
<section class="onderhero"><div class="wrap">{usp()}<div class="tekst">{ps(d['kort'], R)}</div></div></section>
<section class="sectie"><div class="wrap twee"><h2>{d['doen_kop']}</h2>{stappen(d['doen'])}</div></section>
<section class="sectie ijs"><div class="wrap"><h2>{d['oorz_kop']}</h2><p style="margin-top:14px">{d['oorz_intro']}</p><ul class="oorzaken">{oz}</ul></div></section>
<section class="sectie"><div class="wrap"><div class="tekst"><h2>{d['waarom_kop']}</h2>{ps(d['waarom'], R)}</div></div></section>
{spoedband(band, f'<p>{sp}</p>')}
<section class="sectie"><div class="wrap twee"><h2>{d['aanpak_kop']}</h2>{stappen(d['aanpak'])}</div></section>
<section class="sectie ijs kosten" id="kosten"><div class="wrap kosten-in"><div><h2>{d['kosten_kop']}</h2>{ps(d['kosten'], R)}</div><aside class="hulp"><p>Eerst weten wat het kost?</p>{knop()}<a class="knop knop-lijn" href="#contactformulier">Offerte aanvragen</a></aside></div></section>
<section class="sectie"><div class="wrap twee"><h2>{d['tips_kop']}</h2><ul class="tips">{tp}</ul></div></section>
{reviews().replace('class="sectie reviews"', 'class="sectie reviews" style="padding-top:0"')}
{faq(d['vragen'], c='ijs')}
<section class="sectie"><div class="wrap"><h2>Bekijk ook onze andere diensten</h2><div class="links">{an}</div></div></section>'''
    return f
def contact(R): return f'''{hero(R, f'Contact {NAAM}', 'Dag en nacht bereikbaar voor al uw vragen')}
<section class="sectie"><div class="wrap"><div class="tekst"><h2>Contactgegevens en openingstijden</h2>{ps(S.CONTACT_INTRO, R)}</div>
<ul class="contactrij"><li><b>Telefoon</b><a href="{TEL}" style="color:var(--blauw-d);font-weight:700">{S.TEL}</a></li><li><b>Openingstijden</b>Maandag tot en met zondag, 24 uur per dag</li><li><b>Werkgebied</b>{P}, {S.OMGEVING}</li></ul></div></section>
<section class="sectie ijs"><div class="wrap twee"><h2>Wat gebeurt er na uw telefoontje?</h2>{stappen(S.WERKWIJZE)}</div></section>'''
def sitemap(R):
    l = [('', 'Home')] + [(pag(d), f"{d['naam']} {P}") for d in S.DIENSTEN] + [('contact/', 'Contact')]
    return f'''{hero(R, 'Sitemap', f'Alle pagina’s van {NAAM}')}<section class="sectie"><div class="wrap"><ul class="kaartlijst">{''.join(f'<li><a href="{R}{h}">{n}</a></li>' for h, n in l)}</ul></div></section>'''
schrijf('', f'{NAAM} | 24/7 Spoedservice | {S.TEL}', f'Loodgieter in {P} nodig? Wij helpen bij lekkages, verstoppingen en leidingwerk. Dag en nacht bereikbaar en vooraf een prijsopgave. Bel {S.TEL}.', home)
for d in S.DIENSTEN: schrijf(pag(d), f"{d['naam']} {P} | 24/7 bereikbaar | {S.TEL}", d['desc'], dienst(d), dienst=d)
schrijf('contact/', f'Contact {NAAM} | 24/7 bereikbaar | {S.TEL}', f'Neem contact op met {NAAM}. Bel dag en nacht {S.TEL} of vul het formulier in voor een offerte.', contact, formkop='Stuur ons een bericht')
schrijf('sitemap/', f'Sitemap {NAAM}', f'Overzicht van alle pagina’s van {NAAM}.', sitemap)
css = open(os.path.join(HIER, 'stijl.css'), encoding='utf-8').read().replace('../media/', 'media/')
open(os.path.join(UIT, 'stijl.css'), 'w', encoding='utf-8').write(css)
pil = '''(function(){var av=document.querySelector('.avoro-pill');if(!av)return;var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
function B(){var m=innerWidth<821,w=av.offsetWidth,h=av.offsetHeight;return{x0:8,x1:Math.max(8,innerWidth-w-8),y0:m?74:96,y1:Math.max(m?74:96,innerHeight-h-(m?130:96))}}
var b=B(),x=b.x0+12,y=b.y0+(b.y1-b.y0)*.35,a=0.62,vx=Math.cos(a),vy=Math.sin(a),hold=false,last=0;
function put(){av.style.setProperty('--ax',x.toFixed(1)+'px');av.style.setProperty('--ay',y.toFixed(1)+'px')}
if(reduce){x=b.x1;y=b.y0;put();return}
['pointerenter','focus'].forEach(function(e){av.addEventListener(e,function(){hold=true})});['pointerleave','blur'].forEach(function(e){av.addEventListener(e,function(){hold=false})});
addEventListener('resize',function(){b=B();x=Math.min(Math.max(x,b.x0),b.x1);y=Math.min(Math.max(y,b.y0),b.y1)});
function step(t){var dt=last?Math.min(.05,(t-last)/1000):0;last=t;if(!hold){var sp=innerWidth<821?36:48;b=B();x+=vx*sp*dt;y+=vy*sp*dt;if(x<=b.x0){x=b.x0;vx=Math.abs(vx)}else if(x>=b.x1){x=b.x1;vx=-Math.abs(vx)}if(y<=b.y0){y=b.y0;vy=Math.abs(vy)}else if(y>=b.y1){y=b.y1;vy=-Math.abs(vy)}put()}requestAnimationFrame(step)}
put();requestAnimationFrame(step)})();'''
open(os.path.join(UIT, 'site.js'), 'w', encoding='utf-8').write('''(function(){var b=document.body,m=document.querySelector('.menuknop'),s=document.querySelector('.met-sub'),k=s.querySelector('button');
function menu(o){b.classList.toggle('menu-open',o);m.setAttribute('aria-expanded',o)}function sub(o){s.classList.toggle('open',o);k.setAttribute('aria-expanded',o)}
m.addEventListener('click',function(){menu(!b.classList.contains('menu-open'))});k.addEventListener('click',function(){sub(!s.classList.contains('open'))});
document.addEventListener('click',function(e){if(!s.contains(e.target))sub(false)});document.addEventListener('keydown',function(e){if(e.key==='Escape'){sub(false);menu(false)}});
document.querySelectorAll('#menu a').forEach(function(a){a.addEventListener('click',function(){menu(false);sub(false)})});
document.querySelector('form').addEventListener('submit',function(e){e.preventDefault();this.querySelector('.melding').hidden=false})})();
''' + pil)
print('klaar')
