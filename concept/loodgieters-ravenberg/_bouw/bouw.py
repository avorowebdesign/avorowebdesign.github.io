import zlib
#!/usr/bin/env python3
"""Bouwt de Ravenberg-concept-site (ontwerp 1) als statische pagina's. Gebruik: python3 bouw.py <uitvoermap>"""
import html, json, os, re, sys
from data import DIENSTEN, px
from blogs1 import BLOGS1
from blogs2 import BLOGS2
BLOGS = BLOGS1 + BLOGS2
from blogs_extra1 import EXTRA1
from blogs_extra2 import EXTRA2
for _b in BLOGS: _b['secties'] = list(_b['secties']) + [list(x) for x in {**EXTRA1, **EXTRA2}[_b['slug']]]
# boiler is geen dienst meer (klant, 17 dec): blog erover eruit, verwijzingen opschonen
BLOGS = [b for b in BLOGS if b['slug'] != 'boiler-ontkalken']
BL = {b['slug']: b for b in BLOGS}
for _b in BLOGS: _b['verwant'] = [v for v in _b.get('verwant', []) if v in BL]
BLOGDATUM = '2026-12-07'
from data2 import NIEUWE_DIENSTEN, PROV, ALGEMENE_VRAGEN, KOSTEN_OPBOUW, KOSTEN_WIE, KOSTEN_TIPS
DIENSTEN = DIENSTEN + NIEUWE_DIENSTEN
# dienstenlijst van de klant (10 dec): hernoemen, zes nieuwe diensten, volgorde
from data3 import HERNOEM, VOLGORDE, DIENSTEN3, BLOGDIENST, EXTRABLOGS, TREFWOORD
DIENSTEN = DIENSTEN + DIENSTEN3
for _d in DIENSTEN: _d.update(HERNOEM.get(_d['slug'], {}))
DIENSTEN.sort(key=lambda d: VOLGORDE.index(d['slug']))
DIENSTEN = [d for d in DIENSTEN if d['slug'] != 'boiler']
from vragen_extra import EXTRA_VRAGEN
assert set(EXTRA_VRAGEN) == {d['slug'] for d in DIENSTEN}
for _d in DIENSTEN:
    assert not {q for q, _ in _d['vragen']} & {q for q, _ in EXTRA_VRAGEN[_d['slug']]}, _d['slug']
    _d['vragen'] = list(_d['vragen']) + EXTRA_VRAGEN[_d['slug']]
def durl(d): return d.get('url', d['slug'])
PROVINCIES = [p['naam'] for p in PROV]
PV = {p['naam']: p for p in PROV}
# plaatsen: gemaakt door maak_plaatsen.py (4pp + CBS 2023), grootste eerst
PL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plaatsen.json'), encoding='utf-8'))
for _p in PL: _p['groot'] = True
PL += json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dorpen.json'), encoding='utf-8'))
for _p in PL: _p['net'] = {'03425': '0342', '0075': '0597'}.get(_p['net'], _p['net'])   # twee fouten in het bronbestand
PL.sort(key=lambda p: -p['n'])
from wijken import WIJKEN, SOORT
from wijken2 import W2
from plaatsen2 import PL2
from plaatsen3 import PL3
from stad_diep import STADDIEP
from stad_diep2 import PLAATSDIEP
from gem_diep import GEMDIEP
import plaats_blok as PB
from wijken3a import W3A
from wijken3b import W3B
W3 = {**W3A, **W3B}
STADDIEP = {**PLAATSDIEP, **STADDIEP}
PL2.update(PL3)
# Geschiedenis en plaatsweetjes weg (feedback klant 19 dec): schrap.json bevat per tekst de zinnen die vervallen.
# Sleutel "SD|slug|i", "GEM|gemeente|i" (i = -1 is de openingszin) of "PL2|plaats|0"; waarde = indexen van zinnen.
def _schrap():
    pad = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'schrap.json')
    if not os.path.exists(pad): return
    weg = json.load(open(pad, encoding='utf-8'))
    def snij(t, idx):
        z = re.split(r'(?<=[.!?])\s+', t.strip())
        return ' '.join(x for i, x in enumerate(z) if i not in set(idx))
    for sleutel, idx in weg.items():
        if not idx: continue
        bron, naam, i = sleutel.split('|'); i = int(i)
        if bron == 'PL2':
            if naam in PL2:
                PL2[naam] = snij(PL2[naam], idx)
                if not PL2[naam]: del PL2[naam]
        else:
            D = STADDIEP if bron == 'SD' else GEMDIEP
            if naam not in D: continue
            z, delen = D[naam]
            if i == -1: z = snij(z, idx)
            else: delen = [(h, snij(x, idx) if k == i else x) for k, (h, x) in enumerate(delen)]
            D[naam] = (z, [(h, x) for h, x in delen])
    for D in (STADDIEP, GEMDIEP):
        for k in list(D):
            z, delen = D[k]
            delen = [(h, re.sub(r'\b(dus|daardoor|daarna) ', '', x) if re.match(r'[^.]*\b(dus|daardoor|daarna)\b', x) and (bron_weg := (('SD|' if D is STADDIEP else 'GEM|') + k)) and any(s.startswith(bron_weg + '|') and weg[s] for s in weg) else x) for h, x in delen]
            D[k] = (z, [(h, x) for h, x in delen if x.strip()])
    # alinea's die door het schrappen zonder plaatsnaam beginnen, krijgen de naam terug; een loshangend "dus" of "daarna" vervalt
    for sleutel, idx in weg.items():
        bron, naam, i = sleutel.split('|')
        if bron != 'PL2' or not idx or naam not in PL2: continue
        t = PL2[naam]
        if 0 in idx:
            t = re.sub(r'^Het dorp zelf ', naam + ' zelf ', t)
            t = re.sub(r'^Het dorp ', naam + ' ', t)
            t = re.sub(r'^Het (ligt|is|heeft|was|groeide)\b', naam + r' \1', t)
        t = re.sub(r'\b(dus|daardoor|daarna) ', '', t)
        PL2[naam] = t
_schrap()
# Weetjes die niets met loodgieterswerk te maken hebben (snelweg, toerisme, bezienswaardigheden) gaan eruit.
_TRIV = re.compile(r"\bA\d{1,2}\b|snelweg|Betuweroute|hogesnelheidslijn|\bHSL\b|museum|corso|festival|toerist|bezoekers|hunebed|Van Gogh|bombardement|vuurtoren|walvisvaarders|Hanzestad|Hanzetijd|beroemd|bekend om|bekend van|is (in de \w+ eeuw )?ontstaan|eeuw ontstaan|eeuw begonnen|gesticht|Oogstfeest|carnaval|kermis|Spinoza|begraafplaats|pretpark|wielerronde|windmolens|bekendste|langste en oudste|bakermat|Market Garden|Abel Tasman|basiliek|\bborg\b|Stelling van|kazerne|oefenterrein|bekend is van|kampeerterrein|jachthaven|Muiderslot|veiling|gasopslag|Kleefs|met de punter|kerktoren")
_NUT = re.compile(r"leiding|riool|afvoer|\bput|grondwater|klei\b|kleigrond|zand|\bveen|löss|verzak|fundering|palen|kelder|kruipruimte|woningen|huizen|flats|panden|bouw|dak|water|vorst|sanitair|ketel|wijk", re.I)
_WEG = re.compile(r",? (en )?(vlak |direct )?(aan|bij|langs|onder) (de afslag van |het knooppunt van |de brug van )?de A\d{1,2}((,| en) de A\d{1,2})*(?=[,.]| en | met )")
_VERB = [('Achter het lint is na 1960 gebouwd. ', ''), ('De stad is na de oorlog grotendeels herbouwd; De Schooten en Julianadorp zijn van later.', 'De stad is na de oorlog grotendeels herbouwd.'), ('Wijk ligt aan de Lek, op een oeverwal.', 'Wijk ligt aan de Lek.'),
         ('lang en dun, langs', 'lang en smal, langs'), ('In 1953 stond het onder water. ', ''), ('De huizen zijn oud of van de herbouw.', 'De huizen zijn oud of na 1953 herbouwd.'),
         ('In die wijken liggen de leidingen van één generatie.', 'In die wijken zijn de leidingen even oud en verslijten ze tegelijk.'), ('De bodem is afgegraven.', 'Het veen is hier afgegraven.'), ('De afstand tot de stad is groot. ', ''),
         ('Het water is hard.', 'Het water is hard, wat kalkaanslag geeft in kranen en ketels.'), ('Daar zien we vooral vragen over', 'Daar krijgen we vooral vragen over'), ('in de Peelrand', 'aan de rand van de Peel'),
         ('In de zomer verdubbelt het aantal mensen door de vakantieparken.', 'Er staan veel recreatiewoningen.'), ('Voor het riool onder de straat en het drinkwater is in Amsterdam Waternet de partij.', 'Het riool onder de straat en het drinkwater zijn in Amsterdam van Waternet.'),
         ('tussen de duinen en West-Friesland', 'in West-Friesland'), (', mede door de medische-apparatenfabriek aan de rand', ''), ('Het dorp is in de oorlog verwoest en heeft een naoorlogs centrum.', 'Het dorp heeft een naoorlogs centrum.'),
         ('Dat zijn tienduizenden woningen met', 'Dat zijn veel woningen met'), ('Aan de noordkant ligt het Haagse Wateringse Veld', 'Daarnaast ligt het Haagse Wateringse Veld'), ('het bekendste waterdorp van het land', 'een waterdorp'), ('Het is het langste en oudste dorp van de Zaanstreek. ', ''),
         ('loften', 'lofts'), ('aan het Krabbenkreek', 'aan de Krabbenkreek'), ('Nergens staan zoveel portiekwoningen als hier.', 'Den Haag heeft veel portiekwoningen.'), ('een wc die niet meer wegloopt', 'een wc die niet meer doorspoelt'), ('Aan de randen liggen Nesselande en Carnisselande', 'Aan de rand ligt Nesselande'), ('Het Bergkwartier heeft bomen en wortels.', 'In het Bergkwartier staan veel oude bomen, met wortels die de riolering in groeien.'), ('Het grondwater in het dorp voelt dat verschil. ', ''), ('Zout en wind zitten hier overal in.', 'Zout en wind tasten hier alles aan wat buiten zit.')]
_EIGEN = re.compile(r'leiding|riool|afvoer|grondwater|klei\b|kleigrond|zand|\bveen|löss|verzak|fundering|palen|kelder|kruipruimte|woningen|huizen|flats|panden|gebouwd|nieuwbouw|\bnat|kwel|\blaag\b|bodem|\bgrond\b|polder|dijk|vorst|water', re.I)
_NIET = re.compile(r'beving|aardbeving|gesloopt|versterkt|katholiek|protestant|kerk|kasteel|standbeeld|geboortedorp|raadhuis|landgoed|museum|bedevaart|enclave|metro|\btoren|molens|witte stadje|wit gekalkt|bekend|aardwarmte|tuinders|België|Belgi', re.I)
def _weetjes(t, eerste_blijft):
    t = _WEG.sub('', t.strip()); t = re.sub(r'\b(ligt|staat), ', r'\1 ', t)
    for _a, _b in _VERB: t = t.replace(_a.strip(), _b.strip())
    t = re.sub(r'  +', ' ', t).strip()
    t = re.sub(r'\b(is|zijn) van de jaren\b', r'\1 uit de jaren', t); t = re.sub(r', (met|rond) een (oude? |Romaanse |grote )?(kasteel|kerk|kerktoren|molen|toren)(?=[.,])', '', t)
    z = re.split(r'(?<=[.!?])\s+', t.strip()); uit = []
    for k, x in enumerate(z):
        volgt = z[k + 1] if k + 1 < len(z) else ''
        if eerste_blijft and k == 0 and _TRIV.search(x):
            kort = re.split(r', | en (?=heeft|is bekend)|: ', x)[0].rstrip('.')
            if len(kort.split()) >= 4 and not _TRIV.search(kort): x = kort + '.'
        if _TRIV.search(x) and not _NUT.search(x) and not (eerste_blijft and k == 0) and not re.match(r'(Ze|Die|Dat|Deze|Daar\w*|Hier|Eromheen)\b', volgt): continue
        uit.append(x)
    if uit: uit[0] = re.sub(r'^(\w+ \w+) dus ', r'\1 ', uit[0])
    return ' '.join(uit)
for _D in (STADDIEP, GEMDIEP):
    for _k in list(_D): _D[_k] = (_D[_k][0], [(h, y) for h, y in ((h, _weetjes(x, False)) for h, x in _D[_k][1]) if y.strip()])
for _k in list(PL2): PL2[_k] = _weetjes(PL2[_k], True)
def _kop(h):
    if re.search(r'\btot\b|vanaf|\d{4}.*\d{4}', h): return h
    h2 = re.sub(r'\s*(en|,)?\s*\b(19[0-5]\d)\b', '', h).strip(' ,')
    h2 = re.sub(r'^(Herbouwd|Verwoest|Na de ramp|De ramp)\b.*$', 'Bouwperiode', h2)
    if re.fullmatch(r'Na (14 mei )?19(40|44|45)', h.strip()): return 'Wederopbouw'
    return h2 or 'Bouwperiode'
for _D in (STADDIEP, GEMDIEP):
    for _k in list(_D): _D[_k] = (_D[_k][0], [(_kop(h), x) for h, x in _D[_k][1]])
# Per gemeente: de officiële pagina over een verstopt riool (opgezocht 19 dec 2026, zie gemeenten_riool.json).
# Alleen wat op de site van de gemeente zelf stond; ontbreekt iets, dan noemen we het niet.
_gr = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gemeenten_riool.json')
GEMRIOOL = json.load(open(_gr, encoding='utf-8')) if os.path.exists(_gr) else {}
def rioolblok(gem, gemn, kz):
    g = GEMRIOOL.get(gem) or {}
    zeker = g.get('zeker') == 'ja' and (g.get('url') or '').startswith('https://')
    putnaam = (g.get('naam_putje') or 'ontstoppingsputje') if zeker else 'ontstoppingsputje'
    putnaam = putnaam.replace('erfafscheidings', 'erfscheidings')
    het = putnaam.endswith(('je', 'stuk', 'punt')); lw, dat, hij = ('het', 'Dat', 'het') if het else ('de', 'Die', 'hij')
    wijst = 'een leeg putje' if putnaam.endswith('je') else f'een lege {putnaam}' if not het else f'een leeg {putnaam}'
    vol = 'een vol putje' if putnaam.endswith('je') else f'een volle {putnaam}' if not het else f'een vol {putnaam}'
    st = [[('Huurt u de woning?', 'Bel dan eerst uw verhuurder of de woningcorporatie. Die bepaalt wie er komt.'),
           ('Bent u huurder?', 'Meld de verstopping dan bij uw verhuurder. Die regelt wie er komt.')][kz('rh', 2)]]
    if zeker and g.get('putje') == 'vol_gemeente':
        st.append([(f'Kijk in {lw} {putnaam}', f'{dat} zit bij de erfgrens. Is {hij} leeg, dan zit de verstopping waarschijnlijk op uw eigen terrein. Staat {hij} vol, dan zit de verstopping waarschijnlijk in het riool van de gemeente.'),
                   (f'Zoek {lw} {putnaam} op', f'Daar ziet u waar de verstopping zit. Is {hij} leeg, dan ligt het aan de leiding op uw eigen terrein. Staat {hij} vol, dan ligt het aan het riool van de gemeente.')][kz('rp', 2)])
    else:
        st.append([('Kijk in het ontstoppingsputje', 'Bij veel huizen zit bij de erfgrens een putje in de afvoer. Is het leeg, dan zit de verstopping meestal op uw eigen terrein. Staat het vol, dan zit hij meestal in het riool van de gemeente.'),
                   ('Zoek het ontstoppingsputje', 'Dat ligt meestal op de grens van uw perceel. Een leeg putje wijst meestal op een verstopping op uw eigen terrein, een vol putje op een verstopping in het riool van de gemeente.')][kz('rp', 2)])
    if (zeker and g.get('buren')) or not zeker:
        st.append([('Hebben de buren ook last?', 'Loopt het water bij meerdere huizen niet weg, dan zit de verstopping waarschijnlijk in het riool van de gemeente.'),
                   ('Vraag het de buren', 'Hebben zij hetzelfde probleem, dan ligt het vrijwel zeker aan het riool onder de straat.')][kz('rb', 2)])
    # Telefoonnummers nemen we niet over: ze zijn niet letterlijk nagelezen. De link naar de gemeente is de bron.
    if zeker and re.search(r'waternet\.nl|buha\.nl', g.get('url') or ''):
        _b = 'Waternet' if 'waternet' in g['url'] else 'Buha'
        hoe = f'In {gemn} meldt u dat bij {_b}, dat het riool voor de gemeente beheert. Hoe dat gaat, staat op de pagina hieronder.'
    elif zeker: hoe = [f'Meld het bij de gemeente {gemn}. Hoe dat gaat, staat op de pagina hieronder.', f'Geef het door aan de gemeente {gemn}. Op de pagina hieronder staat hoe u dat meldt.'][kz('rm', 2)]
    else: hoe = f'Meld het bij de gemeente {gemn}. Op de website van de gemeente staat hoe u dat doet.'
    st.append((['Verstopping bij de gemeente', 'Ligt het aan het riool van de gemeente?'][kz('rg', 2)], hoe))
    st.append([('Verstopping op eigen terrein', 'Dan schakelt u zelf een loodgieter in. Bel ons, dan maken we de leiding vrij en zoeken we de oorzaak.'),
               ('Ligt het op uw eigen grond?', 'Dan is het aan u als eigenaar. Bel ons, dan ontstoppen we de leiding en kijken we waardoor hij dichtzat.')][kz('re', 2)])
    slot = ['Weet u niet waar de verstopping zit? Bel ons, dan kijken we mee voordat u kosten maakt.', 'Twijfelt u aan welke kant van de erfgrens de verstopping zit? Bel ons, dan helpen we u dat eerst uit te zoeken.'][kz('rs', 2)]
    if zeker:
        host = re.sub(r'^https://(www\.)?', '', g['url']).split('/')[0]
        slot = f'De uitleg voor {E(gemn)} staat op <a href="{E(g["url"])}" rel="noopener">{E(host)}</a>. ' + slot
    return st, slot
from dienststad import DS
from dienststad2 import P2, INTRO2, VR2
from dienststad3 import EIGEN
from diep1 import DIEP1
from diep2 import DIEP2
DIEP = {**DIEP1, **DIEP2}
from dienststad4 import DS4, P4, INTRO4, VR4, E4
DS.update(DS4); P2.update(P4); INTRO2.update(INTRO4); VR2.update(VR4); EIGEN.update(E4)
# 20 dec: gemeente per plaats nagelopen; deze stonden bij de verkeerde gemeente
GEMFIX = {'leiderdorp': 'Leiderdorp', 'drunen': 'Heusden', 'hoenderloo': 'Apeldoorn', 'kerk-avezaath': 'Buren'}
for _p in PL:
    if _p['slug'] in GEMFIX: _p['gem'] = GEMFIX[_p['slug']]
for _p in PL:
    if _p['slug'] in WIJKEN: _p['wijken'] = [w[0] for w in WIJKEN[_p['slug']]]
STEDEN = [(p['naam'], p['slug'], p['prov'], p['net'], p['wijken'], p['buren'], p['zin']) for p in PL]
PX = {p['slug']: p for p in PL}
def wijkdeel(slug, w): return re.sub(r'[^a-z0-9]+', '-', re.sub('^' + re.escape(PX[slug]['naam']) + ' ', '', w).lower()).strip('-')
def wijklink(slug, w): return 'wijk-' + slug + '-' + wijkdeel(slug, w) + '.html'
WIJKPAGINAS = {(s, w[0]): w for s, l in WIJKEN.items() for w in l}
def _afstand(a, b):
    import math
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(h))
# 'nabij' en 'km' (hemelsbreed): voor een dorp de dichtstbijzijnde van de 300 grotere plaatsen, voor een grotere plaats
# de dichtstbijzijnde duidelijk grotere. De vijftien steden met stadsdelen en plaatsen zonder buur binnen 40 km krijgen geen afstandszin.
_GROOT = [q for q in PL if q.get('groot')]
for _p in PL:
    _k = [(_afstand(_p, q), q) for q in _GROOT if q['slug'] != _p['slug'] and (not _p.get('groot') or q['n'] >= _p['n'] + 2)]
    _zelfde = [x for x in _k if x[1]['prov'] == _p['prov'] and x[0] <= 30]   # liefst een plaats in de eigen provincie
    _d, _q = min(_zelfde or _k, key=lambda x: x[0]) if _k else (99, None)
    if _q and _d <= 40 and _p['slug'] not in WIJKEN: _p['nabij'], _p['km'] = _q['naam'], round(_d)
    else: _p['km'] = 0
from reviews import REVIEWS

UIT = sys.argv[1]
BASIS = 'https://avoroweb.nl/concept/loodgieters-ravenberg/ontwerp-1/'
# Live zetten: LIVE=1 DOMEIN=https://www.domein.nl/ python3 bouw.py <map>
# Dan: geen noindex, geen conceptmelding, adressen vanaf de hoofdmap, en robots.txt erbij.
LIVE = os.environ.get('LIVE') == '1'
if LIVE: BASIS = os.environ['DOMEIN'].rstrip('/') + '/'
VANDAAG = '2026-12-07'
CSS = open(os.path.join(os.path.dirname(__file__), 'stijl.css')).read()
import re
CSS = re.sub(r'/\*.*?\*/', '', CSS, flags=re.S)
CSS = '\n'.join(l.strip() for l in CSS.splitlines() if l.strip() and 'avoro' not in l)
from nummers import NUMMERS, HOOFD, nummer, tellink
TEL = HOOFD
E = html.escape
D = {d['slug']: d for d in DIENSTEN}
S = {s[1]: s for s in STEDEN}

TELSVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
PIJL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

def stadlink(s): return f'loodgieter-{s}.html'

# ---------- adressen ----------
# In de code heeft elke pagina een korte naam (lekkage.html). ROUTES bepaalt het echte adres.
# Bij het wegschrijven worden alle links, schema-adressen en bestanden omgezet (routeer).
ROOT = '/' if LIVE else '/concept/loodgieters-ravenberg/ontwerp-1/'
def pslug(p): return p.lower().replace(' ', '-')
def provlink(p): return 'provincie-' + pslug(p) + '.html'
ROUTES = {'index.html': '', 'diensten.html': 'diensten/', 'werkgebied.html': 'loodgieter/', 'kosten.html': 'kosten/', 'vragen.html': 'vragen/', 'over-ons.html': 'over-ons/', 'contact.html': 'contact/',
          'privacy.html': 'privacy/', 'voorwaarden.html': 'voorwaarden/', 'overzicht.html': 'sitemap/', 'vacatures.html': 'vacatures/'}
for _d in DIENSTEN: ROUTES[_d['slug'] + '.html'] = 'diensten/' + durl(_d) + '/'
ROUTES['blog.html'] = 'blog/'
for _b in BLOGS: ROUTES['blog-' + _b['slug'] + '.html'] = 'blog/' + _b['slug'] + '/'
for _p in PROVINCIES: ROUTES[provlink(_p)] = 'loodgieter/' + pslug(_p) + '/'
for _s in STEDEN: ROUTES[stadlink(_s[1])] = 'loodgieter/' + pslug(_s[2]) + '/' + _s[1] + '/'
for (_sl, _wn) in WIJKPAGINAS: ROUTES[wijklink(_sl, _wn)] = ROUTES[stadlink(_sl)] + wijkdeel(_sl, _wn) + '/'
DS['verstopping'].update(h1='Afvoer ontstoppen {s}', titel='Afvoer ontstoppen {s} | Verstopping verhelpen', kop='Ontstoppen per stadsdeel')
DS['riolering'].update(h1='Riool ontstoppen {s}', titel='Riool ontstoppen {s} | Inspectie en herstel')
DS['cv-ketel'].update(h1='Cv-ketel reparatie {s}', titel='Cv-ketel reparatie {s} | Storing en onderhoud')
DS['kranen-sanitair'].update(h1='Sanitair {s}', titel='Sanitair {s} | Kranen en toiletten repareren en plaatsen')
DIENST_PER_STAD = False   # klant 17 dec: steden en wijken alleen voor 'loodgieter + plaats', niet per dienst
if not DIENST_PER_STAD: DS = {}
DSD = [d for d in DIENSTEN if d['slug'] in DS]   # diensten met een pagina per stad
for _d in DSD:
    for _sl in WIJKEN: ROUTES[f'ds-{_d["slug"]}-{_sl}.html'] = 'diensten/' + durl(_d) + '/' + _sl + '/'
# oude platte adressen van het eerste concept blijven werken (sturen door)
OUD = {'tarieven.html': 'kosten.html', 'werkgebied.html': 'werkgebied.html', 'over-ons.html': 'over-ons.html', 'contact.html': 'contact.html'}
for _s in ('lekkage', 'verstopping', 'riolering', 'cv-ketel', 'kranen-sanitair', 'lekdetectie'): OUD[_s + '.html'] = _s + '.html'
for _s in STEDEN:
    if _s[6]: OUD[stadlink(_s[1])] = stadlink(_s[1])   # alleen de 26 plaatsen van het eerste concept

def doel(naam, frag):
    if naam not in ROUTES: raise SystemExit('Onbekende interne link: ' + naam)
    return ROUTES[naam] + (frag or '')
def routeer(t):
    t = re.sub(re.escape(BASIS) + r'([a-z0-9-]+\.html)(#[\w-]+)?', lambda m: BASIS + doel(m.group(1), m.group(2)), t)
    t = re.sub(r'(href|action|data-u)="([a-z0-9-]+\.html)(#[\w-]+)?"', lambda m: f'{m.group(1)}="{ROOT}{doel(m.group(2), m.group(3))}"', t)
    t = re.sub(r'(["(\s,])media/', lambda m: m.group(1) + ROOT + 'media/', t)
    t = t.replace('src="app.js"', f'src="{ROOT}app.js"')
    return t

ORG = {"@type": "Plumber", "@id": BASIS + "#bedrijf", "name": "Ravenberg Loodgieters", "url": BASIS, "telephone": "+31" + HOOFD.replace(" ", "")[1:],
       "logo": BASIS + "media/logo.png", "image": BASIS + "media/team2-1400.webp",
       "description": "Loodgieter voor lekkage, verstopping, riolering, cv-ketel, kranen en sanitair en lekdetectie. Dag en nacht bereikbaar.",
       "areaServed": [{"@type": "AdministrativeArea", "name": p} for p in PROVINCIES],
       "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "00:00", "closes": "23:59"}],
       "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Diensten", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": d['naam'], "url": BASIS + d['slug'] + '.html'}} for d in DIENSTEN]}}
SITE = {"@type": "WebSite", "@id": BASIS + "#site", "name": "Ravenberg Loodgieters", "url": BASIS, "inLanguage": "nl-NL", "publisher": {"@id": BASIS + "#bedrijf"}}

def kanaal(tel):
    return {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": "+31" + tel.replace(" ", "")[1:], "contactType": "customer service", "areaServed": "NL", "availableLanguage": "nl"}}

def kruimel_schema(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASIS + u} for i, (n, u) in enumerate(items)]}

def faq_schema(vragen):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": v, "acceptedAnswer": {"@type": "Answer", "text": a}} for v, a in vragen]}

def head(pad, titel, desc, schema, lcp=None):
    # titels blijven binnen wat Google toont: bij een lange titel vervalt eerst ' | Ravenberg', dan ' | 24/7'
    if len(titel) > 62 and titel.endswith(' | Ravenberg'): titel = titel[:-len(' | Ravenberg')]
    if len(titel) > 62: titel = titel.replace(' | 24/7 | ', ' | ')
    graph = json.dumps({"@context": "https://schema.org", "@graph": [ORG, SITE] + schema}, ensure_ascii=False, separators=(',', ':'))
    pre = ''
    if lcp:
        if lcp[0].startswith('http'):
            pre = f'<link rel="preconnect" href="https://images.pexels.com" crossorigin><link rel="preload" as="image" href="{E(lcp[0])}" imagesrcset="{E(lcp[1])}" imagesizes="{lcp[2]}" fetchpriority="high">'
        else:
            pre = f'<link rel="preload" as="image" href="{lcp[0]}" imagesrcset="{lcp[1]}" imagesizes="{lcp[2]}" fetchpriority="high">'
    return f'''<!DOCTYPE html>
<html lang="nl"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="{'index, follow, max-image-preview:large' if LIVE else 'noindex, nofollow'}">
<title>{E(titel)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{BASIS}{pad}">
<meta property="og:type" content="website"><meta property="og:locale" content="nl_NL"><meta property="og:site_name" content="Ravenberg Loodgieters"><meta property="og:title" content="{E(titel)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{BASIS}{pad}"><meta property="og:image" content="{BASIS}media/team2-1400.webp">
<meta name="theme-color" content="#07111f">
<link rel="preload" href="media/archivo-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
{pre}
<link rel="icon" type="image/png" href="media/favicon.png"><link rel="apple-touch-icon" href="media/apple-touch-icon.png">
<style>{CSS}</style>
<script type="application/ld+json">{graph}</script>
<script src="app.js" defer></script>
</head><body>
<a class="skip" href="#inhoud">Naar de inhoud</a>
'''

def kop(actief=''):
    dl = ''.join(f'<li><a href="{d["slug"]}.html">{d["naam"]}</a></li>' for d in DIENSTEN) + '<li><a href="diensten.html">Alle diensten</a></li>'
    def a(href, naam, key):
        return f'<a href="{href}"{" aria-current=\"page\"" if actief == key else ""}>{naam}</a>'
    mob_d = ''.join(f'<li class="mob-sub"><a href="{d["slug"]}.html">{d["naam"]}</a></li>' for d in DIENSTEN)
    return f'''<div class="balk"><a href="#bellen">{IC['klok']}<span>24/7 spoedservice</span><i aria-hidden="true"></i><b>Bel <span class="nr leeg">{TEL}</span></b></a></div>
<header class="kop {'kop-vlak' if actief else 'kop-foto'}"><div class="wrap">
<a class="merk" href="index.html" aria-label="Ravenberg Loodgieters, naar de homepage"><img class="logo-w" src="media/logo-wit.webp" width="312" height="96" alt="Ravenberg Loodgieters"><img class="logo-k" src="media/logo.webp" width="312" height="96" alt=""></a>
<nav aria-label="Hoofdmenu">{a('index.html','Home','home')}<div class="nav-item{' actief' if actief == 'diensten' else ''}"><button type="button" aria-expanded="false" aria-controls="uitklap">Diensten</button><div class="uitklap" id="uitklap"><ul>{dl}</ul></div></div>{a('werkgebied.html','Werkgebieden','werkgebied')}{a('kosten.html','Tarieven','kosten')}{a('over-ons.html','Over ons','over')}{a('vragen.html','Veelgestelde vragen','vragen')}{a('blog.html','Blog','blog')}{a('vacatures.html','Vacatures','vacatures')}{a('contact.html','Contact &amp; offerte','contact')}</nav>
<a class="kop-bel" href="#bellen" aria-label="Bel Ravenberg Loodgieters">{TELSVG}<span>Bel direct</span></a>
<button class="menuknop" type="button" aria-expanded="false" aria-controls="mobmenu" aria-label="Menu openen"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="square" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
</div></header>
<div class="mobmenu" id="mobmenu" role="dialog" aria-modal="true" aria-label="Menu">
<div class="mob-top"><img src="media/logo-wit.webp" width="312" height="96" alt="Ravenberg Loodgieters"><button class="mob-dicht" type="button" aria-label="Menu sluiten">×</button></div>
<ul><li><a href="index.html">Home</a></li><li class="mob-groep"><details><summary>Diensten</summary><ul>{mob_d}<li class="mob-sub"><a href="diensten.html">Alle diensten</a></li></ul></details></li><li><a href="werkgebied.html">Werkgebieden</a></li><li><a href="kosten.html">Tarieven</a></li><li><a href="over-ons.html">Over ons</a></li><li><a href="vragen.html">Veelgestelde vragen</a></li><li><a href="blog.html">Blog</a></li><li><a href="vacatures.html">Vacatures</a></li><li><a href="contact.html">Contact &amp; offerte</a></li></ul>
<a class="knop knop-oranje" href="#bellen">{TELSVG}Bel direct</a>
</div>
'''

def slot(titel='Water waar het niet hoort?', tel=TEL, tekst='Bel ons, dag en nacht. Of vraag een offerte aan voor gepland werk.', knop='Offerte aanvragen'):
    tweede = f'<a class="knop knop-lijn" href="contact.html">{knop}</a>' if knop else ''
    return f'''<section class="slot" id="offerte"><div class="wrap">
<div><h2 class="kap">{titel}</h2><p>{tekst}</p></div>
<div class="knoppen"><a class="knop knop-oranje" href="#bellen" id="bellen">{TELSVG}Bel <span class="nr leeg">{tel}</span></a>{tweede}</div>
</div></section>
'''

CONCEPTREGEL = '' if LIVE else "<br>Concept door AVORO. Foto's zijn voorbeelden."
PIL = ''   # conceptpil weggehaald op verzoek (9 dec)
def voet():
    d = ''.join(f'<li><a href="{x["slug"]}.html">{x["naam"]}</a></li>' for x in DIENSTEN)
    s = ''.join(f'<li><a href="{stadlink(x)}">Loodgieter {S[x][0]}</a></li>' for x in ['rotterdam', 'amsterdam', 'den-haag', 'utrecht', 'eindhoven', 'tilburg'])
    pl = ''.join(f'<li><a href="{provlink(p)}">{p}</a></li>' for p in PROVINCIES)
    return f'''<footer class="voet"><div class="wrap">
<div class="voet-kol">
<div><a class="merk" href="index.html" aria-label="Ravenberg Loodgieters, naar de homepage"><img src="media/logo-wit.webp" width="312" height="96" alt="Ravenberg Loodgieters" loading="lazy"></a><p style="margin-top:16px;max-width:34ch">Loodgieter voor lekkage, verstopping, riolering en cv-ketel. Dag en nacht bereikbaar, prijs vooraf.</p></div>
<div><h2 class="vh">Menu</h2><h3>Diensten</h3><ul>{d}</ul></div>
<div><h3>Veel gezocht</h3><ul>{s}<li><a href="werkgebied.html">Alle plaatsen</a></li></ul></div>
<div><h3>Ravenberg</h3><ul><li><a href="over-ons.html">Over ons</a></li><li><a href="vacatures.html">Vacatures</a></li><li><a href="kosten.html">Tarieven</a></li><li><a href="vragen.html">Vragen</a></li><li><a href="blog.html">Blog</a></li><li><a href="contact.html">Contact en offerte</a></li><li><a href="#bellen"><span class="nr leeg">{TEL}</span></a></li></ul></div>
</div>
<div class="voet-prov"><h3>Loodgieter per provincie</h3><ul>{pl}</ul></div>
<p class="voet-onder">© Ravenberg Loodgieters · <a href="privacy.html">Privacy</a> · <a href="voorwaarden.html">Algemene voorwaarden</a> · <a href="overzicht.html">Sitemap</a>{CONCEPTREGEL}</p>
</div></footer>
<div class="belbalk"><a class="knop knop-oranje" href="#bellen">{TELSVG}Bel direct</a><a class="knop knop-lijn" href="contact.html">Offerte</a></div>
{PIL}
</body></html>
'''

def kruimel(items):
    li = ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in items[:-1]) + f'<li aria-current="page">{items[-1][0]}</li>'
    return f'<nav aria-label="Kruimelpad"><ol class="kruimel">{li}</ol></nav>'

def pxabs(i, w, h):
    u = px(i, w, h)
    return u if u.startswith('http') else BASIS + u

def fotosrc(i, groot=False):
    if groot:
        return px(i, 1200, 900), f'{px(i,640,480)} 640w, {px(i,960,720)} 960w, {px(i,1200,900)} 1200w', '(min-width:1040px) 45vw, 100vw'
    return px(i, 800, 500), f'{px(i,480,300)} 480w, {px(i,800,500)} 800w', '(min-width:1040px) 40vw, (min-width:700px) 40vw, 100vw'

def lidw(w):
    # alleen waar het lidwoord zeker is; namen als Schalkwijk of Zuidwijk krijgen er geen
    if re.match(r"(De|Het|'t|Den) ", w): return w
    if re.search(r'(kwartier|district)$', w): return 'het ' + w
    if w in ('Merenwijk', 'Burgemeesterswijk', 'Rivierenwijk', 'Schilderswijk', 'Haagse Beemden', 'Reeshof', 'Vogelwijk', 'Bomenbuurt', 'Bloemenbuurt', 'Indische Buurt', 'Benedenstad', 'Binnenstad', 'Oude Binnenstad') or re.search(r'buurt$', w): return 'de ' + w
    return w
TEAMLCP = ('media/team2-1400.webp', 'media/team2-640.webp 640w, media/team2-740.webp 740w, media/team2-1000.webp 1000w, media/team2-1400.webp 1400w', '(min-width:1040px) 45vw, 100vw')
def pkop(items, h1, zin, foto, alt, label, tel=TEL, lijst=None, team=False):
    if team: foto, alt = 'team2', 'Het team van Ravenberg Loodgieters bij de bus'
    src, srcset, sizes = fotosrc(foto, True) if foto.isdigit() or foto.startswith('klus-') else (f'media/{foto}-1400.webp', f'media/{foto}-640.webp 640w, media/{foto}-740.webp 740w, media/{foto}-1000.webp 1000w, media/{foto}-1400.webp 1400w', '(min-width:1040px) 45vw, 100vw')
    l = lijst or [('24/7', 'Dag en nacht bereikbaar'), ('Vooraf', 'U hoort eerst de prijs'), ('1987', 'Loodgieter sinds 1987'), ('Garantie', 'Op ons werk')]
    return f'''<section class="pkop{' pkop-team' if team else ''}"><div class="wrap pkop-in">
<div>{kruimel(items)}<h1 class="kap">{h1}</h1><p class="hero-zin">{zin}</p>
<div class="knoppen"><a class="knop knop-oranje" href="#bellen">{TELSVG}Bel <span class="nr leeg">{tel}</span></a><a class="knop knop-lijn" href="contact.html">Offerte aanvragen</a></div>{score()}</div>
<div class="pkop-foto fotovak" data-label="{E(label)}"><img src="{E(src)}" srcset="{E(srcset)}" sizes="{sizes}" width="1200" height="900" alt="{E(alt)}" fetchpriority="high"></div>
</div>
<div class="wrap"><ul class="pkop-lijst" aria-label="Waarom Ravenberg">{''.join(f'<li><b>{a}</b>{b}</li>' for a, b in l)}</ul><div style="height:40px"></div></div>
</section>
'''

def vragen_html(v):
    return '<div class="vragen">' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in v) + '</div>'

def dienstkaarten(uitsluiten=None, suffix=''):
    out = []
    for d in DIENSTEN:
        if d['slug'] == uitsluiten: continue
        out.append(f'<a class="kaart" href="{d["slug"]}.html"><span class="fotovak"><img src="{E(px(d["foto"],192,144))}" width="96" height="72" alt="" loading="lazy"></span><span><b>{d["naam"]}{suffix}</b><small>{E(d["kort"])}</small></span></a>')
    return '<div class="kaarten">' + ''.join(out) + '</div>'

G = '<svg class="g" viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.1H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.6-.4-3.9z"/><path fill="#FF3D00" d="m6.3 14.7 6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2A12 12 0 0 1 24 36c-5.2 0-9.6-3.3-11.3-7.9l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.1H42V20H24v8h11.3a12 12 0 0 1-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.6-.4-3.9z"/></svg>'
STER = '<span class="sterren" aria-hidden="true">★★★★★</span>'
def score():
    return f'<div class="score" role="img" aria-label="4,9 van 5 sterren op Google, meer dan 3.500 tevreden klanten">{G}<span><b>4,9/5</b> {STER}<small>3.500+ tevreden klanten</small></span></div>'
def review_html(r):
    n, t = r
    return f'<li class="review"><div class="review-kop"><i aria-hidden="true">{E(n[0])}</i><span><b>{E(n)}</b>{STER}<span class="vh">5 van 5 sterren</span></span>{G}</div><p>{E(t)}</p></li>'
def reviews_blok(lijst, titel='Wat klanten zeggen', alle=False, wit=True):
    nav = '' if alle else '<div class="reviews-nav"><button type="button" data-rv="-1" aria-label="Vorige reviews">←</button><button type="button" data-rv="1" aria-label="Volgende reviews">→</button></div>'
    return f'''<section class="sectie{' sectie-wit' if wit else ''}" id="reviews"><div class="wrap">
<div class="kopblok"><h2 class="kap">{titel}</h2><div class="reviews-kop"><div class="groot">{G.replace('class="g"','class="g" style="width:44px;height:44px"')}<div><b>4,9</b></div><div>{STER}<span>op Google</span><span>3.500+ tevreden klanten</span></div></div></div></div>
<ul class="reviews{' reviews-alle' if alle else ''}" aria-label="Reviews van klanten">{''.join(review_html(r) for r in lijst)}</ul>{nav}
</div></section>
'''
def kies_reviews(woorden, n=6, start=0):
    hit = [r for r in REVIEWS if any(w in r[1].lower() for w in woorden)]
    rest = [r for r in REVIEWS if r not in hit]
    rest = rest[start % len(rest):] + rest[:start % len(rest)]
    return (hit + rest)[:n]

# tarieven per dienst: alleen de regels die bij die dienst horen (bedragen van de tarievenpagina)
_TR = {'voorrij': ('Voorrijkosten', '€ 45'), 'start': ('Starttarief', 'vanaf € 149'), 'ontstoppen': ('Ontstoppen', 'vanaf € 139'), 'lekdetectie': ('Lekdetectie', 'vanaf € 389'),
       'onderhoud': ('Onderhoud cv-ketel', 'vanaf € 115'), 'avond': ('Toeslag avond', 'vanaf € 75'), 'weekend': ('Toeslag weekend', 'vanaf € 125'), 'spoed': ('Toeslag spoed', 'vanaf € 75')}
_TARIEFREGELS = {'riolering': ['voorrij', 'start', 'ontstoppen'], 'wc-ontstoppen': ['voorrij', 'start', 'ontstoppen'], 'verstopping': ['voorrij', 'start', 'ontstoppen'],
                 'doucheputje-ontstoppen': ['voorrij', 'start', 'ontstoppen'], 'gootsteen-ontstoppen': ['voorrij', 'start', 'ontstoppen'],
                 'lekdetectie': ['voorrij', 'start', 'lekdetectie'], 'cv-ketel-onderhoud': ['voorrij', 'onderhoud'], 'spoed': ['voorrij', 'start', 'spoed', 'avond', 'weekend']}
def inclbtw(b): return ('€ ' + f'{b * 1.21:.2f}'.replace('.', ','))
def _metincl(t):   # 'vanaf € 115' -> met het bedrag inclusief btw eronder (21 dec: klant wil beide)
    m = re.search(r'€ (\d+)', t)
    return t + (f'<small class="incl">{inclbtw(int(m.group(1)))} incl. btw</small>' if m else '')
def tarief(slug=None):
    regels = _TARIEFREGELS.get(slug, ['voorrij', 'start'])
    return ('<dl class="tarief">' + ''.join(f'<div><dt>{_TR[r][0]}</dt><dd>{_metincl(_TR[r][1])}</dd></div>' for r in regels)
            + '</dl><p class="klein">Vanaf-prijzen, exclusief btw. Het bedrag inclusief 21% btw staat eronder. Alle tarieven staan op de <a href="kosten.html">tarievenpagina</a>.</p>')
TARIEF = tarief('riolering')

GESCHREVEN = []
STADPROB = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stad_problemen.json'), encoding='utf-8'))
CORRECTIES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'correcties.json'), encoding='utf-8'))
def _uvorm(q):
    for a, b in (('Kunnen jullie', 'Kunt u'), ('kunnen jullie', 'kunt u'), ('Zijn jullie', 'Bent u'), ('zijn jullie', 'bent u'), ('Doen jullie', 'Doet u'), ('doen jullie', 'doet u'), ('Maken jullie', 'Maakt u'), ('maken jullie', 'maakt u'),
                 ('Repareren jullie', 'Repareert u'), ('repareren jullie', 'repareert u'), ('Werken jullie', 'Werkt u'), ('werken jullie', 'werkt u'), ('Komen jullie', 'Komt u'), ('komen jullie', 'komt u'), ('Hebben jullie', 'Heeft u'), ('hebben jullie', 'heeft u'),
                 ('Plaatsen jullie', 'Plaatst u'), ('plaatsen jullie', 'plaatst u'), ('Vervangen jullie', 'Vervangt u'), ('vervangen jullie', 'vervangt u'), ('Rekenen jullie', 'Rekent u'), ('rekenen jullie', 'rekent u'), ('tot jullie er zijn', 'tot u er bent'), ('Geven jullie', 'Geeft u'), ('geven jullie', 'geeft u'), ('Nemen jullie', 'Neemt u'), ('nemen jullie', 'neemt u'), ('Noemen jullie', 'Noemt u'), ('noemen jullie', 'noemt u'), ('zijn jullie er', 'bent u er'), ('doen jullie', 'doet u')):
        q = q.replace(a, b)
    return q
OFFERTE = {}
def schrijf(naam, inhoud):
    # in de gemeente Amsterdam beheert Waternet het riool; meldingen gaan daarheen
    for _a, _b in (('meldt u dat bij de gemeente Amsterdam', 'meldt u dat bij Waternet, dat in Amsterdam het riool beheert'), ('Het riool onder de straat is van de gemeente Amsterdam', 'Het riool onder de straat wordt in Amsterdam beheerd door Waternet'), ('daarna de gemeente Amsterdam', 'daarna Waternet, dat in Amsterdam het riool beheert'), ('<dd>Gemeente Amsterdam</dd>', '<dd>Waternet</dd>'), ('Het hoofdriool onder de straat is van de gemeente Amsterdam.', 'Het hoofdriool onder de straat wordt in Amsterdam beheerd door Waternet.'), ('Daarna is het van de gemeente Amsterdam.', 'Daarna beheert Waternet het voor de gemeente Amsterdam.'), ('De gemeente Amsterdam beheert het riool onder de straat.', 'Waternet beheert in Amsterdam het riool onder de straat.'), ('Het hoofdriool onder de straat is van de gemeente Doetinchem.', 'Het hoofdriool onder de straat wordt in Doetinchem beheerd door Buha.'), ('Daarna is het van de gemeente Doetinchem.', 'Daarna beheert Buha het voor de gemeente Doetinchem.'), ('De gemeente Doetinchem beheert het riool onder de straat.', 'Buha beheert in Doetinchem het riool onder de straat.'), ('meldt u dat bij de gemeente Doetinchem', 'meldt u dat bij Buha, dat in Doetinchem het riool beheert'), ('daarna de gemeente Doetinchem', 'daarna Buha, dat in Doetinchem het riool beheert'), ('Het riool onder de straat is van de gemeente Doetinchem', 'Het riool onder de straat wordt in Doetinchem beheerd door Buha')): inhoud = inhoud.replace(_a, _b)
    if LIVE and 'avoro' in inhoud.lower(): raise SystemExit('AVORO staat nog in ' + naam)
    # telefoonnummer van deze pagina: het lokale nummer uit de paginakop, anders het hoofdnummer
    _m = re.search(r'Bel <span class="nr leeg">([^<]+)</span></a><a class="knop knop-lijn" href="contact.html">Offerte aanvragen', inhoud)
    _nr = _m.group(1) if _m else HOOFD
    inhoud = re.sub(r'<span class="nr leeg">[^<]*</span>', f'<span class="nr">{_nr}</span>', inhoud)
    inhoud = inhoud.replace('<span class="leeg">' + _nr + '</span>', f'<a href="{tellink(_nr)}">{_nr}</a>').replace('href="#bellen"', f'href="{tellink(_nr)}"')
    pad = os.path.join(UIT, ROUTES[naam], 'index.html')
    os.makedirs(os.path.dirname(pad), exist_ok=True)
    uit = routeer(inhoud)
    # plaatspagina's: de offerteknop geeft de plaats mee, zodat de offertepagina de plaatsnaam en het nummer van die plaats toont
    _sl = naam[len('loodgieter-'):-len('.html')] if naam.startswith('loodgieter-') else next((x for x in sorted(PX, key=len, reverse=True) if naam.startswith('wijk-' + x + '-')), '') if naam.startswith('wijk-') else ''
    if _m and _sl in PX:
        _ok = _sl; _on = PX[_sl]['naam']
        if naam.startswith('wijk-'):   # wijkpagina: de offertepagina noemt de wijk (advies klant 21 dec)
            _w = next((x[0] for x in WIJKEN.get(_sl, []) if wijklink(_sl, x[0]) == naam), None)
            if _w:
                _ok = naam[len('wijk-'):-len('.html')]
                _on = _w if _w.startswith(_on) else (f'{_on} {_w}' if ('-' in _w or ' ' in _w or ' ' in _on) else f'{_on}-{_w}') if _w in ('Centrum', 'Binnenstad', 'Noord', 'Oost', 'Zuid', 'West', 'Midden', 'Zuid-West', 'Zuid-Oost', 'Nieuw-West', 'Oud-West', 'Oud-Noord', 'Oud-Zuid', 'Noordoost', 'Noordwest', 'Zuidwest', 'Zuidoost', 'Oude Wijken') else _w if _on in _w else f'{_w}, {_on}'
        OFFERTE[_ok] = [_on, _nr]
        uit = uit.replace(f'href="{ROOT}contact/"', f'href="{ROOT}contact/?plaats={_ok}"')
    uit = uit.replace('aan Den Hoef', 'aan den Hoef')
    uit = re.sub(r'(<summary>|"name":")([^<"]*\bjullie\b[^<"]*)', lambda m: m.group(1) + _uvorm(m.group(2)), uit)
    if ROUTES[naam].startswith('vragen'): uit = re.sub(r'>([^<]*\bjullie\b[^<]*)<', lambda m: '>' + _uvorm(m.group(1)) + '<', uit)
    for _a, _b in CORRECTIES.get(ROUTES[naam], []):   # losse punten uit de leesrondes, per pagina
        uit = uit.replace(E(_a) + ' ', E(_b) + ' ' if _b else '').replace(E(_a), E(_b))
    uit = re.sub(r'<p>\s*</p>', '', uit); uit = re.sub(r'<h3>[^<]*</h3>(?=\s*(<h3>|</div>))', '', uit)
    open(pad, 'w', encoding='utf-8').write(uit)
    GESCHREVEN.append(ROUTES[naam])

# ---------- home ----------
def ic(d): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
IC = {
 'klok': ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 'schild': ic('<path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6l7-3z"/><path d="M9 12l2 2 4-4"/>'),
 'euro': ic('<circle cx="12" cy="12" r="9"/><path d="M15 8.5a4 4 0 1 0 0 7M7.5 11h5M7.5 13.5h5"/>'),
 'agenda': ic('<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M8 3v4M16 3v4M4 10h16"/>'),
 'speld': ic('<path d="M12 21s7-6.2 7-11a7 7 0 1 0-14 0c0 4.8 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>'),
 'druppel': ic('<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>'),
 'put': ic('<circle cx="12" cy="12" r="9"/><path d="M12 6v12M6 12h12M7.8 7.8l8.4 8.4M16.2 7.8l-8.4 8.4"/>'),
 'vlam': ic('<path d="M12 3c1 3 5 5 5 10a5 5 0 0 1-10 0c0-2 1-3 2-4 0 2 1 3 2 3 0-3-1-5 1-9z"/>'),
 'kraan': ic('<path d="M4 11h9a3 3 0 0 1 3 3v2M10 11V6M7 6h6M14.5 16h3v3h-3z"/>'),
 'flits': ic('<path d="M13 3L5 13h6l-1 8 8-10h-6l1-8z"/>'),
 'bord': ic('<rect x="6" y="5" width="12" height="16" rx="2"/><path d="M9 5a3 3 0 0 1 6 0M9 11h6M9 15h4"/>'),
 'vink': ic('<path d="M5 12.5l4.5 4.5L19 7.5"/>'),
}
def label(tekst, icoon=None, donker=False):
    return f'<span class="label{" label-d" if donker else ""}">{IC[icoon] if icoon else ""}{tekst}</span>'

# stippenkaart van Nederland, gemaakt van de plaatsen waar we komen: een stip per vak van ruim zeven kilometer waarin een plaats ligt
def nlkaart():
    import math
    lat0, lat1, lon0, lon1, rijen = 50.72, 53.58, 3.22, 7.32, 46
    K = math.cos(math.radians(52.2)); cel = (lat1 - lat0) / rijen; kol = int(round((lon1 - lon0) * K / cel))
    def vak(p): return int((lat1 - p['lat']) / cel), int((p['lon'] - lon0) * K / cel)
    land = {}
    for r in range(rijen):
        for c in range(kol):
            la = lat1 - (r + .5) * cel; lo = lon0 + (c + .5) * cel / K
            d, q = min((math.hypot((la - p['lat']) / cel, (lo - p['lon']) * K / cel), i) for i, p in enumerate(PL))
            if d <= .8: land[(r, c)] = PL[q]['prov']
    steden = {vak(PX[s]) for s in WIJKEN}
    def pad(vakken): return ''.join(f'M{c * 10 + 5} {r * 10 + 5}h0' for r, c in sorted(vakken))
    # bussen op de kaart: één per provincie, met stippellijnen naar het midden van het land
    NAAM = {p['naam']: p for p in PL}
    def punt(n): r, c = vak(NAAM[n]); return c * 10 + 5, r * 10 + 5
    hub = punt('Utrecht')
    standen = [n for n in ('Groningen', 'Leeuwarden', 'Assen', 'Zwolle', 'Lelystad', 'Arnhem', 'Utrecht', 'Amsterdam', 'Rotterdam', 'Middelburg', 'Eindhoven', 'Maastricht') if n in NAAM]
    routes = '<g class="k-route">' + ''.join(f'<path d="M{hub[0]} {hub[1]}L{punt(n)[0]} {punt(n)[1]}"/>' for n in standen if n != 'Utrecht') + '</g>'
    def bus(x, y): return f'<g class="k-bus" transform="translate({x - 21} {y - 14}) scale(1.6)"><path class="b1" d="M0 2h17v12H0z"/><path class="b1" d="M17 5h5l4 4v5h-9z"/><path class="b2" d="M0 9h17v2H0z"/><path class="b3" d="M19 7h2.5l2 2H19z"/><circle cx="6" cy="15" r="2.6"/><circle cx="20" cy="15" r="2.6"/></g>'
    bussen = ''.join(bus(*punt(n)) for n in standen)
    lagen = ''.join(f'<path class="k k-{pslug(p)}" d="{pad([v for v, q in land.items() if q == p and v not in steden])}"/>' for p in PROVINCIES)
    return f'<svg class="nlkaart" viewBox="0 0 {kol * 10} {rijen * 10}" role="img" aria-label="Kaart van Nederland met stippen en bussen op de plekken waar Ravenberg werkt"><g fill="none" stroke-linecap="round">{lagen}<path class="k-stad" d="{pad(steden)}"/></g>{routes}{bussen}<g class="k-247"><circle cx="34" cy="{rijen * 10 - 36}" r="24"/><text x="34" y="{rijen * 10 - 30}" text-anchor="middle">24/7</text></g></svg>'

# de dertien diensten in vier groepen: zo staan ze op de homepage en op het dienstenoverzicht
GROEPEN = [('flits', 'Spoed', 'Hulp die niet kan wachten, dag en nacht.', ['spoed']),
           ('put', 'Ontstoppen', 'Water dat niet wegloopt of omhoogkomt.', ['riolering', 'wc-ontstoppen', 'verstopping', 'doucheputje-ontstoppen', 'gootsteen-ontstoppen']),
           ('druppel', 'Lekkage', 'Een natte plek, druppels of water door het plafond.', ['lekkage', 'daklekkage', 'lekdetectie']),
           ('vlam', 'Cv-ketel', 'Een storing, de jaarlijkse beurt of een nieuwe ketel.', ['cv-ketel', 'cv-ketel-onderhoud', 'cv-ketel-installatie']),
           ('kraan', 'Sanitair', 'Een nieuwe kraan, een toilet of het leidingwerk bij een verbouwing.', ['kranen-sanitair'])]
assert sorted(s for g in GROEPEN for s in g[3]) == sorted(d['slug'] for d in DIENSTEN), 'elke dienst hoort in precies één groep'
# diensten die bij elkaar horen: op een dienstpagina tonen we alleen deze, niet alle twaalf andere
VERWANT = {'spoed': ['lekkage', 'riolering', 'wc-ontstoppen', 'cv-ketel'], 'riolering': ['verstopping', 'wc-ontstoppen', 'doucheputje-ontstoppen', 'gootsteen-ontstoppen'],
           'wc-ontstoppen': ['riolering', 'verstopping', 'kranen-sanitair'], 'verstopping': ['riolering', 'wc-ontstoppen', 'doucheputje-ontstoppen', 'gootsteen-ontstoppen'],
           'doucheputje-ontstoppen': ['verstopping', 'gootsteen-ontstoppen', 'riolering'], 'gootsteen-ontstoppen': ['verstopping', 'doucheputje-ontstoppen', 'riolering'],
           'lekkage': ['lekdetectie', 'daklekkage', 'spoed'], 'daklekkage': ['lekkage', 'lekdetectie', 'spoed'], 'lekdetectie': ['lekkage', 'daklekkage', 'cv-ketel'],
           'cv-ketel-onderhoud': ['cv-ketel', 'cv-ketel-installatie', 'spoed'], 'cv-ketel': ['cv-ketel-onderhoud', 'cv-ketel-installatie', 'spoed'], 'cv-ketel-installatie': ['cv-ketel-onderhoud', 'cv-ketel', 'kranen-sanitair'],
           'kranen-sanitair': ['lekkage', 'wc-ontstoppen', 'doucheputje-ontstoppen']}
assert set(VERWANT) == {d['slug'] for d in DIENSTEN} and all(x in D and x != k for k, v in VERWANT.items() for x in v)
def dienstkaart(d, suffix=''):
    return f'<a class="kaart" href="{d["slug"]}.html"><span class="fotovak"><img src="{E(px(d["foto"],192,144))}" width="96" height="72" alt="" loading="lazy"></span><span><b>{d["naam"]}{suffix}</b><small>{E(d["kort"])}</small></span></a>'

WERKWIJZE = [('tel', 'U belt', 'U kunt ons dag en nacht bellen. U vertelt wat er aan de hand is en wij zeggen wat u zelf alvast kunt doen, zoals de hoofdkraan dichtdraaien.', 'U weet wat u nu kunt doen'),
             ('klok', 'U hoort wanneer we er zijn', 'Aan de telefoon hoort u hoe laat de loodgieter bij u kan zijn. Gepland werk doen we op een moment dat u past.', 'U weet hoe laat we komen'),
             ('euro', 'U hoort de prijs', 'De loodgieter bekijkt het probleem en noemt de prijs voordat hij begint. Bij grotere klussen krijgt u een vaste prijs. Pas na uw akkoord gaan we aan het werk.', 'U weet wat het kost'),
             ('schild', 'Opgelost en nagekeken', 'We testen of alles werkt en laten de ruimte netjes achter. U krijgt een werkbon met foto’s. Op het werk zit garantie. Hoe lang, hangt af van de klus.', 'U heeft een werkbon en garantie')]
TEAM = [('team-richard-2', 'Richard van Dijk', 'Allround loodgieter', 'Richard is een echte vakman met oog voor detail. Hij houdt van duidelijkheid, werkt zorgvuldig en denkt graag mee met de klant. Of het nu gaat om een lekkage, een installatie of een ingewikkelde reparatie: Richard zoekt altijd naar een passende oplossing. Zijn rustige aanpak maakt hem een vertrouwd gezicht binnen Ravenberg.'),
        ('team-naomi', 'Naomi Johnson', 'Loodgieter en installatiemonteur', 'Naomi staat bekend om haar nauwkeurige werkwijze en positieve instelling. Ze vindt het belangrijk dat iedere klant goed geholpen wordt en dat werkzaamheden netjes worden afgerond. Met haar praktische instelling en enthousiasme is ze een waardevolle kracht binnen het team van Ravenberg.'),
        ('team-samir', 'Samir El Amrani', 'Loodgieter en servicemonteur', 'Samir is een enthousiaste vakman die graag de handen uit de mouwen steekt. Hij houdt van afwisselend werk en vindt het mooi om klanten te helpen met praktische oplossingen. Hij werkt nauwkeurig, denkt vooruit en zorgt ervoor dat iedere klus met aandacht wordt uitgevoerd.')]
def leden_html(kort=False):
    # kort: alleen de eerste zin, voor de rij op de homepage
    return f'<div class="leden{" leden-rij" if kort else ""}">' + ''.join(f'<article class="lid"><img src="media/{f}.webp" width="480" height="600" alt="{n}, {r.lower()} bij Ravenberg Loodgieters" loading="lazy" decoding="async"><div><p class="lid-rol">{r}</p><h3>{n}</h3><p>{t.split(". ")[0] + "." if kort else t}</p></div></article>' for f, n, r, t in TEAM) + '</div>'

def werkwijze_html():
    return '<ol class="werkwijze">' + ''.join(f'<li><span class="ww-nr">{n}</span><div class="ww-in"><span class="icoon">{TELSVG if i == "tel" else IC[i]}</span><h3>{t}</h3><p>{z}</p><p class="ww-uit">{u}</p></div></li>' for n, (i, t, z, u) in enumerate(WERKWIJZE, 1)) + f'<li class="ww-klaar"><span class="ww-nr">5</span><div class="ww-in"><span class="icoon">{IC["vink"]}</span><div><h3>U kunt weer verder</h3><p>Het probleem is verholpen en u hoeft nergens meer achteraan te bellen. Is er later toch iets met ons werk, dan belt u ons en kijken we er opnieuw naar.</p></div><p class="ww-uit">U bent geholpen</p></div></li></ol>'

def groepen_html():
    return ''.join(f'<article class="groep{" groep-spoed" if sl == ["spoed"] else ""}"><span class="icoon">{IC[i]}</span><h3>{t}</h3><p>{z}</p><ul>' + ''.join(f'<li><a href="{D[s]["slug"]}.html">{D[s]["naam"]}{PIJL}</a></li>' for s in sl) + '</ul></article>' for i, t, z, sl in GROEPEN)

def home():
    def dl(slug, naam=None): return f'<a href="{D[slug]["slug"]}.html">{naam or D[slug]["naam"]}</a>'
    gr = groepen_html()
    vr = [('Hoe snel kan er iemand komen?', 'Gemiddeld zijn we binnen 25 minuten op locatie. Dat hangt af van de drukte en van de afstand. Aan de telefoon hoort u meteen hoe laat u ons kunt verwachten.'),
          ('Wat doe ik bij een lekkage?', 'Draai de hoofdkraan dicht, meestal bij de watermeter. Komt er water bij stopcontacten of lampen, zet dan die groep in de meterkast uit. Bel ons daarna.'),
          ('Weet ik vooraf wat het kost?', 'Ja. De loodgieter noemt de prijs voordat hij begint. Bij grotere klussen krijgt u een vaste prijs.'),
          ('Betaalt mijn verzekering?', "Dat hangt af van uw polis. U krijgt een werkbon met foto's, zodat u de schade makkelijk kunt melden.")]
    kort = ''.join(f'<article class="pkaart"><h3>{E(q)}</h3><p>{E(a)}</p></article>' for q, a in vr)
    tegels = ''.join(f'<li class="tegel"><span class="icoon">{IC[i]}</span><b>{t}</b><span>{z}</span></li>' for i, t, z in [
        ('agenda', 'Sinds 1987', 'Bijna veertig jaar ervaring in het vak.'), ('euro', 'Prijs vooraf', 'U hoort wat het kost voordat we beginnen.'),
        ('schild', 'Garantie', 'Op het werk dat we uitvoeren.'), ('speld', 'Heel Nederland', 'In steden en dorpen in alle provincies.')])
    wijk = [('Huizen van voor 1940', 'In de oude binnensteden en de stadswijken uit de jaren twintig en dertig liggen nog leidingen uit de bouwtijd. De waterleiding is soms van lood, de standleiding van gietijzer en het riool van gres. Lood lekt bij oude soldeernaden, gietijzer roest dicht en gres laat wortels binnen bij de naden. U vindt dit in de grachtengordel van <a href="loodgieter-amsterdam.html">Amsterdam</a>, in <a href="loodgieter-haarlem.html">Haarlem</a>-Noord, in de Utrechtse wijken rond het centrum en in Assendorp in <a href="loodgieter-zwolle.html">Zwolle</a>.'),
            ('Wederopbouw: 1945 tot 1970', 'Portiekflats en rijwoningen, snel en zuinig gebouwd. Meerdere woningen delen één standleiding. De waterleiding is vaak van verzinkt staal, dat van binnenuit roest. In afvoeren uit deze tijd kan asbestcement zitten, en daar mag niet zomaar in gezaagd worden. Denk aan <a href="loodgieter-rotterdam.html">Rotterdam</a>-Zuid, Schalkwijk, de Haagse naoorlogse wijken en Woensel in <a href="loodgieter-eindhoven.html">Eindhoven</a>.'),
            ('Jaren zeventig en tachtig', 'Ruime wijken met eengezinswoningen en een kruipruimte. Het riool is van pvc en blijft dicht, maar zakt mee met de grond. Cv-leidingen liggen vaak in de vloer gestort. Zakt de druk op de ketel, dan zoeken we daar. Dit is het beeld in Dukenburg in <a href="loodgieter-nijmegen.html">Nijmegen</a>, Kronenburg in <a href="loodgieter-arnhem.html">Arnhem</a>, Enschede-Zuid en de eerste wijken van <a href="loodgieter-almere.html">Almere</a>.'),
            ('Nieuwbouw na 1990', 'Kunststof leidingen, een gescheiden riool, vloerverwarming en in veel wijken stadsverwarming in plaats van een ketel. De leidingen zelf zijn jong. Wat misgaat, zit bij koppelingen, bij de afvoer die knikt waar de tuin zakt en bij doorvoeren in het dak. Zo is het in Leidsche Rijn, Vathorst, Stadshagen en de Waalsprong.')]
    wk = ''.join(f'<article class="pkaart"><h3>{t}</h3><p>{z}</p></article>' for t, z in wijk)
    def prov(p):
        st = [s for s in STEDEN if s[2] == p]
        return (f'<details name="prov" data-p="{pslug(p)}"><summary><b>{p}</b></summary><div class="chips">'
                + ''.join(f'<a href="{stadlink(s[1])}">Loodgieter {s[0]}</a>' for s in st[:6]) + f'<a class="alle" href="{provlink(p)}">Alle plaatsen in {p}</a></div></details>')
    provs = ''.join(prov(p) for p in PROVINCIES)
    sp = ''.join(f'<li>{E(x)}</li>' for x in D['spoed']['signalen'][:4])
    aantal = f'{len(PL):,}'.replace(',', '.')
    foto = 'media/team2-1400.webp', 'media/team2-640.webp 640w, media/team2-740.webp 740w, media/team2-1000.webp 1000w, media/team2-1400.webp 1400w', '100vw'
    return head('', 'Loodgieter nodig? Ravenberg is 24/7 bereikbaar | Sinds 1987', 'Lekkage, verstopping, rioolprobleem of cv-storing? Ravenberg Loodgieters is 24/7 bereikbaar en noemt de prijs vooraf. Sinds 1987 een vertrouwd adres.',
                [faq_schema(vr), {"@type": "WebPage", "@id": BASIS + "#pagina", "url": BASIS, "name": "Ravenberg Loodgieters", "isPartOf": {"@id": BASIS + "#site"}, "about": {"@id": BASIS + "#bedrijf"}}], foto) + kop() + f'''<main id="inhoud">
<section class="hero">
<span class="hero-foto fotovak" data-label="Hier komt uw eigen teamfoto"><img src="{foto[0]}" srcset="{foto[1]}" sizes="{foto[2]}" width="1400" height="933" alt="Het team van Ravenberg Loodgieters" fetchpriority="high"></span>
<div class="wrap hero-in">
<div class="hero-tekst">
<p class="labels">{label('Loodgieter sinds 1987', 'agenda', True)}{label('24/7 bereikbaar', 'klok', True)}</p>
<h1 class="kap">Loodgieter nodig? Wij staan voor u klaar.</h1>
<p class="hero-zin">Van lekkage tot verstopping en cv-storing: onze loodgieters helpen u dag en nacht, door heel Nederland.</p>
<ul class="checks">
<li>{IC['klok']}<span>Gemiddeld binnen 25 minuten op locatie<small>Afhankelijk van drukte en afstand</small></span></li>
<li>{IC['schild']}<span>Alleen gecertificeerde loodgieters<small>Voor lekkage, verstopping en cv-ketel</small></span></li>
<li>{IC['agenda']}<span>Al sinds 1987 een vertrouwd adres<small>Bijna 40 jaar ervaring</small></span></li>
</ul>
</div>
<aside class="herokaart" aria-label="Direct contact">
<p class="status"><span>Nu bereikbaar</span><i aria-hidden="true"></i><span>24/7</span></p>
<div class="knoppen"><a class="knop knop-oranje" href="#bellen">{TELSVG}Bel <span class="nr leeg">{TEL}</span></a><a class="knop knop-lijn" href="contact.html">Offerte aanvragen</a></div>
<div class="bewijs">{score()}<p class="ploeg"><span class="koppen"><img src="media/team-koppen-3.webp" width="164" height="52" alt="" decoding="async"><b>50+</b></span><span>Onze gecertificeerde loodgieters staan door heel Nederland voor u klaar</span></p></div>
</aside>
</div></section>
<section class="sectie sectie-wit" id="over"><div class="wrap intro">
<div class="tekst">
{label('Ravenberg Loodgieters')}
<h2 class="kap">Loodgieter voor huis en bedrijf, door heel Nederland</h2>
<p>Ravenberg Loodgieters werkt sinds 1987 aan alles waar water doorheen loopt, van de waterleiding tot het riool. U belt ons bij een {dl('lekkage', 'lekkage')} of bij een {dl('verstopping', 'afvoer die verstopt zit')}. Loopt het {dl('riolering', 'riool')} niet meer weg, dan zoeken we uit waar het vastzit. Ook voor {dl('cv-ketel-onderhoud', 'onderhoud aan de cv-ketel')} en nieuw {dl('kranen-sanitair', 'sanitair')} kunt u bij ons terecht.</p>
<p>We werken in alle twaalf provincies. Aan de telefoon hoort u wanneer de loodgieter bij u kan zijn. De kosten bespreken we voordat we aan de slag gaan, zodat u weet waar u aan toe bent. Zoek uw plaats in het <a href="werkgebied.html">werkgebied</a> of bel ons meteen.</p>
</div>
<ul class="tegels" aria-label="Waarom Ravenberg">{tegels}</ul>
</div></section>
<section class="sectie sectie-licht" id="kort"><div class="wrap twee">
<div class="kopblok">{label('In het kort')}<h2 class="kap">Wat mensen ons als eerste vragen</h2><p>Vier korte antwoorden. Meer vindt u bij de <a href="vragen.html">veelgestelde vragen</a>.</p></div>
<div class="pkaarten pk2">{kort}</div>
</div></section>
<section class="sectie sectie-wit" id="diensten"><div class="wrap">
<div class="kopblok">{label('Diensten')}<h2 class="kap">Wat we oplossen</h2><p>Kies wat bij uw probleem past voor uitleg en wat u zelf alvast kunt doen.</p></div>
<div class="groepen">{gr}</div>
<p class="onder"><a class="knop knop-wit" href="diensten.html">Alle diensten op een rij{PIJL}</a></p>
</div></section>
<section class="sectie" id="werkwijze"><div class="wrap">
<div class="kopblok">{label('Werkwijze')}<h2 class="kap">Zo werken we</h2><p>Van het eerste telefoontje tot de werkbon. Na elke stap weet u waar u aan toe bent.</p></div>
{werkwijze_html()}
</div></section>
<section class="sectie sectie-nacht" id="spoed"><div class="wrap spoed">
<div class="kopblok">{label('Spoed loodgieter', 'flits', True)}<h2 class="kap">Kan het niet wachten?</h2><p>Een gesprongen leiding of een toilet dat overloopt kan niet tot morgen blijven liggen. Bel ons. U hoort meteen wat u nu zelf kunt doen en wanneer we er zijn.</p>
<div class="knoppen"><a class="knop knop-oranje" href="#bellen">{TELSVG}Bel <span class="nr leeg">{TEL}</span></a><a class="knop knop-lijn" href="{D['spoed']['slug']}.html">Meer over spoed</a></div></div>
<div><h3 class="tussen">Dit is spoed</h3><ul class="signalen">{sp}</ul></div>
</div></section>
<section class="sectie" id="team"><div class="wrap">
<div class="kopblok">{label('Ons team')}<h2 class="kap">De loodgieters van Ravenberg</h2><p>Drie van de mensen die bij u aan de deur kunnen staan.</p></div>
{leden_html(kort=True)}
<p class="onder"><a class="knop knop-wit" href="over-ons.html">Maak kennis met het team{PIJL}</a></p>
</div></section>
{reviews_blok(REVIEWS[:9], wit=True)}
<section class="sectie" id="lokaal"><div class="wrap">
<div class="kopblok">{label('Lokale kennis')}<h2 class="kap">We kennen uw wijk en uw leidingen</h2><p>Wat er in een huis misgaat, hangt af van wanneer het is gebouwd en op welke grond het staat. Daarom kijken we eerst naar de wijk.</p></div>
<div class="pkaarten pk2">{wk}</div>
</div></section>
<section class="sectie sectie-wit" id="werkgebied"><div class="wrap gebiedkaart">
<div class="kopblok">{label('Werkgebied', 'speld')}<h2 class="kap">Loodgieter in heel Nederland</h2><p>We werken in alle twaalf provincies: in steden, dorpen en wijken. Kies uw plaats voor informatie over uw regio.</p>
<form class="zoeker" role="search" data-zoeker data-u="werkgebied.html"><label class="vh" for="plaats">Uw plaats of postcode</label><input id="plaats" list="plaatsen" placeholder="Plaats of postcode" autocomplete="address-level2"><button type="submit">Zoek</button><datalist id="plaatsen"></datalist></form>
{nlkaart()}
<p class="klein">Elke stip is een gebied waar we komen. Oranje zijn de grote steden.</p></div>
<div class="provs"><h3 class="tussen">Kies uw provincie</h3>{provs}<p class="onder"><a class="knop knop-wit" href="werkgebied.html">Bekijk het hele werkgebied{PIJL}</a></p></div>
</div></section>
<section class="sectie"><div class="wrap"><div class="kopblok">{label('Blog')}<h2 class="kap">Uit ons blog</h2><p>Eerst zelf kijken wat er aan de hand is? Onze loodgieters leggen het uit. <a href="blog.html">Alle artikelen</a>.</p></div>{blogkaarten([BL['wc-verstopt'], BL['lekkage-in-de-muur-herkennen'], BL['cv-ketel-bijvullen']])}</div></section>
<section class="sectie sectie-wit" id="formulier"><div class="wrap twee-r">
<div>
<div class="kopblok">{label('Offerte')}<h2 class="kap">Offerte aanvragen</h2><p>Voor gepland werk vult u het formulier in. U ontvangt binnen een werkdag een prijs.</p></div>
<div class="tlvak"><iframe class="tlform" title="Offerte aanvragen bij Ravenberg Loodgieters" src="https://meeting.teamleader.eu/embed/form/growleads-bv/loodgieters-ravenberg/" loading="lazy" frameborder="0"></iframe></div>
<p class="klein">Lukt het formulier niet? Bel ons, dan noteren we uw aanvraag aan de telefoon.</p>
</div>
<aside><dl class="contactlijst">
<div><dt>Spoed, dag en nacht</dt><dd><a href="#bellen"><span class="nr leeg">{TEL}</span></a></dd></div>
<div><dt>Gepland werk</dt><dd>Binnen een werkdag een prijs</dd></div>
</dl></aside>
</div></section>
{slot()}
</main>
''' + voet()

# ---------- dienstpagina ----------
KW = {'lekkage': ['lek'], 'verstopping': ['verstop', 'afvoer'], 'riolering': ['riool', 'riolering', 'afvoer'], 'cv-ketel': ['cv'], 'kranen-sanitair': ['kraan', 'wastafel', 'badkamer', 'waterdruk'], 'lekdetectie': ['opgespoord', 'lek'], 'spoed': ['snel', 'spoed', 'nacht', 'direct'], 'boiler': ['boiler', 'warm water', 'cv']}
KW.update(TREFWOORD)
for _b in BLOGS: _b['dienst'] = BLOGDIENST.get(_b['slug'], _b['dienst'])
for _b in BLOGS:
    if _b['dienst'] == 'boiler': _b['dienst'] = 'kranen-sanitair'
def dienstblogs(d):
    bl = [b for b in BLOGS if b['dienst'] == d['slug']] + [BL[s] for s in EXTRABLOGS.get(d['slug'], [])]
    return f'<section class="sectie sectie-wit"><div class="wrap"><div class="kopblok"><h2 class="kap">Uitleg en tips</h2><p>Wat u zelf kunt doen en wanneer u beter belt. Meer in het <a href="blog.html">blog</a>.</p></div>{blogkaarten(bl)}</div></section>' if bl else ''

def dienst(d):
    items = [('Home', 'index.html'), ('Diensten', 'diensten.html'), (d['naam'], d['slug'] + '.html')]
    # alleen de steden met een eigen pagina voor deze dienst, op alfabet
    sd = ''.join(f'<a href="{dslink(d["slug"], s[1])}">{d["naam"]} {s[0]}</a>' for s in sorted(STEDEN, key=lambda s: s[0]) if s[1] in WIJKEN and d["slug"] in DS) + '<a href="werkgebied.html">Alle plaatsen</a>'
    aanpak = ''.join(f'<article class="pkaart"><h3>{E(t)}</h3><p>{E(p)}</p></article>' for t, p in d['aanpak'])
    verwant = '<div class="kaarten">' + ''.join(dienstkaart(D[x]) for x in VERWANT[d['slug']]) + '</div>'
    diep = ''.join(f'<section class="sectie{" sectie-wit" if n % 2 else ""}"><div class="wrap twee"><div class="kopblok"><h2 class="kap">{E(k)}</h2><p>{E(z)}</p></div><div class="tekst">' + ''.join(f'<h3>{E(h)}</h3><p>{E(x)}</p>' for h, x in delen) + '</div></div></section>\n' for n, (k, z, delen) in enumerate(DIEP[d['slug']]))
    srv = {"@type": "Service", "@id": BASIS + d['slug'] + '.html#dienst', "name": d['naam'], "serviceType": d['naam'], "description": d['intro'], "provider": {"@id": BASIS + "#bedrijf"},
           "areaServed": {"@type": "Country", "name": "Nederland"}, "url": BASIS + d['slug'] + '.html', "image": pxabs(d['foto'], 1200, 900)}
    return head(d['slug'] + '.html', f"{d['titel']} | Ravenberg", d['meta'], [srv, kruimel_schema(items), faq_schema(d['vragen'])], fotosrc(d['foto'], True)) + kop('diensten') + '<main id="inhoud">' + pkop(items, d['naam'], d['intro'], d['foto'], d['alt'], 'Foto: ' + d['naam'].lower()) + f'''
<section class="sectie sectie-wit"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Herkent u dit?</h2><p>Aan deze signalen merkt u dat het tijd is om te bellen.</p></div>
<ul class="signalen">{''.join(f'<li>{E(x)}</li>' for x in d['signalen'])}</ul>
</div></section>
<section class="sectie"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Wat u zelf alvast kunt doen</h2><p>Een paar stappen voordat de loodgieter er is. Twijfelt u? Bel ons, dan lopen we het samen door.</p></div>
<ol class="zelf">{''.join(f'<li><p>{E(x)}</p></li>' for x in d['zelf'])}</ol>
</div></section>
<section class="sectie sectie-wit"><div class="wrap">
<div class="kopblok"><h2 class="kap">Zo pakken we het aan</h2><p>Wat we doen als we bij u zijn.</p></div>
<div class="pkaarten pk3">{aanpak}</div>
</div></section>
{diep}
<section class="sectie" id="tarieven"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Wat kost het?</h2><p>U hoort de prijs altijd voordat we beginnen. <a href="kosten.html">Alle kosten en tarieven</a></p></div>
<div>{tarief(d['slug'])}</div>
</div></section>
<section class="sectie sectie-wit"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">{d['naam']} bij u in de buurt</h2><p>We werken door heel Nederland.</p></div>
<div class="tekst"><p>Zoek uw plaats en lees wat we daar aan leidingen en ondergrond tegenkomen.</p><p><a class="knop knop-donker" href="werkgebied.html">Zoek uw plaats</a></p></div>
</div></section>
{reviews_blok(kies_reviews(KW[d['slug']]), 'Wat klanten zeggen' if True else 'Wat klanten zeggen')}
<section class="sectie" id="vragen"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Vragen over {d.get('over', d['naam'].lower())}</h2><p>Staat uw vraag er niet bij? Kijk bij <a href="vragen.html">alle vragen</a>.</p></div>
{vragen_html(d['vragen'])}
</div></section>
<section class="sectie sectie-wit"><div class="wrap">
<div class="kopblok"><h2 class="kap">Diensten die hierbij horen</h2><p>Soms zit de oorzaak net ergens anders. Deze diensten liggen het dichtst bij {d.get('over', d['naam'].lower())}.</p></div>
{verwant}
<p class="onder"><a class="knop knop-wit" href="diensten.html">Alle diensten op een rij{PIJL}</a></p>
</div></section>
{dienstblogs(d)}
{slot(d['naam'] + '? Bel ons meteen.')}
</main>
''' + voet()

# ---------- plaatspagina ----------
ZH_WATER = {'Den Haag': 'Dunea', 'Leiden': 'Dunea', 'Zoetermeer': 'Dunea', 'Wassenaar': 'Dunea', 'Katwijk': 'Dunea', 'Leidschendam-Voorburg': 'Dunea', 'Voorschoten': 'Dunea', 'Oegstgeest': 'Dunea', 'Noordwijk': 'Dunea',
            'Rotterdam': 'Evides', 'Schiedam': 'Evides', 'Vlaardingen': 'Evides', 'Maassluis': 'Evides', 'Capelle aan den IJssel': 'Evides', 'Dordrecht': 'Evides', 'Nissewaard': 'Evides', 'Barendrecht': 'Evides', 'Ridderkerk': 'Evides',
            'Gouda': 'Oasen', 'Krimpenerwaard': 'Oasen', 'Gorinchem': 'Oasen', 'Molenlanden': 'Oasen', 'Bodegraven-Reeuwijk': 'Oasen', 'Alphen aan den Rijn': 'Oasen', 'Waddinxveen': 'Oasen'}
def waterbedrijf(p):
    """Alleen waar het zeker is; anders leeg (dan staat het niet op de pagina)."""
    g, pr = p['gem'], p['prov']
    if pr == 'Groningen': return 'Waterbedrijf Groningen'
    if pr in ('Friesland', 'Overijssel', 'Flevoland', 'Gelderland'): return 'Vitens'
    if pr == 'Utrecht': return '' if g in ('Eemnes', 'De Ronde Venen', 'Stichtse Vecht') else 'Vitens'
    if pr == 'Drenthe': return '' if g in ('Tynaarlo', 'Noordenveld') else 'WMD'
    if pr == 'Zeeland': return 'Evides'
    if pr == 'Limburg': return 'WML'
    if pr == 'Noord-Brabant': return 'Evides' if g in ('Bergen op Zoom', 'Woensdrecht') else '' if g in ('Steenbergen', 'Roosendaal', 'Moerdijk', 'Halderberge') else 'Brabant Water'
    if pr == 'Noord-Holland': return 'Waternet' if g in ('Amsterdam', 'Amstelveen', 'Diemen', 'Ouder-Amstel', 'Heemstede') else '' if g in ('Hilversum', 'Gooise Meren', 'Huizen', 'Laren', 'Blaricum', 'Wijdemeren', 'Haarlemmermeer', 'Aalsmeer', 'Uithoorn') else 'PWN'
    return ZH_WATER.get(g, '')
def opsom(l): return l[0] if len(l) == 1 else ', '.join(l[:-1]) + ' en ' + l[-1]
# variant per plaats: plaatsen in dezelfde gemeente krijgen altijd een andere formulering dan hun buren
_RANG = {}
for _g in sorted({q['gem'] for q in PL}):
    for _i, _q in enumerate(sorted((q for q in PL if q['gem'] == _g), key=lambda q: q['slug'])): _RANG[_q['slug']] = _i
def kies(p, n): return (sum(ord(c) for c in p['gem']) + _RANG[p['slug']] * (1 if n < 4 else 3)) % n
def gelijk(a, b): return re.sub(r'[^a-z]', '', a.lower()) == re.sub(r'[^a-z]', '', b.lower())
def plaatszinnen(p):
    naam, gem = p['naam'], p['gem']
    gemn = {"'s-Gravenhage": 'Den Haag', "'s-Hertogenbosch": 'Den Bosch'}.get(gem, re.sub(r' \(.*\)$', '', gem))
    z = []
    if not gelijk(gemn, naam): z.append([f'{naam} hoort bij de gemeente {gemn}.', f'{naam} is onderdeel van de gemeente {gemn}.'][kies(p, 2)])
    if p['dorpen']: z.append(([f'We komen ook in {opsom(p["dorpen"][:4])}.', f'We werken ook in {opsom(p["dorpen"][:4])}.'] if z else [f'Behalve in {naam} werken we in {opsom(p["dorpen"][:4])}.', f'Naast {naam} zelf komen we in {opsom(p["dorpen"][:4])}.'])[kies(p, 2)])
    return ' '.join(z)

def stad(s):
    naam, slug, prov, net, wijken, buren, zin = s
    p = PX[slug]; gem = p['gem']; wb = waterbedrijf(p)
    gemn = {"'s-Gravenhage": 'Den Haag', "'s-Hertogenbosch": 'Den Bosch'}.get(gem, re.sub(r' \(.*\)$', '', gem))
    tel = nummer(net)
    items = [('Home', 'index.html'), ('Werkgebied', 'werkgebied.html'), (prov, provlink(prov)), (naam, stadlink(slug))]
    langste = max(len(w) for w in re.split(r'[ -]', naam)); lang = 'xl' if langste >= 15 else 'lang' if langste >= 12 else ''
    def slugvan(b):
        k = [q for q in PL if q['naam'] == b]
        k.sort(key=lambda q: q['prov'] != prov)
        return k[0]['slug'] if k else None
    # plaatsen uit de eigen gemeente eerst; geen kilometers, want die zijn hemelsbreed en kloppen niet over water
    _bv = sorted([b for b in buren if slugvan(b)], key=lambda b: PX[slugvan(b)]['gem'] != gem)
    buur = ''.join(f'<a href="{stadlink(slugvan(b))}">Loodgieter {b}</a>' for b in _bv)
    _dorpen = {x.lower() for x in p['dorpen']}
    _alg = ('Centrum', 'Binnenstad', 'Noord', 'Oost', 'Zuid', 'West', 'Midden', 'Zuid-West', 'Zuid-Oost', 'Nieuw-West', 'Oud-West', 'Oud-Noord', 'Oud-Zuid', 'Noordoost', 'Noordwest', 'Zuidwest', 'Zuidoost')
    _wn = lambda w: f'{naam}-{w}' if w in _alg else w
    _wl = [w for w in wijken if w.lower() not in _dorpen]
    # 20 dec: statistische buurtnamen horen niet in de tekst; een paar namen krijgen de gewone schrijfwijze
    _WNAAM = {'Indische buurt-Noord': 'Indische Buurt-Noord', 'Lentemorgen Ⅱ': 'Lentemorgen II', 'De Eng Noord West': 'De Eng Noordwest', 'Noetsele I': 'Noetsele', 'Velp-Noord boven spoorlijn': 'Velp-Noord', 'Velp-Zuid beneden spoorlijn': 'Velp-Zuid', 'Nieuw Namen': 'Nieuw-Namen', 's-Heerenbroek': "'s-Heerenbroek"}
    _WWEG = {'diepenveen': None, 'hulst': None, 'vianen': {'Zederik'}, 'goes': {'Eindewege', 'Oud-Sabbinge'}, 'coevorden': {'Vlieghuis en Padhuis', 'Steenwijksmoer'}, 'waddinxveen': {'Peter Zuidlaan en Horstenbuurt'}, 'badhoevedorp': {'Luchthaven Schiphol', 'Schiphol'}}
    _wl = [_WNAAM.get(w, w) for w in _wl if not re.search(r"\d|\(|/| - |Verspr|Schil rondom|gebied$|^Dorp$|^Dorpscentrum$|P\.H\.W|Uiterwaarden|Stationsomgeving|^Omgeving|Havens$|west van de|Luchthaven|-kern$| II en III$", w)]
    if slug in _WWEG: _wl = [] if _WWEG[slug] is None else [w for w in _wl if w not in _WWEG[slug]]
    _plaatsnamen = {q['naam'] for q in PL}
    _wl = [w for w in _wl if w not in _plaatsnamen or (slug, w) in WIJKPAGINAS]   # dorpen horen niet in de wijkenlijst
    _wl = [w for w in _wl if (slug, w) in WIJKPAGINAS or not (w.endswith(' kern') or any(d in _plaatsnamen and d != naam for d in re.split(r'[- ]', w)) or any(q != w and q != naam and w.startswith(q + ' ') for q in _plaatsnamen))]   # ook geen CBS-namen als 'Lochem kern' of 'Almen-Harfsen'
    wk = ''.join(f'<a href="{wijklink(slug, w)}">{_wn(w)}</a>' if (slug, w) in WIJKPAGINAS else f'<span>{_wn(w)}</span>' for w in _wl)
    if len(_wl) < 2: wk = ''
    _eigw = [w for w in _wl if w not in _alg and w not in _plaatsnamen]   # een dorp dat als wijk in de lijst staat, telt niet mee in 'van … tot …'
    dp = ''.join(f'<a href="{stadlink(slugvan(d))}">{d}</a>' if slugvan(d) else f'<span>{d}</span>' for d in p['dorpen'])
    dn = ''.join(f'<a href="{dslink(d["slug"], slug) if slug in WIJKEN and d["slug"] in DS else d["slug"] + ".html"}">{d["naam"]}</a>' for d in DIENSTEN) + '<a href="kosten.html">Kosten en tarieven</a>'
    vr = [(f'Bij wie meld ik een verstopt riool in {naam}?', [f'Zit de verstopping in uw eigen afvoer of op uw eigen terrein, dan belt u ons. Ligt het probleem in het riool onder de straat, dan meldt u dat bij de gemeente {gemn}. Hebben de buren ook last? Dan ligt het meestal aan het gemeenteriool.',
          f'Het riool onder de straat is van de gemeente {gemn}. Alles tot aan de erfgrens is van de eigenaar van het huis. Twijfelt u waar de verstopping zit, vraag dan of de buren hetzelfde merken. Zo ja, dan ligt het meestal aan het riool van de gemeente.',
          f'Tot aan de grens van uw perceel bent u zelf verantwoordelijk, daarna de gemeente {gemn}. Loopt alleen bij u het water niet weg, dan zit de verstopping bijna altijd op uw eigen terrein en kunt u ons bellen.'][kies(p, 3)])]
    if wb: vr.append((f'Wie levert het drinkwater in {naam}?', f'{wb}. Is er een storing in de levering, dan belt u {wb}. Voor alles achter de watermeter belt u ons.'))
    rond = p['dorpen'][:4] or buren[:4]
    if rond: vr.append((f'Werkt Ravenberg ook in de plaatsen rond {naam}?', (f'Ja. We komen onder meer in {opsom(rond)}.' if len(rond) > 1 else f'Ja, ook in {rond[0]}.')))
    gemn = {"'s-Gravenhage": 'Den Haag', "'s-Hertogenbosch": 'Den Bosch'}.get(gem, re.sub(r' \(.*\)$', '', gem))
    vr = PB.vragen(slug, naam, gemn, tel)[:2] + vr + PB.vragen(slug, naam, gemn, tel)[2:]
    _won = PB.woningen(slug, naam, gemn)
    won = f'<section class="sectie sectie-wit"><div class="wrap twee">{_won}</div></section>\n' if _won else ''
    _dl = lambda ds: dslink(ds, slug) if slug in WIJKEN and ds in DS else ds + '.html'
    feiten = [('Telefoon', f'<span class="leeg">{tel}</span>'), ('Gemeente', E(gemn)), ('Provincie', f'<a href="{provlink(prov)}">{prov}</a>'), ('Riool onder de straat', f'Gemeente {E(gemn)}')]
    pc = p['pc']
    if pc: feiten.insert(1, ('Postcodes', pc[0] if len(pc) == 1 else f'{pc[0]} en {pc[1]}' if len(pc) == 2 else f'{pc[0]} t/m {pc[-1]}' if int(pc[-1]) - int(pc[0]) + 1 == len(pc) else ', '.join(pc) if len(pc) <= 6 else ', '.join(pc[:5]) + f' en {len(pc) - 5} andere'))
    if wb: feiten.append(('Drinkwater', wb))
    fl = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in feiten)
    srv = {"@type": "Service", "@id": BASIS + stadlink(slug) + '#dienst', "name": f"Loodgieter {naam}", "serviceType": "Loodgieter", "provider": {"@id": BASIS + "#bedrijf"},
           "areaServed": {"@type": "City", "name": naam, "geo": {"@type": "GeoCoordinates", "latitude": p['lat'], "longitude": p['lon']}, "containedInPlace": {"@type": "AdministrativeArea", "name": prov}},
           "availableChannel": kanaal(tel), "url": BASIS + stadlink(slug)}
    if naam in PL2: srv["description"] = PL2[naam]
    foto = 'klus-bus'
    sdiep = ''
    if slug in STADDIEP:
        z, delen = STADDIEP[slug]
        sdiep = f'<section class="sectie"><div class="wrap twee"><div class="kopblok"><h2 class="kap">{PB.kop(slug, 'grond', naam)}</h2><p>{E(z)}</p></div><div class="tekst">' + ''.join(f'<h3>{E(h)}</h3><p>{E(x)}</p>' for h, x in delen) + '</div></div></section>\n'
    elif gem in GEMDIEP:
        z, delen = GEMDIEP[gem]
        sdiep = f'<section class="sectie"><div class="wrap twee"><div class="kopblok"><h2 class="kap">{PB.kop(slug, 'grondgem', naam)}</h2><p>{naam} ligt in de gemeente {re.sub(r' \(.*\)$', '', gem)}. {E(z)}</p></div><div class="tekst">' + ''.join(f'<h3>{E(h)}</h3><p>{E(x)}</p>' for h, x in delen) + '</div></div></section>\n'
    for _a, _b in _VERB: zin = zin.replace(_a.strip(), _b.strip())
    _klein = slug not in WIJKEN   # de vijftien steden met stadsdelen houden hun eigen dieptetekst
    _bron = PL2.get(naam, '') or (' '.join(x for h, x in STADDIEP[slug][1]) if (_klein and slug in STADDIEP) else '')
    _pz = []
    for z in re.split(r'(?<=[.!?])\s+', _bron):
        if z and _EIGEN.search(z) and not _NIET.search(z) and not _TRIV.search(z) and z not in _pz and not re.match(r'(Dan|Daar\w*|Die|Dat|Ze|Hier\w*|Er|Het|Hij|Zo|Ook|Wel|Maar|En)\b', z) and not re.search(r'\b(dan|daardoor|daarom|dus)\b', z) and len(z.split()) >= 5: _pz.append(z)
    _pz = _pz[:4]
    eigen_grond = ' '.join(_pz)
    if eigen_grond and not re.search(r'\b' + re.escape(naam) + r'\b', eigen_grond): eigen_grond = re.sub(r'^(Het dorp|Het stadje|De stad|De plaats|Het) ', naam + ' ', eigen_grond, count=1) if re.match(r'(Het dorp|Het stadje|De stad|De plaats|Het) (ligt|staat|is|heeft)\b', eigen_grond) else eigen_grond
    if eigen_grond and not re.search(r'\b' + re.escape(naam) + r'\b', eigen_grond): eigen_grond = re.sub(r'^De (bodem|grond) (is|bestaat)\b', lambda m: f'De {m.group(1)} in {naam} {m.group(2)}', eigen_grond, count=1)
    eigen = f'<p>{E(zin)}</p>' if zin else ''
    wijkblok = (f'<div class="kopblok"><h2 class="kap">Wijken in {naam}</h2></div><div class="chips">{wk}</div>' if wk else '') + (f'<div class="kopblok"{" style=margin-top:28px" if wk else ""}><h2 class="kap">Dorpen bij {naam}</h2></div><div class="chips">{dp}</div>' if dp else '')
    # --- vaste opbouw plaatspagina (19 dec 2026), teksten uit plaats_nieuw.py; Tiel heeft eigen teksten in pilot_tiel.py ---
    import plaats_nieuw as N, zlib
    T = __import__('pilot_tiel') if slug == 'tiel' else None
    # drie lengtes (richtlijn klant): dorp kort, middelgrote plaats als Tiel, grote stad volledig
    niveau = 'stad' if (slug in WIJKEN or p['n'] >= 100000) else 'middel' if p.get('groot') else 'dorp'
    if T: niveau = 'stad'
    def kz(zout, n): return zlib.crc32((slug + '|' + zout).encode()) % n
    def f(t): return t.replace('{n}', naam).replace('{g}', gemn).replace('{t}', tel).replace('{net}', net)
    def kv(lijst, zout): return f(lijst[0 if ((slug in ('arnhem', 'tiel') and zout.endswith('kop')) or (slug == 'arnhem' and zout == 'intro')) else kz(zout, len(lijst))])   # Arnhem en Tiel: de koppen uit het advies van de klant
    eur = lambda b: ('€ ' + f'{b:.2f}'.replace('.', ',')).replace(',00', '')
    if T:
        intro, omg_kop, omg = T.INTRO, f'Uw loodgieter in {naam}', ''.join(f'<p>{E(x)}</p>' for x in T.OMGEVING)
        spoed_tekst, spoed_lijst, spoed_slot = T.SPOED_TEKST, T.SPOED_LIJST, T.SPOED_SLOT
        diensten = T.DIENSTEN
        lokaal_kop, lokaal_intro, lokaal_slot = T.LOKAAL_KOP, 'De grond en de bouwjaren bepalen wat er met leidingen en afvoeren gebeurt.', T.LOKAAL_SLOT
        lokaal = ''.join(f'<h3>{E(h)}</h3><p>{E(t)}</p>' for h, t in T.LOKAAL)
        wijken_kop, wijken_tekst = f'Loodgieterswerk in de wijken van {naam}', T.WIJKEN_TEKST
        wijkhtml = '<dl class="tarief wijkrij">' + ''.join(f'<div><dt>{(f"<a href={chr(34)}{wijklink(slug, w)}{chr(34)}>{w}</a>" if (slug, w) in WIJKPAGINAS else w)}</dt><dd>{E(t)}</dd></div>' for w, t in T.WIJKEN) + '</dl>' + ''
        kosten_kop, kosten_intro, kosten_slot = T.KOSTEN_KOP, T.KOSTEN_INTRO, T.KOSTEN_SLOT
        waarom_kop, waarom = T.WAAROM_KOP, T.WAAROM
        ww_kop, werk_intro, werk = 'Onze werkwijze', T.WERK_INTRO, T.WERK
        riool_kop, riool_intro, stappen_l, riool_slot = T.RIOOL_KOP, T.RIOOL[0], T.RIOOL_STAPPEN, T.RIOOL_SLOT
        buurt_kop, vragen_kop, meta = f'Loodgieter in de buurt van {naam}', f'Veelgestelde vragen in {naam}', T.META.format(tel=tel)
    else:
        intro, omg_kop = (f(N.INTRO[0]) if slug == 'arnhem' else f(N.INTRO[1 + kz('intro', len(N.INTRO) - 1)])), kv(N.OMGEVING_KOP, 'omgkop')
        _sd = _eigw if len(_eigw) >= 2 else [_wn(w) for w in _wl]
        if slug in STADPROB and slug != 'arnhem' and len(_sd) >= 2: intro = ' '.join(re.split(r'(?<=[.?])\s+', intro)[:2]) + f' Wij komen in alle stadsdelen van {naam}, van {lidw(_sd[0])} tot {lidw(_sd[-1])}.'
        _wz = ('Of u nu in een karakteristieke woning in het Spijkerkwartier woont of in een moderne woning in Schuytgraaf, wij stemmen onze werkzaamheden af op uw woning en installatie.' if slug == 'arnhem'
               else (lambda z: z[0].upper() + z[1:])(kv(N.WIJKZIN, 'wijkzin').replace('{w1}', lidw(_eigw[0])).replace('{w2}', lidw(_eigw[-1]))) if len(_eigw) >= 2 else kv(N.WIJKZIN_ALG, 'wijkzin'))
        omg = ''.join(f'<p>{E(f(x).replace("{wijkzin}", _wz))}</p>' for x in N.OMGEVING_TEKST[0 if slug == 'arnhem' else 1 + kz('omgtekst', len(N.OMGEVING_TEKST) - 1)])   # tekst 1 is de tekst van de klant voor Arnhem
        spoed_tekst, spoed_slot = kv(N.SPOED_TEKST, 'spoed') + '</p><p>' + kv(N.SPOED_TEKST2, 'spoed2'), kv(N.SPOED_SLOT, 'spoedslot')
        _b = kz('spoedlijst', len(N.SPOED_LIJST)); spoed_lijst = [N.SPOED_LIJST[(_b + i) % len(N.SPOED_LIJST)] for i in range(4 if niveau == 'dorp' else 6)]
        diensten = [(f(k[kz('dk' + str(i), len(k))]), f(t[kz('dt' + str(i), len(t))]), l) for i, (k, l, t) in enumerate(N.DIENSTEN)]   # acht diensten op elke plaatspagina (wens klant 19 dec)
        lokaal_kop, lokaal_intro, lokaal_slot = kv(N.LOKAAL_KOP, 'lokkop'), kv(N.LOKAAL_INTRO, 'lokintro'), kv(N.LOKAAL_SLOT, 'lokslot')
        lokaal = ''
        if slug in STADPROB:
            lokaal_intro = STADPROB[slug]['intro']; lokaal = ''.join(f'<h3>{E(h)}</h3><p>{E(x)}</p>' for h, x in STADPROB[slug]['blokken']); _grondtekst = ''
        elif slug in STADDIEP and not _klein:
            lokaal = ''.join(f'<h3>{E(h)}</h3><p>{E(x)}</p>' for h, x in STADDIEP[slug][1] if len(x.split()) >= 8)
            _grondtekst = ' '.join(x for h, x in STADDIEP[slug][1]) + ' ' + PL2.get(naam, '')
        else:
            # geen gemeentetekst over andere dorpen: alleen de grond van de plaats zelf telt
            _pl = PL2.get(naam, '')
            _gz = ' '.join(z for h, x in (GEMDIEP.get(gem) or ('', []))[1] for z in re.split(r'(?<=[.!?])\s+', x) if re.search(r'\b' + re.escape(naam) + r'\b', z))
            # 20 dec: alleen de eigen tekst van de plaats bepaalt de grond; bij twijfel geen uitspraak
            _grondtekst = '' if re.search(r'afgegraven|\bgeen (klei|veen|zand)|zavel', _pl) else _pl
        _gn = [nm for nm, (pat, v) in zip(('klei', 'veen', 'zand', ''), N.GROND_LEIDING) if nm and re.search(pat, _grondtekst, re.I)][:2]
        _gl = [v[kz('gl' + str(i), len(v))] for i, (pat, v) in enumerate(N.GROND_LEIDING) if re.search(pat, _grondtekst, re.I)][:2]
        if _gl and _klein:
            _kopzin = ([f'{naam} ligt op {_gn[0]}grond.', f'De ondergrond in {naam} is {_gn[0]}.'] if len(_gn) == 1 else [f'In {naam} komen {_gn[0]} en {_gn[1]} allebei voor.', f'De ondergrond in {naam} is deels {_gn[0]} en deels {_gn[1]}.'])[kz('gk', 2)] if _gn else ''
            _heeftnaam = bool(re.search(r'\b' + re.escape(naam) + r'\b', eigen_grond))
            lokaal = (f'<p>{E(_kopzin)}</p>' if _kopzin else '') + ''.join(f'<p>{E(x)}</p>' for x in _gl)   # geen losse zinnen over de plaats meer: alleen grond en gevolg voor de leidingen
        elif _klein: lokaal = ''
        if _klein:   # elke plaats zonder eigen stadstekst: drie algemene probleemblokken, per plaats een andere keuze
            _np = len(N.PROBLEMEN); _a = kz('prob', _np); _st = 1 + kz('probstap', _np - 1)
            while __import__('math').gcd(_st, _np) != 1: _st += 1
            _dt = ' '.join(d[1] for d in diensten).lower()
            def _mag(pr):
                k = pr['kop'][0]
                return not ((niveau == 'dorp' and 'appartement' in k.lower()) or ('zand' in _gn and 'Verzakte' in k) or ('Loden' in k and 'loden' in _dt))
            _keus = [pr for pr in (N.PROBLEMEN[(_a + q * _st) % _np] for q in range(_np)) if _mag(pr)][:3]
            for _i, _pr in enumerate(_keus):
                _pk = _pr["kop"][kz("pk" + str(_i), len(_pr["kop"]))]
                if '{n}' in _pk and ('in ' + E(naam)) in lokaal.split('<h3>', 1)[-1] and '<h3>' in lokaal: _pk = next((k for k in _pr["kop"] if '{n}' not in k), _pk.replace(' in {n}', ''))   # hoogstens één kop met de plaatsnaam
                lokaal += f'<h3>{E(f(_pk))}</h3><p>{E(f(_pr["tekst"][kz("pt" + str(_i), len(_pr["tekst"]))]))}</p>'
            lokaal_intro = kv(N.PROB_INLEIDING, 'probintro')
        if not _gl and not lokaal: lokaal = ''
        wijken_kop, wijken_tekst = kv(N.WIJKEN_KOP, 'wijkkop'), kv(N.WIJKEN_TEKST, 'wijktekst')
        # alleen tekst en wijken; de dorpen eromheen staan onderaan bij 'in de buurt' (wens klant 19 dec)
        wijkhtml = f'<div class="chips">{wk}</div>' if wk else ''
        if slug == 'arnhem': wijken_tekst = 'Ravenberg Loodgieters is actief in alle wijken van Arnhem, van de karakteristieke woningen in het Spijkerkwartier en Klarendal tot de moderne nieuwbouwwoningen in Schuytgraaf. U kunt bij ons terecht voor het verhelpen van lekkages, het ontstoppen van afvoeren, cv-ketelreparaties en het aanleggen van nieuw leidingwerk. Zowel voor spoedgevallen als geplande werkzaamheden staan wij voor u klaar.'
        elif wk:
            _van = f', van {lidw(_eigw[0])} tot {lidw(_eigw[-1])}' if len(_eigw) >= 2 else ''
            wijken_tekst = kv([f'Ravenberg Loodgieters is actief in alle wijken van {naam}{_van}. U kunt bij ons terecht voor het verhelpen van lekkages, het ontstoppen van afvoeren, cv-ketelreparaties en het aanleggen van nieuw leidingwerk. Voor spoed en voor gepland werk staan wij voor u klaar.',
                               f'Onze loodgieters werken in alle wijken van {naam}{_van}. Wij verhelpen lekkages, ontstoppen afvoeren en riolen, repareren cv-ketels en leggen nieuw leidingwerk aan. U kunt ons bellen voor spoed en voor werk dat u vooruit plant.',
                               f'In elke wijk van {naam} kunt u Ravenberg Loodgieters inschakelen{_van}. Voor een lekkage, een verstopte afvoer, een storing aan de cv-ketel of nieuw leidingwerk komen wij bij u langs, bij spoed en op afspraak.'], 'wijktekst2')
        kosten_kop, kosten_intro, kosten_slot = kv(N.KOSTEN_KOP, 'kostkop'), kv(N.KOSTEN_INTRO, 'kostintro'), kv(N.KOSTEN_SLOT, 'kostslot')
        waarom_kop = kv(N.WAAROM_KOP, 'waaromkop')
        waarom = [(f(h[kz('wh' + str(i), 2)]), f(t[kz('wt' + str(i), 2)])) for i, (h, t) in enumerate(N.WAAROM)]
        if niveau != 'stad': waarom = [w for i, w in enumerate(waarom) if i not in [(0, 5), (4, 5), (0, 4)][kz('wk', 3)]]
        ww_kop, werk_intro = kv(N.WERKWIJZE_KOP, 'wwkop'), kv(N.WERK_INTRO, 'werkintro')
        _w = kz('werk', len(N.WERK)); werk = N.WERK if niveau == 'stad' else [N.WERK[(_w + i * 3) % len(N.WERK)] for i in range(5)]
        riool_kop, riool_intro = kv(N.RIOOL_KOP, 'rioolkop'), kv(N.RIOOL_INTRO, 'rioolintro')
        stappen_l, riool_slot = rioolblok(gem, gemn, kz)
        buurt_kop, vragen_kop, meta = kv(N.BUURT_KOP, 'buurtkop'), kv(N.VRAGEN_KOP, 'vraagkop'), kv(N.META, 'meta')
    dblok = ''.join(f'<article class="pkaart"><h3>{E(h)}</h3><p>{E(t)}</p><p class="pk-links">' + ''.join(f'<a href="{_dl(ds)}">{E(lt)}{PIJL}</a>' for lt, ds in ls) + '</p></article>' for h, t, ls in diensten)
    kosten = ''.join(f'<tr><th scope="row">{E(o)}</th><td>{v + " " if v else ""}{eur(b)}<small class="incl">{inclbtw(b)} incl. btw</small></td></tr>' for o, b, v in N.KOSTEN)
    waaromhtml = ''.join(f'<article class="pkaart"><h3>{E(h)}</h3><p>{E(t)}</p></article>' for h, t in waarom)
    stappen = ''.join(f'<li><b>{E(h)}</b><span>{E(t)}</span></li>' for h, t in stappen_l)
    werkhtml = ''.join(f'<figure><img src="media/{fo}.webp" width="480" height="480" alt="{E(h)}" loading="lazy" decoding="async"><figcaption><b>{E(h)}</b>{E(t) if T else ''}</figcaption></figure>' for fo, h, t in werk)
    # secties in vaste volgorde; wit en gebroken wit wisselen vanzelf af, ook als een blok ontbreekt
    vr_toon = vr if T else vr[:6] if niveau == 'stad' else vr[:4]
    n_rev = 6 if niveau == 'stad' else 3
    blokken = [('', f'<div class="wrap">\n<div class="kopblok">{label("Diensten")}<h2 class="kap">{E(kv(N.DIENSTEN_KOP, 'dienstkop'))}</h2><p>Per dienst leest u wat er aan de hand kan zijn en wat we eraan doen.</p></div>\n<div class="pkaarten pk-2">{dblok}</div>\n</div>', 'diensten')]
    if lokaal: blokken.append(('', f'<div class="wrap twee">\n<div class="kopblok"><h2 class="kap">{E(lokaal_kop)}</h2><p>{E(lokaal_intro)}</p></div>\n<div class="tekst">{lokaal}{f'<p>{E(lokaal_slot)}</p>' if (T or niveau == 'dorp') else ''}</div>\n</div>', ''))
    if wijkhtml: blokken.append(('', f'<div class="wrap twee">\n<div class="kopblok"><h2 class="kap">{E(wijken_kop)}</h2><p>{E(wijken_tekst)}</p></div>\n<div>{wijkhtml}</div>\n</div>', ''))
    blokken += [('', f'<div class="wrap twee">\n<div class="kopblok"><h2 class="kap">{E(kosten_kop)}</h2><p>{E(kosten_intro)}</p></div>\n<div><div class="prijsvak"><table class="prijs"><thead><tr><th scope="col">Onderdeel</th><th scope="col">Prijs excl. en incl. btw</th></tr></thead><tbody>{kosten}</tbody></table></div>\n<p>{E(kosten_slot)}</p><p class="klein">Onder elk bedrag staat de prijs inclusief 21% btw. Alle tarieven staan op de <a href="kosten.html">tarievenpagina</a>.</p></div>\n</div>', 'kosten'),
                ('waarom', f'<div class="wrap">\n<div class="kopblok"><h2 class="kap">{E(waarom_kop)}</h2></div>\n<div class="pkaarten pk-3">{waaromhtml}</div>\n</div>', ''),
                ('ww', f'<div class="wrap">\n<div class="kopblok">{label("Werkwijze")}<h2 class="kap">{E(ww_kop)}</h2><p>Van het eerste telefoontje tot de werkbon.</p></div>\n{werkwijze_html()}\n</div>', ''),
                ('', f'<div class="wrap">\n<div class="kopblok">{label("Ons werk")}<h2 class="kap">{E(kv(N.WERK_KOP, 'werkkop'))}</h2><p>{E(werk_intro)}</p></div>\n<div class="werkfotos">{werkhtml}</div>\n</div>', 'werk'),
                ('', f'<div class="wrap twee">\n<div class="kopblok"><h2 class="kap">{E(riool_kop)}</h2><p>{E(riool_intro)}</p></div>\n<div><ol class="rioolstappen">{stappen}</ol><p>{riool_slot}</p></div>\n</div>', 'riool'),
                ('reviews', '', ''),
                ('', f'<div class="wrap twee">\n<div class="kopblok"><h2 class="kap">{E(buurt_kop)}</h2><p>Ook rond {naam} zijn we dag en nacht bereikbaar.</p></div>\n<div class="chips">{buur}<a href="{provlink(prov)}">Heel {prov}</a></div>\n</div>', ''),
                ('', f'<div class="wrap twee">\n<div class="kopblok"><h2 class="kap">{E(vragen_kop)}</h2></div>\n{vragen_html(vr_toon)}\n</div>', 'vragen')]
    if niveau == 'dorp': blokken = [b for b in blokken if b[0] not in ('ww', 'waarom')]
    uit, wit = [], False   # na het donkere spoedblok begint de eerste sectie op gebroken wit
    for soort, inh, sid in blokken:
        if soort == 'reviews': uit.append(reviews_blok(kies_reviews([], n_rev, STEDEN.index(s) * 3), kv(N.REVIEWS_KOP, 'revkop'), wit=wit))
        else: uit.append(f'<section class="sectie{" sectie-wit" if wit else ""}"{f" id={chr(34)}{sid}{chr(34)}" if sid else ""}>{inh}</section>')
        wit = not wit
    busfoto = ''
    if True:   # foto van de monteur bij de bus onder het spoedblok (akkoord klant 19 dec)
        _bs, _bset, _bsz = fotosrc('klus-bus', True)
        busfoto = f'<div class="wrap"><div class="spoedfoto fotovak"><img src="{E(_bs)}" srcset="{E(_bset)}" sizes="(min-width:1040px) 1100px, 100vw" width="1200" height="900" alt="Loodgieter van Ravenberg loopt met gereedschap naar de bus" loading="lazy"></div></div>'
    return head(stadlink(slug), PB.titel(slug, naam, tel), meta,
                [srv, kruimel_schema(items), faq_schema(vr_toon)], TEAMLCP) + kop('werkgebied') + '<main id="inhoud">' + pkop(items, f'Loodgieter <span class="{lang}" style="display:block">{naam}</span>', intro, foto, f'Loodgieter {naam}: monteur van Ravenberg met gereedschap bij de bus', f'Foto: loodgieter in {naam}', tel, team=True) + f'''
<section class="sectie sectie-wit"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">{E(omg_kop)}</h2></div>
<div class="tekst">{omg}</div>
</div></section>
<section class="sectie sectie-nacht" id="spoed"><div class="wrap twee">
<div class="kopblok">{label('Spoed', donker=True)}<h2 class="kap">{E(kv(N.SPOED_KOP, 'spoedkop'))}</h2><p>{E(spoed_tekst).replace('&lt;/p&gt;&lt;p&gt;', '</p><p>')}</p>
<div class="knoppen"><a class="knop knop-oranje" href="#bellen">{TELSVG}Bel <span class="nr leeg">{tel}</span></a><a class="knop knop-lijn" href="{_dl('spoed')}">Meer over spoed</a></div></div>
<div><ul class="signalen">{''.join(f'<li>{E(x)}</li>' for x in spoed_lijst)}</ul><p class="spoed-slot">{E(spoed_slot)}</p></div>
</div>{busfoto}</section>
{chr(10).join(uit)}
{slot(E(f(N.SLOT_KOP[1]) if (kv(N.SPOED_KOP, 'spoedkop').startswith(('Direct', 'Loodgieter met spoed')) and kv(N.SLOT_KOP, 'slotkop').startswith('Direct')) else kv(N.SLOT_KOP, 'slotkop')), tel)}
</main>
''' + voet()

def bloglink(slug): return 'blog-' + slug + '.html'
def opmaak(tekst):
    """Regels met '- ' worden een lijst, regels met '1. ' een genummerde lijst, de rest alinea's. Links: [[d:slug|tekst]], [[b:slug|tekst]], [[kosten|tekst]]."""
    def link(m):
        doel, txt = m.group(1), m.group(2)
        if doel.startswith('d:'): href = doel[2:] + '.html'
        elif doel.startswith('b:'): href = bloglink(doel[2:])
        else: href = doel + '.html'
        return f'<a href="{href}">{txt}</a>'
    uit = []; soort = None
    for r in tekst.split('\n'):
        r = r.strip()
        if not r: continue
        m = re.match(r'^(\d+)\.\s+(.*)', r)
        nu = 'ul' if r.startswith('- ') else 'ol' if m else None
        if nu != soort:
            if soort: uit.append(f'</{soort}>')
            if nu: uit.append(f'<{nu}>')
            soort = nu
        inhoud = E(r[2:] if nu == 'ul' else m.group(2) if nu == 'ol' else r)
        inhoud = re.sub(r'\[\[([a-z0-9:-]+)\|([^\]]+)\]\]', link, inhoud)
        uit.append(f'<li>{inhoud}</li>' if nu else f'<p>{inhoud}</p>')
    if soort: uit.append(f'</{soort}>')
    return ''.join(uit)
def blogkaarten(lijst):
    return '<div class="blogs">' + ''.join(f'<a class="blogkaart" href="{bloglink(b["slug"])}"><span class="blogdienst">{D[b["dienst"]]["naam"]}</span><h3>{E(b["titel"])}</h3><p>{E(b["kort"])}</p><span class="meer">Lees verder</span></a>' for b in lijst) + '</div>'
def blogs_bij(p):
    i = kies(p, len(BLOGS))
    kies3 = [BLOGS[i], BLOGS[(i + 7) % len(BLOGS)], BLOGS[(i + 13) % len(BLOGS)]]
    if p['prov'] == 'Limburg' and BL['kalk-en-hard-water'] not in kies3: kies3[0] = BL['kalk-en-hard-water']
    links = ''.join(f'<li><a href="{bloglink(b["slug"])}">{E(b["titel"])}</a></li>' for b in kies3)
    return f'<section class="sectie sectie-wit"><div class="wrap twee"><div class="kopblok"><h2 class="kap">Zelf eerst kijken?</h2><p>Uitleg van onze loodgieters. Meer in het <a href="blog.html">blog</a>.</p></div><ul class="vraaglijst leeslijst">{links}</ul></div></section>'
def blog(b):
    naam = bloglink(b['slug']); d = D[b['dienst']]
    items = [('Home', 'index.html'), ('Blog', 'blog.html'), (b['titel'], naam)]
    woorden = len(' '.join([b['intro']] + [s[1] for s in b['secties']] + [b.get('bellen', '')] + [q + ' ' + a for q, a in b['vragen']]).split())
    minuten = max(2, round(woorden / 200))
    lijf = ''.join(f'<h2>{E(k)}</h2>{opmaak(t)}' for k, t in b['secties'])
    bel = f'<div class="belblok"><h2>Wanneer belt u een loodgieter?</h2>{opmaak(b["bellen"])}</div>' if b.get('bellen') and not any(k == "Wanneer belt u een loodgieter?" for k, t in b["secties"]) else ''
    vr = [(q, re.sub(r'\[\[[a-z0-9:-]+\|([^\]]+)\]\]', r'\1', a)) for q, a in b['vragen']]
    vrhtml = vragen_html([(q, a) for q, a in vr])
    art = {"@type": "BlogPosting", "@id": BASIS + naam + '#artikel', "headline": b['titel'], "description": b['kort'], "inLanguage": "nl-NL", "datePublished": BLOGDATUM, "dateModified": BLOGDATUM,
           "author": {"@id": BASIS + "#bedrijf"}, "publisher": {"@id": BASIS + "#bedrijf"}, "mainEntityOfPage": BASIS + naam, "image": pxabs(d['foto'], 1200, 900), "wordCount": woorden}
    verwant = [BL[s] for s in b['verwant'] if s in BL]
    return head(naam, f'{b["titel"]} | Ravenberg', b['kort'], [kruimel_schema(items), art, faq_schema(vr)], fotosrc(d['foto'], True)) + kop('blog') + '<main id="inhoud">' + pkop(items, E(b['titel']), b['intro'], d['foto'], d['alt'], 'Foto: ' + d['naam'].lower()) + f'''
<section class="sectie sectie-wit"><div class="wrap">
<article class="tekst artikel">
<p class="klein">Door Ravenberg Loodgieters · leestijd {minuten} minuten · hoort bij <a href="{d['slug']}.html">{d['naam']}</a></p>
{lijf}
{bel}
</article>
</div></section>
<section class="sectie" id="vragen"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Veelgestelde vragen</h2><p>Meer vragen? Kijk bij <a href="vragen.html">alle vragen</a> of bij <a href="kosten.html">kosten</a>.</p></div>
{vrhtml}
</div></section>
<section class="sectie sectie-wit"><div class="wrap">
<div class="kopblok"><h2 class="kap">Lees ook</h2></div>
{blogkaarten(verwant)}
</div></section>
{slot()}
</main>
''' + voet()
def blog_overzicht():
    items = [('Home', 'index.html'), ('Blog', 'blog.html')]
    per = ''.join(f'<h2 class="kap" style="margin:34px 0 14px">{d["naam"]}</h2>' + blogkaarten([b for b in BLOGS if b['dienst'] == d['slug']]) for d in DIENSTEN if any(b['dienst'] == d['slug'] for b in BLOGS))
    lijst = {"@type": "Blog", "@id": BASIS + 'blog.html#blog', "name": "Blog van Ravenberg Loodgieters", "publisher": {"@id": BASIS + "#bedrijf"}, "blogPost": [{"@type": "BlogPosting", "headline": b['titel'], "url": BASIS + bloglink(b['slug'])} for b in BLOGS]}
    return head('blog.html', 'Blog: uitleg en tips van de loodgieter | Ravenberg', 'Praktische uitleg van onze loodgieters: wat u zelf kunt doen bij een verstopping, lekkage of storing, en wanneer u beter kunt bellen.',
                [kruimel_schema(items), lijst], fotosrc('klus-sifon', True)) + kop('blog') + '<main id="inhoud">' + pkop(items, 'Blog', 'Wat kunt u zelf doen bij een verstopte afvoer, een druppelende kraan of een ketel die uitvalt? Onze loodgieters leggen het stap voor stap uit, en zeggen erbij wanneer u beter kunt bellen.', 'klus-sifon', 'Loodgieter van Ravenberg maakt de sifon onder een gootsteen los', 'Foto: loodgieter aan het werk') + f'''
<section class="sectie sectie-wit"><div class="wrap">
{per}
</div></section>
{slot()}
</main>
''' + voet()

# ---------- wijk ----------
_WVERB = [('In de Achtse Barrier en Blixembosch zijn ze jonger en van kunststof.', 'In de Achtse Barrier en Blixembosch zijn de huizen jonger en de leidingen van kunststof.'),
          ('Kijkduin ligt aan zee en wordt vernieuwd. Daar speelt zout.', 'In Kijkduin tast de zilte zeelucht kranen en buitenleidingen sneller aan.'),
          ('Een lekkend riool dat grondwater wegtrekt is daarom meer dan een verstopping.', 'Een lekkend riool dat grondwater wegtrekt, kan daarom ook de fundering aantasten.'),
          ('Hatert, Grootstal en Brakkenstein zijn', 'Hatert en Grootstal zijn'),
          ('Oud-West, De Baarsjes en Bos en Lommer zijn tussen 1900 en 1940 gebouwd', 'Oud-West en De Baarsjes zijn tussen 1900 en 1930 gebouwd, Bos en Lommer vanaf de jaren dertig'),
          ('Bos en Lommer is jonger, van de jaren dertig tot vijftig. ', ''), ('tussen 1900 en 1935 gebouwd', 'tussen 1900 en 1930 gebouwd'),
          ('Die achterbouw is later bij de woning getrokken.', 'De werkplaats achter het huis is later bij de woning getrokken.'),
          ('Het is het laagste punt van de omgeving, dus het grondwater staat hoog.', 'De binnenstad is het laagste punt van de omgeving, dus het grondwater staat hoog.'),
          ('In Ypenburg en Leidschenveen liggen alle leidingen in de vloer en komen ze samen in een verdeler onder de trap.', 'In Ypenburg en Leidschenveen liggen de meeste leidingen in de vloer en komen ze samen in een verdeler, vaak onder de trap.')]
def _wtekst(t):
    for _a, _b in _WVERB: t = t.replace(_a.strip(), _b.strip())
    return re.sub(r'\b(is|zijn) van de jaren\b', r'\1 uit de jaren', re.sub(r'  +', ' ', t)).strip()
WPROB = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wijk_problemen.json'), encoding='utf-8'))
# indeling en extra vragen die de klant per wijk aanleverde (21 dec: Presikhaaf)
WGROEP = {'arnhem|Presikhaaf': [('Presikhaaf-West', 'Presikhaaf I, Presikhaaf II en Presikhaaf III'), ('Presikhaaf-Oost', 'Over het Lange Water en Elsweide')]}
WVRAAG = {'arnhem|Presikhaaf': [('Wat geef ik door bij een lekkage in mijn portiekflat?', 'Vertel ons waar u vocht ziet, op welke verdieping u woont en wanneer u de plek voor het eerst zag. Weten uw buren van een lekkage? Geef dat ook aan ons door.'),
                                ('Kan ik vooraf een prijs krijgen voor het verplaatsen van mijn douche?', 'Ja, vraag een offerte aan. Geef aan waar de douche nu staat en waar u die wilt hebben. We bekijken hoe de afvoer kan lopen en bespreken vooraf de kosten.')]}
def wijk(slug, w):
    wn, soort, zin, buurten = w
    for _a, _b in _WVERB: zin = zin.replace(_a, _b)
    buurten = [b for b in buurten if b != wn] or buurten
    p = PX[slug]; stadn = p['naam']; prov = p['prov']; gem = p['gem']; wb = waterbedrijf(p)
    vol = wn if wn.startswith(stadn) else f'{stadn} {wn}'
    # algemene namen (Centrum, Noord, West) krijgen in de tekst de stad erbij
    _ALG = ('Centrum', 'Binnenstad', 'Noord', 'Oost', 'Zuid', 'West', 'Midden', 'Zuid-West', 'Zuid-Oost', 'Nieuw-West', 'Oud-West', 'Oud-Noord', 'Oud-Zuid', 'Noordoost', 'Noordwest', 'Zuidwest', 'Zuidoost', 'Oude Wijken')
    _ln = lambda x: x if x.startswith(stadn) else (f'{stadn} {x}' if ('-' in x or ' ' in x or ' ' in stadn) else f'{stadn}-{x}') if x in _ALG else x   # advies klant 21 dec: Arnhem-Noord, Arnhem-Centrum
    wt = _ln(wn) if wn in _ALG else wn
    key = wijklink(slug, wn)
    wt = f'de binnenstad van {stadn}' if wn == 'Binnenstad' else f'het centrum van {stadn}' if wn == 'Centrum' else f'de oude wijken van {stadn}' if wn == 'Oude Wijken' else lidw(wt) if wt == wn else wt
    h1naam = _ln(wn) if wn in _ALG else wn if stadn in wn else f'{wn}, {stadn}'   # 'Arnhem-Zuid' krijgt de stad niet nog een keer erachter
    WP = WPROB.get(f'{slug}|{wn}')
    _pres = (slug, wn) == ('arnhem', 'Presikhaaf')
    items = [('Home', 'index.html'), ('Werkgebied', 'werkgebied.html'), (prov, provlink(prov)), (stadn, stadlink(slug)), (wn, key)]
    kopje, alle, blogs = SOORT[soort]
    # drie van de vijf punten, per wijk een andere combinatie
    rang = [x[0] for x in WIJKEN[slug] if x[1] == soort].index(wn)
    start = (zlib.crc32(slug.encode()) + 3 * rang) % len(alle)
    _eigen = (W2[slug][wn] + ' ' + zin).lower()
    _kand = [alle[(start + i) % len(alle)] for i in range(len(alle))]   # binnen één stad schuift elke wijk drie punten op
    punten = [x for x in _kand if not any(len(t) >= 6 and t.lower() in _eigen for t in re.split(r'[^A-Za-zÀ-ÿ]+', x[0]))][:3]   # geen punt dat de eigen alinea herhaalt
    if len(punten) < 3: punten = _kand[:3]
    tel = nummer(p['net'])
    langste = max(len(x) for x in re.split(r'[ -]', h1naam)); lang = 'xl' if langste >= 15 or len(h1naam) > 30 else 'lang' if langste >= 12 or len(h1naam) > 22 else ''
    bu = ''.join(f'<span>{E(b)}</span>' for b in buurten)
    pt = ''.join(f'<h3>{E(k)}</h3><p>{E(v)}</p>' for k, v in punten)
    dn = ''.join(f'<a href="{dslink(d["slug"], slug) if slug in WIJKEN and d["slug"] in DS else d["slug"] + ".html"}">{d["naam"]}</a>' for d in DIENSTEN) + '<a href="kosten.html">Kosten en tarieven</a>'
    andere = ''.join(f'<a href="{wijklink(slug, x[0])}">{E(_ln(x[0]))}</a>' for x in WIJKEN[slug] if x[0] != wn)
    bl = ''.join(f'<li><a href="{bloglink(s)}">{E(BL[s]["titel"])}</a></li>' for s in blogs)
    gemn = {"'s-Gravenhage": 'Den Haag', "'s-Hertogenbosch": 'Den Bosch'}.get(gem, re.sub(r' \(.*\)$', '', gem))
    _heel = ('de hele ' + wt[3:]) if wt.startswith('de ') else ('het hele ' + wt[4:]) if wt.startswith('het ') else 'heel ' + wt
    WG = WGROEP.get(f'{slug}|{wn}')
    vr = [(f'Werkt Ravenberg in {_heel}?', ('Ja, in ' + opsom([g for g, b in WG]) + '. Daaronder vallen ' + opsom([x for g, b in WG for x in re.split(r', | en ', b)]) + '.') if WG else f'Ja, in alle buurten van {wt}, waaronder {opsom(buurten[:4])}.' if len(buurten) > 1 and not all(b in wn for b in buurten) else f'Ja, in {_heel}.'),
          (f'Bij wie meld ik een verstopt riool in {wt}?', f'Zit de verstopping in uw eigen afvoer, dan belt u ons. Ligt het probleem onder de straat, dan meldt u dat bij de gemeente {gemn}. In een portiek of appartement gaat het vaak via de VvE of de verhuurder.')]
    if soort in ('oud', 'vooroorlogs'): vr.append(('Ligt er in mijn huis nog lood?', f'In huizen van voor 1960 kan dat. Kijk in de meterkast: lood is dofgrijs, zacht en loopt in flauwe bochten. Twijfelt u, dan komen we kijken.'))
    vr += [tuple(x) for x in WVRAAG.get(f'{slug}|{wn}', [])]
    srv = {"@type": "Service", "@id": BASIS + key + '#dienst', "name": f"Loodgieter {vol}", "serviceType": "Loodgieter", "provider": {"@id": BASIS + "#bedrijf"},
           "areaServed": {"@type": "Place", "name": vol, "containedInPlace": {"@type": "City", "name": stadn}}, "availableChannel": kanaal(tel), "url": BASIS + key}
    foto = 'klus-bus'
    # extra blokken alleen als ze over leidingen gaan; weetjes en herhalingen van de intro vallen af
    _w3 = []
    for h, x in W3.get(slug, {}).get(wn, []):
        x = ' '.join(z for z in re.split(r'(?<=[.!?])\s+', _wtekst(x)) if z and not _NIET.search(z) and not _TRIV.search(z))
        if re.search(r'leiding|riool|afvoer|lood|gres|gietijzer|kruipruimte|fundering|standleiding|verstop|lek|ketel|vloerverwarming', x, re.I) and len(x.split()) >= 14: _w3.append((h, x))
    _w3 = []   # 20 dec: losse wijkblokken vervallen (ligging en geschiedenis zonder gevolg voor het werk)
    # zelfde opbouw en koppen als de plaatspagina's (advies klant 19 dec), in de compacte vorm
    import plaats_nieuw as N
    gemn = {"'s-Gravenhage": 'Den Haag', "'s-Hertogenbosch": 'Den Bosch'}.get(gem, re.sub(r' \(.*\)$', '', gem))
    def kz(zout, n): return zlib.crc32((key + '|' + zout).encode()) % n
    def f(t): return t.replace('{n}', wt).replace('{g}', gemn).replace('{t}', tel).replace('{net}', p['net'])
    def kv(lijst, zout): return f(lijst[kz(zout, len(lijst))])
    _dl = lambda ds: dslink(ds, slug) if slug in WIJKEN and ds in DS else ds + '.html'
    omg = ''.join(f'<p>{E(f(x).replace("{wijkzin}", kv(N.WIJKZIN_ALG, "wijkzin")))}</p>' for x in N.OMGEVING_TEKST[kz('omgtekst', len(N.OMGEVING_TEKST))])
    _b = kz('spoedlijst', len(N.SPOED_LIJST)); spoed_lijst = [N.SPOED_LIJST[(_b + i) % len(N.SPOED_LIJST)] for i in range(4)]
    diensten = [(f(k[kz('dk' + str(i), len(k))]).replace(f' in {wt}', '') if wt.startswith(('de binnenstad', 'het centrum')) else f(k[kz('dk' + str(i), len(k))]), f(t[kz('dt' + str(i), len(t))]), l) for i, (k, l, t) in enumerate(N.DIENSTEN)]
    _sv = bool(re.search(r'stadsverwarming|warmtenet|stadswarmte', (W2[slug][wn] + ' ' + zin).lower()))
    _d2 = []
    for _i, (_k, _t, _l) in enumerate(diensten):
        _lnk = str(N.DIENSTEN[_i][1]).lower()
        if _sv and 'cv-ketel' in _lnk:
            _k, _t = 'Verwarming en cv-ketel', f'Heeft uw woning een eigen cv-ketel, dan verhelpen wij storingen en doen wij het onderhoud. Heeft u stadsverwarming, dan belt u bij een storing aan de afleverset de warmteleverancier. Voor de leidingen en radiatoren daarachter belt u ons.'
        if soort in ('jaren70', 'nieuwbouw') and 'loden' in _t.lower():
            _t = f(next(x for x in N.DIENSTEN[_i][2] if 'loden' not in x.lower() and 'lood' not in x.lower()))
        _d2.append((_k, _t, _l))
    diensten = _d2
    dblok = ''.join(f'<article class="pkaart"><h3>{E(h)}</h3><p>{E(t)}</p><p class="pk-links">' + ''.join(f'<a href="{_dl(ds)}">{E(lt)}{PIJL}</a>' for lt, ds in ls) + '</p></article>' for h, t, ls in diensten)
    eur = lambda b: ('€ ' + f'{b:.2f}'.replace('.', ',')).replace(',00', '')
    kosten = ''.join(f'<tr><th scope="row">{E(o)}</th><td>{v + " " if v else ""}{eur(b)}<small class="incl">{inclbtw(b)} incl. btw</small></td></tr>' for o, b, v in N.KOSTEN)
    stappen_l, riool_slot = rioolblok(gem, gemn, kz)
    stappen = ''.join(f'<li><b>{E(h)}</b><span>{E(t)}</span></li>' for h, t in stappen_l)
    _bs, _bset, _bsz = fotosrc('klus-bus', True)
    busfoto = f'<div class="wrap"><div class="spoedfoto fotovak"><img src="{E(_bs)}" srcset="{E(_bset)}" sizes="(min-width:1040px) 1100px, 100vw" width="1200" height="900" alt="Loodgieter van Ravenberg loopt met gereedschap naar de bus" loading="lazy"></div></div>'
    _buurtblok = f'<section class="sectie"><div class="wrap twee">\n<div class="kopblok"><h2 class="kap">Buurten in {wt}</h2><p>We komen in alle buurten van {wt}.</p></div>\n<div class="chips">{bu}</div>\n</div></section>' if len(buurten) >= 2 else ''
    _spoedkop = f('Loodgieter met spoed nodig in {n}?') if _pres else kv(N.SPOED_KOP, 'spoedkop'); _slotkop = f('Bel Ravenberg in {n}')
    _omgkop = f('Loodgieter in {n} voor reparatie en onderhoud') if _pres else kv(N.OMGEVING_KOP, 'omgkop')
    # lokale problemen: tekst in de vorm die de klant voor Presikhaaf aanleverde; zonder eigen tekst drie algemene blokken
    if WP:
        _lokintro = WP['intro']; _lokblok = ''.join(f'<h3>{E(a)}</h3><p>{E(b)}</p>' for a, b in WP['blokken'])
    else:
        _np = len(N.PROBLEMEN); _a = kz('prob', _np); _st = [1, 2, 4, 7, 8, 11, 13][kz('probstap', 7)]
        _keus = [pr for pr in (N.PROBLEMEN[(_a + q * _st) % _np] for q in range(_np)) if 'Loden' not in pr['kop'][0]][:3]
        _lokintro = kv(N.PROB_INLEIDING, 'probintro'); _lokblok = ''.join(f'<h3>{E(pr["kop"][0])}</h3><p>{E(f(pr["tekst"][kz("pt" + str(i), len(pr["tekst"]))]))}</p>' for i, pr in enumerate(_keus))
    _tl = f'<a href="tel:+31{tel.replace(" ", "")[1:]}">{tel}</a>'
    if WG:
        _wgtekst = f'Wij werken in {opsom([g for g, b in WG])}. Ook voor een afspraak in uw buurt kunt u ons bellen op {_tl}.'
        _wggroep = '<dl class="wgroep">' + ''.join(f'<div><dt>{E(g)}</dt><dd>{E(b)}</dd></div>' for g, b in WG) + '</dl>'
    elif len(buurten) >= 2:
        _wgtekst = f'Wij werken in {opsom(buurten[:-1] if len(buurten) > 8 else buurten)}. Ook voor een afspraak in uw buurt kunt u ons bellen op {_tl}.'; _wggroep = ''
    else:
        _wgtekst = f'Wij werken in {_heel}. Voor een afspraak in uw buurt kunt u ons bellen op {_tl}.'; _wggroep = ''
    _bijv = {'amsterdam': 'Amsterdamse', 'rotterdam': 'Rotterdamse', 'den-haag': 'Haagse', 'utrecht': 'Utrechtse', 'eindhoven': 'Eindhovense', 'groningen': 'Groningse', 'tilburg': 'Tilburgse', 'almere': 'Almeerse', 'breda': 'Bredase', 'nijmegen': 'Nijmeegse', 'haarlem': 'Haarlemse', 'enschede': 'Enschedese', 'amersfoort': 'Amersfoortse', 'zwolle': 'Zwolse', 'arnhem': 'Arnhemse'}.get(slug)
    _anderkop = f'Onze loodgieters in andere {_bijv} wijken' if _bijv else f'Onze loodgieters in andere wijken van {stadn}'
    return head(key, PB.titel(key, vol, tel), (lambda m: m + f' Bel {tel}.' if len(m) + len(tel) + 6 <= 160 else m)(f'Loodgieter nodig in {vol}? Ravenberg helpt bij lekkage, verstopping en cv-storingen. Dag en nacht, prijs vooraf.'),
                [srv, kruimel_schema(items), faq_schema(vr)], TEAMLCP) + kop('werkgebied') + '<main id="inhoud">' + pkop(items, f'Loodgieter in <span class="{lang}" style="display:block">{E(h1naam)}</span>', E(f(N.INTRO[1 + kz('intro', len(N.INTRO) - 1)])), foto, f'Loodgieter {vol}: monteur van Ravenberg met gereedschap bij de bus', f'Foto: loodgieter in {wn}', tel, team=True) + f'''
<section class="sectie sectie-wit"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">{E(_omgkop)}</h2></div>
<div class="tekst">{omg}</div>
</div></section>
<section class="sectie sectie-nacht" id="spoed"><div class="wrap twee">
<div class="kopblok">{label('Spoed', donker=True)}<h2 class="kap">{E(_spoedkop)}</h2><p>{E(kv(N.SPOED_TEKST, 'spoed'))}</p><p>{E(kv(N.SPOED_TEKST2, 'spoed2'))}</p>
<div class="knoppen"><a class="knop knop-oranje" href="#bellen">{TELSVG}Bel <span class="nr leeg">{tel}</span></a><a class="knop knop-lijn" href="{_dl('spoed')}">Meer over spoed</a></div></div>
<div><ul class="signalen">{''.join(f'<li>{E(x)}</li>' for x in spoed_lijst)}</ul><p class="spoed-slot">{E(kv(N.SPOED_SLOT, 'spoedslot'))}</p></div>
</div>{busfoto}</section>
<section class="sectie" id="diensten"><div class="wrap">
<div class="kopblok">{label("Diensten")}<h2 class="kap">{E(kv(N.DIENSTEN_KOP, 'dienstkop'))}</h2><p>Per dienst leest u wat er aan de hand kan zijn en wat we eraan doen.</p></div>
<div class="pkaarten pk-2">{dblok}</div>
</div></section>
<section class="sectie sectie-wit"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">{E(f('Veelvoorkomende loodgietersproblemen in {n}'))}</h2><p>{E(f(_lokintro))}</p></div>
<div class="tekst">{_lokblok}</div>
</div></section>
<section class="sectie" id="kosten"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">{E(f('Wat kost een loodgieter in {n}?'))}</h2><p>{E(kv(N.KOSTEN_INTRO, 'kostintro'))}</p></div>
<div><div class="prijsvak"><table class="prijs"><thead><tr><th scope="col">Onderdeel</th><th scope="col">Prijs excl. en incl. btw</th></tr></thead><tbody>{kosten}</tbody></table></div>
<p>{E(kv(N.KOSTEN_SLOT, 'kostslot'))}</p><p class="klein">Onder elk bedrag staat de prijs inclusief 21% btw. Alle tarieven staan op de <a href="kosten.html">tarievenpagina</a>.</p></div>
</div></section>
<section class="sectie sectie-wit" id="riool"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">{E(f('Van wie is het riool in {n}?'))}</h2><p>{E(kv(N.RIOOL_INTRO, 'rioolintro'))}</p></div>
<div><ol class="rioolstappen">{stappen}</ol><p>{riool_slot}</p></div>
</div></section>
{reviews_blok(kies_reviews([], 3, zlib.crc32(key.encode()) % 40), 'Wat klanten zeggen', wit=False)}
<section class="sectie sectie-wit" id="werkgebied"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">{E(f('Ons werkgebied in {n}'))}</h2></div>
<div class="tekst"><p>{_wgtekst}</p>{_wggroep}</div>
</div></section>
<section class="sectie"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">{E(_anderkop)}</h2></div>
<div><div class="chips">{andere}</div><p class="wijk-stad"><a href="{stadlink(slug)}">Loodgieter in {E(stadn)}{PIJL}</a></p></div>
</div></section>
<section class="sectie sectie-wit" id="vragen"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">{E(f('Veelgestelde vragen in {n}'))}</h2></div>
{vragen_html(vr)}
</div></section>
{slot(E(_slotkop), tel)}
</main>
''' + voet()

# ---------- dienst per stad (15 grootste steden) ----------
def dslink(dslug, sslug): return f'ds-{dslug}-{sslug}.html'
def dienststad(d, slug):
    x = DS[d['slug']]; p = PX[slug]; s = p['naam']; prov = p['prov']; g = p['gem']; wb = waterbedrijf(p)
    F = lambda t: t.format(s=s, g=g)
    # per stad een andere formulering: i = volgnummer van de stad, j = volgnummer van de dienst
    i = list(WIJKEN).index(slug); j = [o['slug'] for o in DSD].index(d['slug']); SO = list(SOORT)
    zin = lambda so: ([x['p'][so]] + P2[d['slug']][so])[(i + j + SO.index(so) * (1 + i // 3)) % 3]
    intro = [x['intro'], INTRO2[d['slug']]][(i + j) % 2]
    key = dslink(d['slug'], slug); h1 = F(x['h1'])
    items = [('Home', 'index.html'), ('Diensten', 'diensten.html'), (d['naam'], d['slug'] + '.html'), (s, key)]
    tel = nummer(p['net'])
    eigen = f'<p>{E(EIGEN[(d["slug"], slug)])}</p>' if (d['slug'], slug) in EIGEN else ''
    groepen = {}
    for w in WIJKEN[slug]: groepen.setdefault(w[1], []).append(w)
    eerste = lambda w: re.split(r'(?<=[.!?]) ', w[2])[0]   # alleen de eerste zin: die is zonder de rest te volgen
    rijen = ''.join(f'<h3>{SOORT[so][0]}</h3><p>{E(zin(so))}</p><ul>' + ''.join(f'<li><a href="{wijklink(slug, w[0])}">{E(w[0])}</a>: {E(eerste(w))}</li>' for w in ws) + '</ul>' for so, ws in groepen.items())
    vr = [(F(q), F(a)) for q, a in [x['vr'], VR2[d['slug']]][(i // 2 + j) % 2]]
    if slug == 'amsterdam': vr = [(q, a.replace('bij de gemeente Amsterdam', 'bij Waternet, dat in Amsterdam het riool beheert').replace('van de gemeente Amsterdam', 'van Waternet')) for q, a in vr]
    feiten = [('Telefoon', f'<span class="leeg">{tel}</span>'), ('Stad', f'<a href="{stadlink(slug)}">Loodgieter {s}</a>'), ('Riool onder de straat', 'Waternet' if slug == 'amsterdam' else 'Gemeente ' + E(g)), ('Dienst', f'<a href="{d["slug"]}.html">Alles over {d["naam"].lower()}</a>')]
    if wb: feiten.insert(3, ('Drinkwater', wb))
    fl = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in feiten)
    andere = ''.join(f'<a href="{dslink(o["slug"], slug)}">{F(DS[o["slug"]]["h1"])}</a>' for o in DSD if o['slug'] != d['slug'])
    steden = ''.join(f'<a href="{dslink(d["slug"], o)}">{DS[d["slug"]]["h1"].format(s=PX[o]["naam"], g="")}</a>' for o in WIJKEN if o != slug)
    bl = [b for b in BLOGS if b['dienst'] == d['slug']][:3] or [b for b in BLOGS if b['slug'] in ('hoofdkraan-vinden', 'waterschade-verzekering')]
    bll = ''.join(f'<li><a href="{bloglink(b["slug"])}">{E(b["titel"])}</a></li>' for b in bl)
    srv = {"@type": "Service", "@id": BASIS + key + '#dienst', "name": h1, "serviceType": d['naam'], "provider": {"@id": BASIS + "#bedrijf"}, "areaServed": {"@type": "City", "name": s}, "availableChannel": kanaal(tel), "url": BASIS + key}
    langste = max(len(w) for w in re.split(r'[ -]', h1)); lang = 'xl' if langste >= 12 or len(h1) > 24 else 'lang'
    return head(key, F(x['titel']) + ' | Ravenberg', F(x['meta']), [srv, kruimel_schema(items), faq_schema(vr)], fotosrc(d['foto'], True)) + kop('diensten') + '<main id="inhoud">' + pkop(items, f'<span class="{lang}">{h1}</span>', F(intro), d['foto'], d['alt'], f'Foto: {d["naam"].lower()}', tel) + f'''
<section class="sectie sectie-wit"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">{x["kop"]}</h2><p>{s} is niet overal hetzelfde gebouwd. De bouwperiode bepaalt wat er het vaakst misgaat.</p></div>
<div class="tekst">{eigen}{rijen}</div>
</div></section>
<section class="sectie"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Goed om te weten in {s}</h2><p>{E(p["zin"]) if p.get("zin") else ""}</p></div>
<dl class="tarief feit">{fl}</dl>
</div></section>
<section class="sectie sectie-wit"><div class="wrap twee"><div class="kopblok"><h2 class="kap">Zelf eerst kijken?</h2><p>Wat u zelf kunt doen staat bij <a href="{d["slug"]}.html">{d["naam"].lower()}</a>. Wat het kost leest u bij <a href="kosten.html">kosten</a>.</p></div><ul class="vraaglijst leeslijst">{bll}</ul></div></section>
<section class="sectie" id="vragen"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Vragen uit {s}</h2></div>
{vragen_html(vr)}
</div></section>
<section class="sectie sectie-wit"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Andere diensten in {s}</h2></div>
<div class="chips">{andere}</div>
</div></section>
<section class="sectie"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">{d["naam"]} in andere steden</h2></div>
<div class="chips">{steden}</div>
</div></section>
{slot(f'{h1}: direct iemand aan de lijn', tel)}
</main>
''' + voet()

# ---------- werkgebied ----------
def sorteer(naam):
    """Alfabetisch zoals in een plaatsnamenregister: 's-Gravenzande onder de G, 't Veld onder de V, zonder accenten."""
    import unicodedata
    n = re.sub(r"^('s-|'t )", '', naam)
    return unicodedata.normalize('NFD', n).encode('ascii', 'ignore').decode().lower()
def az_lijst(steden):
    out = []; letter = ''
    for st in sorted(steden, key=lambda x: sorteer(x[0])):
        l = sorteer(st[0])[0].upper()
        if l != letter: letter = l; out.append(f'<li class="az-letter" aria-hidden="true">{l}</li>')
        out.append(f'<li><a href="{stadlink(st[1])}">{st[0]}</a></li>')
    return '<ul class="az">' + ''.join(out) + '</ul>'

GROND = [('Veen', 'In het westen zakt de bodem elk jaar een beetje. Huizen staan op palen en blijven op hoogte, de tuin en de leidingen zakken mee. Bij de gevel breekt of knikt de afvoer. Dat zien we in <a href="loodgieter-gouda.html">Gouda</a>, <a href="loodgieter-woerden.html">Woerden</a>, grote delen van <a href="loodgieter-rotterdam.html">Rotterdam</a> en rond <a href="loodgieter-amsterdam.html">Amsterdam</a>.'),
         ('Zand', 'In Brabant, op de Veluwe, in Twente en in Drenthe ligt een riool stabiel. Daar zijn boomwortels de oorzaak van de meeste verstoppingen. Ze groeien door de kleinste opening naar binnen. Bekend uit <a href="loodgieter-breda.html">Breda</a>, <a href="loodgieter-tilburg.html">Tilburg</a>, <a href="loodgieter-apeldoorn.html">Apeldoorn</a>, <a href="loodgieter-enschede.html">Enschede</a> en <a href="loodgieter-assen.html">Assen</a>.'),
         ('Klei', 'Langs de rivieren en in de kustprovincies krimpt klei in een droge zomer en zwelt hij in een natte winter. Leidingen in de grond bewegen mee en verbindingen gaan wijken. Dat speelt in de Betuwe rond <a href="loodgieter-tiel.html">Tiel</a>, in <a href="loodgieter-leeuwarden.html">Leeuwarden</a>, <a href="loodgieter-groningen.html">Groningen</a>, <a href="loodgieter-middelburg.html">Middelburg</a> en <a href="loodgieter-lelystad.html">Lelystad</a>.'),
         ('Heuvels en löss', 'In Zuid-Limburg loopt regenwater bij een hoosbui snel naar het laagste punt. Putten en kelders krijgen dan in korte tijd veel water en modder te verwerken. In <a href="loodgieter-maastricht.html">Maastricht</a> en <a href="loodgieter-heerlen.html">Heerlen</a> letten we daarom extra op terugslagkleppen en op de afvoer rond het huis.')]

def werkgebied():
    items = [('Home', 'index.html'), ('Werkgebied', 'werkgebied.html')]
    aantal = f'{len(STEDEN):,}'.replace(',', '.')
    rijen = ''.join(f'<a class="provrij" data-p="{pslug(p)}" href="{provlink(p)}"><b>Loodgieter {p}</b>{PIJL}</a>' for p in PROVINCIES)
    groot = ''.join(f'<a href="{stadlink(x)}">Loodgieter {S[x][0]}</a>' for x in sorted(WIJKEN, key=lambda x: STEDEN.index(S[x])))
    grond = ''.join(f'<article class="pkaart"><h3>{t}</h3><p>{z}</p></article>' for t, z in GROND)
    return head('werkgebied.html', 'Werkgebied: loodgieter in uw provincie en plaats | Ravenberg', 'Ravenberg Loodgieters werkt in alle twaalf provincies. Kies uw provincie of plaats en zie waar we komen.',
                [kruimel_schema(items)], fotosrc('klus-riool', True)) + kop('werkgebied') + '<main id="inhoud">' + pkop(items, 'Werkgebied', 'Onze loodgieters werken in het hele land, dag en nacht. Zoek uw plaats of kies uw provincie.', 'klus-riool', 'Loodgieter van Ravenberg inspecteert een riool met een camera via de put', 'Foto: loodgieter onderweg',
                lijst=[('12', 'Provincies'), ('1987', 'Loodgieter sinds 1987'), ('24/7', 'Dag en nacht'), ('Vooraf', 'U hoort eerst de prijs')]) + f'''
<section class="sectie sectie-wit" id="kaart"><div class="wrap gebiedkaart">
<div class="kopblok">{label('Werkgebied', 'speld')}<h2 class="kap">Zoek uw plaats</h2><p>Typ uw plaats of de vier cijfers van uw postcode. U komt dan op de pagina van uw plaats.</p>
<form class="zoeker" role="search" data-zoeker data-u="werkgebied.html"><label class="vh" for="plaats">Uw plaats of postcode</label><input id="plaats" list="plaatsen" placeholder="Plaats of postcode, bijv. Utrecht" autocomplete="address-level2"><button type="submit">Zoek</button><datalist id="plaatsen"></datalist></form>
{nlkaart()}
<p class="klein">Elke stip is een gebied waar we komen. Oranje zijn de grote steden.</p></div>
<div class="provrijen"><h3 class="tussen">Of kies uw provincie</h3>{rijen}</div>
</div></section>
<section class="sectie"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Grote steden</h2><p>In deze steden kennen we ook de stadsdelen, met de leidingen en de bouwperiode van elke buurt.</p></div>
<div class="chips">{groot}</div>
</div></section>
<section class="sectie sectie-wit"><div class="wrap">
<div class="kopblok"><h2 class="kap">De grond onder uw huis</h2><p>Nederland heeft vier soorten ondergrond. Elke soort geeft zijn eigen problemen met riool en leidingen.</p></div>
<div class="pkaarten pk2">{grond}</div>
</div></section>
{slot()}
</main>
''' + voet()

# ---------- provincie ----------
def provincie(pv):
    p = pv['naam']
    items = [('Home', 'index.html'), ('Werkgebied', 'werkgebied.html'), (p, provlink(p))]
    met = {s[0]: s for s in STEDEN if s[2] == p}
    hier = [x for x in STEDEN if x[2] == p]   # grootste eerst
    ntop = 12 if len(hier) >= 40 else 0
    top = ''.join(f'<a href="{stadlink(x[1])}">Loodgieter {x[0]}</a>' for x in hier[:ntop])
    ken = ''.join(f'<h3>{E(k)}</h3><p>{E(v)}</p>' for k, v in pv['kenmerken'])
    vr = [(f'In welke plaatsen in {p} werken jullie?', f'In de hele provincie. Veel gevraagd zijn {", ".join(pv["plaatsen"][:5])} en {pv["plaatsen"][5]}, maar we komen ook in de dorpen daartussen.'),
          (f'Wie levert het drinkwater in {p}?', pv['kenmerken'][-1][1] + ' Voor een storing in de levering belt u het waterbedrijf. Voor alles achter de watermeter belt u ons.')]
    srv = {"@type": "Service", "@id": BASIS + provlink(p) + '#dienst', "name": f"Loodgieter {p}", "serviceType": "Loodgieter", "provider": {"@id": BASIS + "#bedrijf"},
           "areaServed": {"@type": "AdministrativeArea", "name": p}, "url": BASIS + provlink(p)}
    geen = '' if met else '<p class="klein">De pagina’s per plaats in deze provincie volgen.</p>'
    return head(provlink(p), f'Loodgieter {p}: dag en nacht bij u in de buurt | Ravenberg', f'Loodgieter nodig in {p}? Ravenberg helpt bij lekkage, verstopping, riolering en cv-ketel. Dag en nacht bereikbaar, u hoort vooraf de prijs.',
                [kruimel_schema(items), srv, faq_schema(vr)], TEAMLCP) + kop('werkgebied') + '<main id="inhoud">' + pkop(items, f'Loodgieter {p}', pv['intro'], 'team2', f'Loodgieter aan het werk in {p}', f'Foto: loodgieter in {p}', team=True,
                lijst=[('24/7', 'Dag en nacht bereikbaar'), ('Vooraf', 'U hoort eerst de prijs'), ('1987', 'Loodgieter sinds 1987'), ('Garantie', 'Op ons werk')]) + f'''
<section class="sectie sectie-wit"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Wat we in {p} tegenkomen</h2><p>Elke streek heeft zijn eigen bodem en zijn eigen soort huizen. Dat bepaalt welke problemen we het vaakst oplossen.</p></div>
<div class="tekst">{ken}</div>
</div></section>
<section class="sectie" id="plaatsenlijst"><div class="wrap">
<div class="kopblok"><h2 class="kap">Plaatsen in {p}</h2><p>Zoek uw plaats of kies hem uit de lijst.</p></div>
<form class="zoeker" role="search" data-zoeker data-u="werkgebied.html"><label class="vh" for="plaats">Uw plaats of postcode</label><input id="plaats" list="plaatsen" placeholder="Plaats of postcode" autocomplete="address-level2"><button type="submit">Zoek</button><datalist id="plaatsen"></datalist></form>
{f'<h3 class="tussen">Veelgezochte plaatsen</h3><div class="chips">{top}</div>' if top else ''}
<h3 class="tussen">Alle plaatsen op alfabet</h3>
<div class="az-vak">{az_lijst(hier)}</div>{geen}
</div></section>
<section class="sectie sectie-wit" id="vragen"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Vragen over {p}</h2><p>Meer weten? Kijk bij <a href="vragen.html">alle vragen</a> of bij <a href="kosten.html">kosten</a>.</p></div>
{vragen_html(vr)}
</div></section>
{slot(f'Loodgieter nodig in {p}?')}
</main>
''' + voet()

# ---------- kosten ----------
def tarieven():
    items = [('Home', 'index.html'), ('Kosten', 'kosten.html')]
    vr = [('Waarom noemen jullie de prijs vooraf?', 'Omdat niemand van verrassingen houdt. De loodgieter bekijkt eerst het probleem en zegt dan wat het kost. Pas als u akkoord bent, beginnen we.'),
          ('Hoe kan ik betalen?', 'Direct na het werk: met pin, per overboeking, met een Tikkie of contant.'),
          ('Wat als het meer werk is dan gedacht?', 'Dan overleggen we eerst met u voordat we verder gaan. U betaalt nooit voor werk waar u niet mee akkoord bent.'),
          ('Is een loodgieter in het weekend duurder?', 'Ja. In het weekend geldt een toeslag vanaf € 125, in de avond vanaf € 75 en bij spoed vanaf € 75, alles exclusief btw. Kan de klus wachten tot de volgende werkdag, dan zeggen we dat erbij. De keuze is aan u.'),
          ('Krijg ik een vaste prijs?', 'Bij grotere klussen, zoals een cv-ketel vervangen of een stuk riolering vernieuwen, krijgt u vooraf een vaste prijs. Kleine reparaties rekenen we op basis van tijd en materiaal.')]
    opbouw = ''.join(f'<h3>{E(k)}</h3><p>{E(v)}</p>' for k, v in KOSTEN_OPBOUW)
    wie = ''.join(f'<h3>{E(k)}</h3><p>{E(v)}</p>' for k, v in KOSTEN_WIE)
    tips = ''.join(f'<li>{E(x)}</li>' for x in KOSTEN_TIPS)
    return head('kosten.html', 'Wat kost een loodgieter? Kosten en tarieven | Ravenberg', 'Wat kost een loodgieter? Bekijk de tarieven van Ravenberg, waar de prijs van afhangt en wie de rekening betaalt: u, de verhuurder, de VvE of de verzekering.',
                [kruimel_schema(items), faq_schema(vr)], fotosrc('klus-ketelmeting', True)) + kop('kosten') + '<main id="inhoud">' + pkop(items, 'Wat kost een loodgieter?', 'U hoort de prijs altijd voordat we beginnen. Hier leest u hoe die prijs is opgebouwd, wie de rekening betaalt en hoe u onnodige kosten voorkomt.', 'klus-ketelmeting', 'Loodgieter van Ravenberg meet een cv-ketel door', 'Foto: monteur aan het werk') + f'''
<section class="sectie sectie-wit" id="tarieven"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Onze tarieven</h2><p>De voorrijkosten zijn een vast bedrag, de overige bedragen zijn vanaf-prijzen. Alles is exclusief btw, met het bedrag inclusief 21% btw eronder. De prijs voor uw klus hoort u voordat we beginnen.</p></div>
<div><dl class="tarief">
<div><dt>Voorrijkosten</dt><dd>€ 45<small class="incl">€ 54,45 incl. btw</small></dd></div>
<div><dt>Starttarief</dt><dd>vanaf € 149<small class="incl">€ 180,29 incl. btw</small></dd></div>
<div><dt>Ontstoppen</dt><dd>vanaf € 139<small class="incl">€ 168,19 incl. btw</small></dd></div>
<div><dt>Lekdetectie</dt><dd>vanaf € 389<small class="incl">€ 470,69 incl. btw</small></dd></div>
<div><dt>Onderhoud cv-ketel</dt><dd>vanaf € 115<small class="incl">€ 139,15 incl. btw</small></dd></div>
<div><dt>Toeslag avond</dt><dd>vanaf € 75<small class="incl">€ 90,75 incl. btw</small></dd></div>
<div><dt>Toeslag weekend</dt><dd>vanaf € 125<small class="incl">€ 151,25 incl. btw</small></dd></div>
<div><dt>Toeslag spoed</dt><dd>vanaf € 75<small class="incl">€ 90,75 incl. btw</small></dd></div>
</dl></div>
</div></section>
<section class="sectie"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Waar de prijs uit bestaat</h2><p>Zo is een rekening van de loodgieter opgebouwd.</p></div>
<div class="tekst">{opbouw}</div>
</div></section>
<section class="sectie sectie-wit"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Wie betaalt de loodgieter?</h2><p>Dat hangt af van uw woning en van waar het probleem zit.</p></div>
<div class="tekst">{wie}</div>
</div></section>
<section class="sectie"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Zo voorkomt u onnodige kosten</h2></div>
<div class="tekst"><ul>{tips}</ul></div>
</div></section>
<section class="sectie sectie-wit" id="vragen"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Vragen over de prijs</h2><p>Meer vragen? Kijk bij <a href="vragen.html">alle vragen</a>.</p></div>
{vragen_html(vr)}
</div></section>
<section class="sectie"><div class="wrap"><div class="kopblok"><h2 class="kap">Onze diensten</h2></div><div class="groepen">{groepen_html()}</div></div></section>
{slot()}
</main>
''' + voet()

# ---------- diensten (overzicht) ----------
def diensten_overzicht():
    items = [('Home', 'index.html'), ('Diensten', 'diensten.html')]
    return head('diensten.html', 'Loodgieter diensten: van lekkage tot riolering | Ravenberg', 'Alle diensten van Ravenberg Loodgieters: lekkage, verstopping, riolering, cv-ketel, kranen en sanitair, lekdetectie en spoed. Dag en nacht bereikbaar.',
                [kruimel_schema(items)], fotosrc('klus-wastafel', True)) + kop('diensten') + '<main id="inhoud">' + pkop(items, 'Diensten', 'Van een druppelende kraan tot een verstopt riool. Kies uw probleem. Op elke pagina leest u hoe u het herkent, wat u zelf alvast kunt doen en hoe wij het oplossen.', 'klus-wastafel', 'Loodgieter van Ravenberg sluit de afvoer van een wastafel aan', 'Foto: loodgieter aan het werk') + f'''
<section class="sectie sectie-wit"><div class="wrap">
<div class="kopblok"><h2 class="kap">Wat we oplossen</h2><p>Weet u niet zeker wat er aan de hand is? Bel ons, dan denken we mee.</p></div>
{''.join(f'<div class="dgroep"><h3><span class="icoon">{IC[i]}</span>{t}</h3><p>{z}</p><div class="kaarten">' + ''.join(dienstkaart(D[x]) for x in sl) + '</div></div>' for i, t, z, sl in GROEPEN)}
</div></section>
<section class="sectie"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Goed om te weten</h2></div>
<div class="tekst"><h3>U hoort vooraf de prijs</h3><p>Bij elke dienst geldt hetzelfde: eerst kijken, dan de prijs, dan pas beginnen. Hoe die prijs is opgebouwd, leest u bij <a href="kosten.html">kosten en tarieven</a>.</p>
<h3>Bij u in de buurt</h3><p>We werken in alle provincies. Bekijk ons <a href="werkgebied.html">werkgebied</a>.</p>
<h3>Wie er bij u komt</h3><p>Een loodgieter van Ravenberg, met een bus vol gereedschap en onderdelen. Lees meer <a href="over-ons.html">over ons</a>.</p>
<h3>Eerst zelf iets proberen?</h3><p>Bij <a href="vragen.html">veelgestelde vragen</a> staat wat u zelf kunt doen en wanneer u beter kunt bellen.</p></div>
</div></section>
{slot()}
</main>
''' + voet()

# ---------- vragen ----------
def vragen():
    items = [('Home', 'index.html'), ('Vragen', 'vragen.html')]
    per = ''.join(f'<div class="prov"><h3><a href="{d["slug"]}.html">{d["naam"]}</a></h3><ul class="vraaglijst">' + ''.join(f'<li><a href="{d["slug"]}.html#vragen">{E(q)}</a></li>' for q, _ in d['vragen'][:3]) + '</ul></div>' for d in DIENSTEN)
    return head('vragen.html', 'Veelgestelde vragen over loodgieterswerk | Ravenberg', 'Veelgestelde vragen: waar zit de hoofdkraan, wie betaalt de loodgieter, wanneer belt u de gemeente en wat kunt u zelf doen bij een lekkage?',
                [kruimel_schema(items), faq_schema(ALGEMENE_VRAGEN)], fotosrc('klus-sifon', True)) + kop('vragen') + '<main id="inhoud">' + pkop(items, 'Veelgestelde vragen', 'De vragen die we het vaakst aan de telefoon krijgen, met een duidelijk antwoord. Staat uw vraag er niet bij? Bel ons gerust.', 'klus-sifon', 'Loodgieter van Ravenberg maakt de sifon onder een gootsteen los', 'Foto: loodgieter aan het werk') + f'''
<section class="sectie sectie-wit"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Algemene vragen</h2><p>Over de hoofdkraan, huur, de gemeente en wat u zelf mag doen. Uitgebreide uitleg staat in het <a href="blog.html">blog</a>.</p></div>
{vragen_html(ALGEMENE_VRAGEN)}
</div></section>
<section class="sectie"><div class="wrap">
<div class="kopblok"><h2 class="kap">Vragen per onderwerp</h2><p>Kies een vraag. U komt dan bij het antwoord op de pagina van die dienst.</p></div>
<div class="gebied">{per}<div class="prov"><h3><a href="kosten.html">Kosten</a></h3><ul class="vraaglijst"><li><a href="kosten.html#vragen">Waarom noemen jullie de prijs vooraf?</a></li><li><a href="kosten.html#vragen">Is een loodgieter in het weekend duurder?</a></li><li><a href="kosten.html#vragen">Krijg ik een vaste prijs?</a></li><li><a href="kosten.html">Wie betaalt de loodgieter?</a></li></ul></div></div>
</div></section>
{slot('Staat uw vraag er niet bij?')}
</main>
''' + voet()

# ---------- over ons ----------
def over():
    items = [('Home', 'index.html'), ('Over ons', 'over-ons.html')]
    return head('over-ons.html', 'Over Ravenberg Loodgieters: sinds 1987 | Ravenberg', 'Ravenberg Loodgieters bestaat sinds 1987 en werkt door heel Nederland. Dag en nacht bereikbaar en eerlijk over de prijs.',
                [kruimel_schema(items), {"@type": "AboutPage", "url": BASIS + "over-ons.html", "about": {"@id": BASIS + "#bedrijf"}}], ('media/team2-1400.webp', 'media/team2-640.webp 640w, media/team2-740.webp 740w, media/team2-1000.webp 1000w, media/team2-1400.webp 1400w', '(min-width:1040px) 45vw, 100vw')) + kop('over') + '<main id="inhoud">' + pkop(items, 'Over ons', 'Sinds 1987 uw loodgieter, voor particulieren en bedrijven. We leggen uit wat er aan de hand is en doen alleen het werk dat nodig is.', 'team2', 'Het team van Ravenberg Loodgieters', 'Hier komt uw eigen teamfoto') + f'''
<section class="sectie sectie-wit"><div class="wrap twee">
<div class="kopblok"><h2 class="kap">Wie we zijn</h2></div>
<div class="tekst">
<p>Ravenberg Loodgieters bestaat sinds 1987. We werken voor particulieren en voor bedrijven, door heel Nederland. Elke dag helpen we mensen met een lekkage, een verstopte afvoer, een kapotte waterleiding of sanitair dat vervangen moet worden. Ook het aanleggen en onderhouden van installaties hoort bij ons werk.</p>
<p>In bijna veertig jaar is het vak veranderd. Loden leidingen werden kunststof en de geiser maakte plaats voor de cv-ketel. Wat we in die tijd hebben geleerd, nemen we mee naar elke klus, of het nu om een druppelende kraan gaat of om een heel leidingnet.</p>
<h3>U weet waar u aan toe bent</h3>
<p>Een probleem met water komt bijna altijd onverwacht. Dan wilt u iemand die snel komt en duidelijk is. We kijken eerst wat er aan de hand is en leggen uit wat we zien. Daarna hoort u wat er moet gebeuren en wat het kost. We doen alleen het werk dat nodig is. Is een kleine reparatie genoeg, dan zeggen we dat.</p>
<h3>Dag en nacht bereikbaar</h3>
<p>Een leiding springt ook om drie uur 's nachts of op zondag. Daarom kunt u ons 24 uur per dag bellen, zeven dagen per week, ook bij spoed. Hebt u geen haast en zoekt u een loodgieter voor gepland onderhoud, dan maken we een afspraak op een moment dat u past.</p>
<h3>Waar u op kunt rekenen</h3>
<ul><li>Dag en nacht bereikbaar, ook in het weekend en op feestdagen</li><li>U hoort de prijs voordat we beginnen</li><li>Eerlijk advies, geen onnodig werk</li><li>Netjes werken en de ruimte schoon achterlaten</li><li>Tot zes maanden garantie op het werk, afhankelijk van de klus</li></ul>
</div>
</div></section>
<section class="sectie" id="team"><div class="wrap">
<div class="kopblok">{label('Ons team')}<h2 class="kap">De loodgieters van Ravenberg</h2><p>Drie van de mensen die bij u aan de deur kunnen staan.</p></div>
{leden_html()}
</div></section>
<section class="sectie sectie-wit"><div class="wrap">
<div class="kopblok"><h2 class="kap">Zo werken we</h2><p>Dat doen we bij elke klus hetzelfde, overdag en 's nachts.</p></div>
{werkwijze_html()}
</div></section>
{reviews_blok(REVIEWS, 'Alle reviews', alle=True)}
<section class="sectie sectie-wit"><div class="wrap"><div class="kopblok"><h2 class="kap">Onze diensten</h2></div><div class="groepen">{groepen_html()}</div></div></section>
{slot()}
</main>
''' + voet()

# ---------- contact ----------
def contact():
    items = [('Home', 'index.html'), ('Contact', 'contact.html')]
    opt = ''.join(f'<option>{d["naam"]}</option>' for d in DIENSTEN)
    return head('contact.html', 'Contact en offerte aanvragen | Ravenberg Loodgieters', 'Neem contact op met Ravenberg Loodgieters of vraag een offerte aan. Bij spoed belt u dag en nacht. Voor gepland werk krijgt u binnen een werkdag een prijs.',
                [kruimel_schema(items), {"@type": "ContactPage", "url": BASIS + "contact.html", "about": {"@id": BASIS + "#bedrijf"}}]) + kop('contact') + f'''<main id="inhoud">
<section class="pkop"><div class="wrap pkop-in"><div>{kruimel(items)}<h1 class="kap">Contact en offerte</h1><p class="hero-zin">Spoed? Bel ons, dag en nacht. Voor gepland werk vult u het formulier in, dan ontvangt u binnen een werkdag een prijs.</p>
<div class="knoppen"><a class="knop knop-oranje" href="#bellen">{TELSVG}Bel <span class="nr leeg">{TEL}</span></a></div></div></div></section>
<section class="sectie"><div class="wrap twee-r">
<div>
<h2 class="kap" id="offertekop" style="font-size:clamp(24px,5vw,32px);color:var(--inkt)">Offerte aanvragen</h2>
<p id="offerteplaats" style="margin:8px 0 18px" hidden></p>
<div class="tlvak"><iframe class="tlform" title="Offerte aanvragen bij Ravenberg Loodgieters" src="https://meeting.teamleader.eu/embed/form/growleads-bv/loodgieters-ravenberg/" loading="lazy" frameborder="0"></iframe></div>
<p class="klein">Lukt het formulier niet? Bel ons, dan noteren we uw aanvraag aan de telefoon.</p>
</div>
<aside><dl class="contactlijst">
<div><dt>Spoed, 24/7</dt><dd><a href="#bellen"><span class="nr leeg">{TEL}</span></a></dd></div>
</dl></aside>
</div></section>
{slot()}
</main>
<script>(function(){{var s=new URLSearchParams(location.search).get('plaats');if(!s||!/^[a-z0-9-]{{1,60}}$/.test(s))return;
fetch('{ROOT}plaatsnummers.json').then(function(r){{return r.json()}}).then(function(d){{var p=d[s];if(!p)return;var n=p[0],t=p[1];
document.getElementById('offertekop').textContent='Offerte aanvragen in '+n;
var z=document.getElementById('offerteplaats');z.textContent='U vraagt een offerte aan voor loodgieterswerk in '+n+'. Liever bellen? Het nummer voor '+n+' is '+t+'.';z.hidden=false;
document.querySelectorAll('.nr').forEach(function(e){{e.textContent=t}});
document.querySelectorAll('a[href^="tel:"]').forEach(function(a){{a.href='tel:+31'+t.replace(/\\s/g,'').slice(1)}});}}).catch(function(){{}})}})();</script>
''' + voet()

# ---------- tekstpagina's: privacy, voorwaarden, alle pagina's ----------
def tkop(items, h1, zin):
    return f'''<section class="pkop pkop-tekst"><div class="wrap">{kruimel(items)}<h1 class="kap">{h1}</h1><p class="hero-zin">{zin}</p><div style="height:44px"></div></div></section>
'''

def privacy():
    items = [('Home', 'index.html'), ('Privacy', 'privacy.html')]
    L = lambda s: f'<span class="leeg">{s}</span>'
    return head('privacy.html', 'Privacyverklaring | Ravenberg Loodgieters', 'Welke gegevens Ravenberg Loodgieters van u bewaart, waarvoor we ze gebruiken, hoe lang we ze houden en wat uw rechten zijn.',
                [kruimel_schema(items)]) + kop('privacy') + '<main id="inhoud">' + tkop(items, 'Privacy', 'We vragen alleen wat we nodig hebben om u te helpen. Hier leest u wat we bewaren, waarom en hoe lang.') + f'''
<section class="sectie sectie-wit"><div class="wrap">
<article class="tekst artikel">
<p class="klein">Privacyverklaring van Ravenberg Loodgieters · laatst gewijzigd op 7 december 2026</p>
<h2>Wie we zijn</h2>
<p>Ravenberg Loodgieters is verantwoordelijk voor de gegevens die u met ons deelt. Vragen over uw gegevens stelt u via het <a href="contact.html">contactformulier</a> of u belt <span class="nr leeg">{TEL}</span>.</p>
<h2>Welke gegevens we bewaren</h2>
<ul><li>Uw naam, telefoonnummer en e-mailadres</li><li>Het adres waar het werk is</li><li>Wat er aan de hand is, in uw eigen woorden, en foto's die u meestuurt</li><li>Bij een opdracht: de offerte, de factuur en wat we hebben gedaan</li></ul>
<p>U geeft deze gegevens zelf aan ons, aan de telefoon of via het <a href="contact.html">formulier op de contactpagina</a>. We vragen geen gegevens die we niet nodig hebben.</p>
<h2>Waarvoor we ze gebruiken</h2>
<ul><li>Om u terug te bellen en een afspraak te maken</li><li>Om het werk uit te voeren en u een offerte en factuur te sturen</li><li>Om later terug te kunnen vinden wat we bij u hebben gedaan, bijvoorbeeld bij een vraag over garantie</li><li>Om te voldoen aan de wet: de Belastingdienst wil dat we onze administratie bewaren</li></ul>
<p>We sturen u geen reclame en we verkopen uw gegevens niet.</p>
<h2>Hoe lang we ze bewaren</h2>
<ul><li>Een aanvraag waar geen opdracht uit komt: maximaal één jaar</li><li>Offertes, facturen en werkbonnen: zeven jaar. Dat is de wettelijke bewaartermijn voor de administratie.</li></ul>
<h2>Met wie we ze delen</h2>
<p>Alleen met bedrijven die we nodig hebben om ons werk te doen: Teamleader, het systeem waarin we aanvragen en afspraken bijhouden en dat ook het formulier op de contactpagina levert, onze boekhouder en het bedrijf dat deze website host. Met elk van hen is afgesproken dat ze uw gegevens alleen voor ons gebruiken. Moet een ander iets weten om u te helpen, zoals uw verzekeraar of de VvE, dan vragen we dat eerst aan u.</p>
<h2>Cookies</h2>
<p>Deze website plaatst geen cookies om u te volgen en toont geen advertenties. We houden niet bij wie u bent of welke andere websites u bezoekt. Het formulier op de contactpagina komt van Teamleader. Voor de werking daarvan kan Teamleader eigen cookies gebruiken.</p>
<h2>Uw rechten</h2>
<p>U mag ons vragen welke gegevens we van u hebben. U mag ze laten verbeteren of laten verwijderen, en u mag bezwaar maken tegen het gebruik ervan. Stuur een bericht via het <a href="contact.html">contactformulier</a>. U krijgt binnen een maand antwoord. Gegevens die we van de wet moeten bewaren, zoals facturen, kunnen we niet eerder verwijderen.</p>
<p>Bent u het niet eens met hoe we met uw gegevens omgaan? Laat het ons weten, dan zoeken we een oplossing. U kunt ook een klacht indienen bij de Autoriteit Persoonsgegevens.</p>
<h2>Beveiliging</h2>
<p>De website werkt met een beveiligde verbinding. Alleen medewerkers die uw gegevens nodig hebben voor hun werk kunnen erbij.</p>
</article>
</div></section>
{slot('Liever even bellen?', tekst='We zijn dag en nacht bereikbaar.', knop='')}
</main>
''' + voet()

def voorwaarden():
    items = [('Home', 'index.html'), ('Voorwaarden', 'voorwaarden.html')]
    L = lambda s: f'<span class="leeg">{s}</span>'
    return head('voorwaarden.html', 'Voorwaarden en werkwijze | Ravenberg Loodgieters', 'Zo werkt Ravenberg Loodgieters: de prijs vooraf, wat er gebeurt bij meerwerk, hoe u betaalt, garantie op het werk en wat u doet bij een klacht.',
                [kruimel_schema(items)]) + kop('voorwaarden') + '<main id="inhoud">' + tkop(items, 'Voorwaarden', 'De afspraken die bij elke klus gelden, in gewone taal. Zo weet u vooraf waar u aan toe bent.') + f'''
<section class="sectie sectie-wit"><div class="wrap">
<article class="tekst artikel">
<h2>De prijs hoort u vooraf</h2>
<p>Aan de telefoon vertellen we wat een bezoek kost. Ter plaatse kijkt de loodgieter eerst wat er aan de hand is en noemt dan de prijs voor de reparatie. Pas als u akkoord bent, beginnen we. Hoe een prijs is opgebouwd leest u bij <a href="kosten.html">kosten</a>.</p>
<h2>Meerwerk</h2>
<p>Soms blijkt tijdens het werk dat er meer aan de hand is, bijvoorbeeld een tweede lek achter de wand. Dan stoppen we en overleggen we met u. U hoort wat het extra kost en u beslist of we doorgaan.</p>
<h2>Betalen</h2>
<p>U betaalt direct na het werk. Dat kan met pin, per overboeking, met een Tikkie of contant. Alle genoemde tarieven zijn vanaf-prijzen en exclusief btw.</p>
<h2>Garantie</h2>
<p>U krijgt tot zes maanden garantie op het werk dat we uitvoeren. De precieze termijn hangt af van het soort werk en hoort u vooraf. Op onderdelen geldt daarnaast de garantie van de fabrikant. Gaat er binnen die tijd iets mis met ons werk, dan komen we terug en lossen we het op.</p>
<h2>Een afspraak verzetten of afzeggen</h2>
<p>Afzeggen kan kosteloos zolang de monteur nog niet onderweg is. Is de monteur al onderweg, dan betaalt u de voorrijkosten van € 45.</p>
<h2>Huurwoning, VvE of verzekering</h2>
<p>De opdrachtgever is degene die ons belt, tenzij we iets anders afspreken. Huurt u, dan is uw verhuurder vaak verantwoordelijk voor de reparatie: bel die eerst. Meer daarover staat bij <a href="vragen.html">veelgestelde vragen</a> en in het blog over <a href="{bloglink('waterschade-verzekering')}">waterschade en de verzekering</a>.</p>
<h2>Niet tevreden?</h2>
<p>Bel ons of stuur een bericht via de <a href="contact.html">contactpagina</a>. We nemen contact met u op en komen zo nodig opnieuw kijken.</p>
<h2>Voor elke opdracht</h2>
<p>De afspraken op deze pagina gelden voor elke opdracht die u ons geeft, tenzij we vooraf samen iets anders afspreken.</p>
</article>
</div></section>
{slot('Vragen over een offerte of factuur?')}
</main>
''' + voet()

def vacatures():
    items = [('Home', 'index.html'), ('Vacatures', 'vacatures.html')]
    return head('vacatures.html', 'Vacatures: werken als loodgieter | Ravenberg Loodgieters', 'Werken bij Ravenberg Loodgieters? We zoeken loodgieters en monteurs die zelfstandig werken en goed met klanten omgaan. Bel of stuur een bericht.',
                [kruimel_schema(items)]) + kop('vacatures') + '<main id="inhoud">' + tkop(items, 'Vacatures', 'We zoeken vakmensen die zelfstandig een lek opsporen, een riool ontstoppen of een ketel repareren, en die dat netjes uitleggen aan de klant.') + f'''
<section class="sectie sectie-wit"><div class="wrap">
<article class="tekst artikel">
<h2>Wie we zoeken</h2>
<ul><li>Loodgieters met ervaring in lekkages, sanitair en leidingwerk</li><li>Rioolspecialisten en ontstoppers</li><li>Cv-monteurs voor onderhoud, storingen en installatie</li><li>Leerling-monteurs die het vak willen leren</li></ul>
<h2>Wat het werk inhoudt</h2>
<p>U rijdt met een eigen bus naar klanten in uw regio. Elke dag is anders: de ene keer een verstopte keukenafvoer, de volgende keer een lek dat u met meetapparatuur opspoort. U zegt de klant vooraf wat het kost en laat de werkplek netjes achter. Dat staat ook in onze <a href="voorwaarden.html">voorwaarden</a> en bij <a href="over-ons.html">over ons</a>.</p>
<h2>Wat u meebrengt</h2>
<ul><li>U werkt zelfstandig en denkt in oplossingen</li><li>U legt in gewone woorden uit wat er aan de hand is</li><li>U heeft rijbewijs B</li><li>Voor werk aan gastoestellen: de papieren die daarvoor nodig zijn</li></ul>
<h2>Reageren</h2>
<p>Bel ons of laat een bericht achter via de <a href="contact.html">contactpagina</a>. Vertel kort wat u doet en in welke regio u wilt werken. Dan bellen we u terug.</p>
</article>
</div></section>
{slot('Liever eerst even bellen?', tekst='Bel ons, of laat een bericht achter via de contactpagina. Dan bellen we u terug.', knop='Bericht sturen')}
</main>
''' + voet()

def overzicht():
    items = [('Home', 'index.html'), ('Sitemap', 'overzicht.html')]
    a = lambda u, t: f'<li><a href="{u}">{t}</a></li>'
    alg = a('index.html', 'Home') + a('diensten.html', 'Diensten') + a('werkgebied.html', 'Werkgebied') + a('kosten.html', 'Kosten en tarieven') + a('vragen.html', 'Veelgestelde vragen') + a('blog.html', 'Blog') + a('over-ons.html', 'Over ons') + a('vacatures.html', 'Vacatures') + a('contact.html', 'Contact en offerte') + a('privacy.html', 'Privacy') + a('voorwaarden.html', 'Voorwaarden')
    dn = ''.join(f'<li><a href="{d["slug"]}.html">{d["naam"]}</a>' + ('<ul class="sub">' + ''.join(a(dslink(d['slug'], s), PX[s]['naam']) for s in WIJKEN) + '</ul>' if d['slug'] in DS else '') + '</li>' for d in DIENSTEN)
    bl = ''.join(a(bloglink(b['slug']), E(b['titel'])) for b in BLOGS)
    def plaats(s):
        w = ''
        if s[1] in WIJKEN: w = '<ul class="sub">' + ''.join(a(wijklink(s[1], x[0]), x[0]) for x in WIJKEN[s[1]]) + '</ul>'
        return f'<li><a href="{stadlink(s[1])}">{s[0]}</a>{w}</li>'
    def provblok(p):
        hier = sorted([x for x in STEDEN if x[2] == p], key=lambda x: sorteer(x[0]))
        return (f'<details class="prov"><summary><h3>{p}</h3></summary><ul class="vraaglijst kolommen"><li><a href="{provlink(p)}"><b>Loodgieter {p}</b></a></li>'
                + ''.join(plaats(x) for x in hier) + '</ul></details>')
    pr = ''.join(provblok(p) for p in PROVINCIES)
    return head('overzicht.html', 'Sitemap | Ravenberg Loodgieters', 'Sitemap van Ravenberg Loodgieters: diensten, kosten, blog en alle provincies, plaatsen en wijken waar we werken.',
                [kruimel_schema(items)]) + kop('overzicht') + '<main id="inhoud">' + tkop(items, 'Sitemap', 'Alles op een rij: de diensten, het blog en elke provincie, plaats en wijk waar we werken.') + f'''
<section class="sectie sectie-wit"><div class="wrap">
<div class="gebied g2"><div class="prov"><h2 class="vh">Algemeen en diensten</h2><h3>Algemeen</h3><ul class="vraaglijst">{alg}</ul></div><div class="prov"><h3><a href="diensten.html">Diensten</a></h3><ul class="vraaglijst">{dn}</ul></div></div>
</div></section>
<section class="sectie"><div class="wrap">
<div class="kopblok"><h2 class="kap">Blog</h2></div>
<div class="prov"><ul class="vraaglijst kolommen">{bl}</ul></div>
</div></section>
<section class="sectie sectie-wit"><div class="wrap">
<div class="kopblok"><h2 class="kap">Werkgebied</h2><p>Klik een provincie open voor alle plaatsen. Bij de grootste steden staan de stadsdelen eronder.</p></div>
{pr}
</div></section>
{slot()}
</main>
''' + voet()

schrijf('index.html', home())
schrijf('diensten.html', diensten_overzicht())
for d in DIENSTEN: schrijf(d['slug'] + '.html', dienst(d))
for s in STEDEN: schrijf(stadlink(s[1]), stad(s))
for (_sl, _wn), _w in WIJKPAGINAS.items(): schrijf(wijklink(_sl, _wn), wijk(_sl, _w))
for _d in DSD:
    for _sl in WIJKEN: schrijf(dslink(_d['slug'], _sl), dienststad(_d, _sl))
schrijf('werkgebied.html', werkgebied())
for pv in PROV: schrijf(provlink(pv['naam']), provincie(pv))
schrijf('kosten.html', tarieven())
schrijf('vragen.html', vragen())
schrijf('blog.html', blog_overzicht())
for b in BLOGS: schrijf(bloglink(b['slug']), blog(b))
schrijf('over-ons.html', over())
schrijf('contact.html', contact())
schrijf('privacy.html', privacy())
schrijf('vacatures.html', vacatures())
schrijf('voorwaarden.html', voorwaarden())
schrijf('overzicht.html', overzicht())
print('ok', 4 + len(DIENSTEN) + len(STEDEN) + 1)

# oude platte adressen sturen door naar het nieuwe adres
for oud, nieuw in ({} if LIVE else OUD).items():   # alleen nodig voor oude conceptlinks
    u = ROOT + ROUTES[nieuw]
    open(os.path.join(UIT, oud), 'w', encoding='utf-8').write(f'<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>Verplaatst</title><link rel="canonical" href="{BASIS}{ROUTES[nieuw]}"><meta http-equiv="refresh" content="0; url={u}"></head><body><p><a href="{u}">Deze pagina is verplaatst.</a></p></body></html>')
# pagina's van een eerdere bouw die niet meer bestaan, weghalen
for _d, _, _fs in os.walk(UIT, topdown=False):
    _rel = os.path.relpath(_d, UIT).replace(os.sep, '/')
    if 'index.html' in _fs and _rel != '.' and _rel + '/' not in GESCHREVEN and not _rel.startswith('media'):
        os.remove(os.path.join(_d, 'index.html'))
        if not os.listdir(_d): os.rmdir(_d)
_pc = {p['slug']: ' '.join(p.get('pc') or []) for p in PL}
json.dump([[s[0], ROOT + ROUTES[stadlink(s[1])], _pc.get(s[1], '')] for s in STEDEN], open(os.path.join(UIT, 'zoek.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump(sorted(GESCHREVEN), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'paginas.json'), 'w'))
# sitemap.xml met alle pagina's; robots.txt alleen op het echte domein (daar staat de site in de hoofdmap)
with open(os.path.join(UIT, 'sitemap.xml'), 'w', encoding='utf-8') as _f:
    _f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{BASIS}{_p}</loc><lastmod>{VANDAAG}</lastmod></url>\n' for _p in sorted(GESCHREVEN)) + '</urlset>\n')
_ll = ['# Ravenberg Loodgieters', '', '> Loodgietersbedrijf, opgericht in 1987. Werkt door heel Nederland voor particulieren en bedrijven. Wij zijn dag en nacht bereikbaar, ook in het weekend.', '',
       '## Feiten', '- Opgericht: 1987', '- Bereikbaar: 24 uur per dag, 7 dagen per week', '- Aanrijtijd: gemiddeld binnen 25 minuten op locatie, afhankelijk van drukte en afstand', '- De prijs hoort de klant voordat het werk begint',
       '- Garantie: tot 6 maanden, afhankelijk van het werk', '- Betalen: direct na het werk, met pin, overboeking, Tikkie of contant', f'- Telefoon algemeen: {HOOFD}', '- Elke plaatspagina vermeldt een telefoonnummer',
       '- Werkgebied: alle 12 provincies, in steden, dorpen en wijken', '',
       '## Tarieven (vanaf-prijzen, exclusief btw; inclusief 21% btw tussen haakjes)', '- Voorrijkosten: 45 euro (54,45 euro incl. btw)', '- Starttarief: vanaf 149 euro (180,29 euro incl. btw)', '- Ontstoppen: vanaf 139 euro (168,19 euro incl. btw)', '- Lekdetectie: vanaf 389 euro (470,69 euro incl. btw)', '- Onderhoud cv-ketel: vanaf 115 euro (139,15 euro incl. btw)', '- Toeslag avond: vanaf 75 euro (90,75 euro incl. btw)', '- Toeslag weekend: vanaf 125 euro (151,25 euro incl. btw)', '- Toeslag spoed: vanaf 75 euro (90,75 euro incl. btw)', '',
       '## Diensten'] + [f"- [{d['naam']}]({BASIS}{ROUTES[d['slug'] + '.html']}): {d['kort']}" for d in DIENSTEN] + ['', '## Werkgebied per provincie'] + [f"- [Loodgieter {p}]({BASIS}{ROUTES[provlink(p)]})" for p in PROVINCIES] + ['',
       '## Meer', f"- [Tarieven]({BASIS}{ROUTES['kosten.html']})", f"- [Veelgestelde vragen]({BASIS}{ROUTES['vragen.html']})", f"- [Blog]({BASIS}{ROUTES['blog.html']})", f"- [Contact en offerte]({BASIS}{ROUTES['contact.html']})", f"- [Alle pagina's]({BASIS}{ROUTES['overzicht.html']})", '']
open(os.path.join(UIT, 'llms.txt'), 'w', encoding='utf-8').write('\n'.join(_ll))
if LIVE: open(os.path.join(UIT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASIS}sitemap.xml\n')
# 404-pagina (wordt op het echte domein door de host getoond)
_nv = head('index.html', 'Pagina niet gevonden | Ravenberg Loodgieters', 'Deze pagina bestaat niet of is verplaatst.', []) + kop('nv') + '<main id="inhoud">' + tkop([('Home', 'index.html'), ('Niet gevonden', 'index.html')], 'Niet gevonden', 'Deze pagina bestaat niet of is verplaatst. Hieronder vindt u snel wat u zoekt.') + f'''
<section class="sectie sectie-wit"><div class="wrap"><div class="tekst"><ul><li><a href="index.html">Naar de homepage</a></li><li><a href="diensten.html">Alle diensten</a></li><li><a href="werkgebied.html">Loodgieter in uw plaats</a></li><li><a href="kosten.html">Kosten</a></li><li><a href="contact.html">Contact en offerte</a></li></ul></div></div></section>
{slot()}
</main>
''' + voet()
_nv = re.sub(r'<link rel="canonical"[^>]*>\n?', '', _nv); _nv = re.sub(r'<meta property="og:url"[^>]*>', '', _nv); _nv = re.sub(r'<meta name="robots"[^>]*>', '<meta name="robots" content="noindex">', _nv)
_nv = re.sub(r'<span class="nr leeg">[^<]*</span>', f'<span class="nr">{HOOFD}</span>', _nv).replace('href="#bellen"', f'href="{tellink(HOOFD)}"')
open(os.path.join(UIT, '404.html'), 'w', encoding='utf-8').write(routeer(_nv))
# app.js meeleveren; live zonder het conceptblok
_js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'app.js'), encoding='utf-8').read()
_js = re.sub(r'// PIL-BEGIN.*?// PIL-EIND\n', '', _js, flags=re.S)
if LIVE and 'avoro' in _js.lower(): raise SystemExit('AVORO staat nog in app.js')
open(os.path.join(UIT, 'app.js'), 'w', encoding='utf-8').write(_js)
json.dump(OFFERTE, open(os.path.join(UIT, 'plaatsnummers.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'), sort_keys=True)
print(len(GESCHREVEN), "pagina's,", len(OUD), 'doorverwijzingen')
