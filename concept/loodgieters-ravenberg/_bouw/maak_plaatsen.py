"""Maakt plaatsen.json: de plaatsen met controleerbare gegevens per plaats.
Bronnen (map bron/):
- 4pp.csv: woonplaats, provincie, netnummer en ligging per postcode (github.com/bobdenotter/4pp)
- gemeente/wijk/buurt_2023.topojson: CBS-indeling 2023 (github.com/cartomap/nl), voor de gemeente en de wijknamen
- steden-valkenberg.json: plaatsenlijst van de zustersite (alleen namen en wijken; wijken worden tegen CBS gecontroleerd)
Gebruik: python3 maak_plaatsen.py [aantal]"""
import csv, json, math, re, collections, sys, os, unicodedata
from shapely.geometry import Point, Polygon, MultiPolygon
from shapely.validation import make_valid
HIER = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HIER, 'bron')
sys.path.insert(0, HIER)
from data import STEDEN as OUD
from data2 import PROV
AANTAL = int(sys.argv[1]) if len(sys.argv) > 1 else 300
ALIAS = {'Den Bosch': "'s-Hertogenbosch"}

def topo(pad):
    j = json.load(open(pad)); tr = j.get('transform'); arcs = []
    for a in j['arcs']:
        if tr:
            x = y = 0; pts = []
            for dx, dy in a:
                x += dx; y += dy; pts.append((x * tr['scale'][0] + tr['translate'][0], y * tr['scale'][1] + tr['translate'][1]))
        else: pts = [tuple(p) for p in a]
        arcs.append(pts)
    def ring(idx):
        uit = []
        for i in idx:
            pts = arcs[i] if i >= 0 else arcs[~i][::-1]
            uit.extend(pts if not uit else pts[1:])
        return uit
    for g in list(j['objects'].values())[0]['geometries']:
        polys = [g['arcs']] if g['type'] == 'Polygon' else g['arcs'] if g['type'] == 'MultiPolygon' else []
        geoms = []
        for poly in polys:
            rs = [ring(r) for r in poly]
            if rs and len(rs[0]) >= 4: geoms.append(Polygon(rs[0], [r for r in rs[1:] if len(r) >= 4]))
        yield g['properties'], (make_valid(MultiPolygon(geoms)) if geoms else None)

def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))
def norm(s): return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower().replace('ij', 'y'))
def slugify(s): return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).strip('-')

# 4pp: per woonplaats de ligging, het netnummer en het aantal postcodes (maat voor de grootte)
wp = collections.defaultdict(list)
for r in csv.DictReader(open(os.path.join(B, '4pp.csv'), encoding='utf-8')):
    if r['soort'] != 'Postbus': wp[(r['woonplaats'], r['provincie'])].append(r)
def info(naam, prov):
    rs = wp.get((ALIAS.get(naam, naam), prov))
    if not rs: return None
    return dict(lat=sum(float(r['latitude']) for r in rs) / len(rs), lon=sum(float(r['longitude']) for r in rs) / len(rs),
                net=collections.Counter(r['netnummer'] for r in rs).most_common(1)[0][0], n=len(rs), pc=sorted({r['postcode'] for r in rs}))

gem = [(p['statcode'], p['statnaam'], g) for p, g in topo(os.path.join(B, 'gemeente_2023.topojson')) if g is not None]
cbs = collections.defaultdict(list); cbswijk = collections.defaultdict(list)
for p, _ in topo(os.path.join(B, 'wijk_2023.topojson')): cbs[p['gm_code']].append(p['statnaam']); cbswijk[p['gm_code']].append(p['statnaam'])
for p, _ in topo(os.path.join(B, 'buurt_2023.topojson')): cbs[p['gm_code']].append(p['statnaam'])
def gemeente(lat, lon):
    pt = Point(lon, lat)
    for code, naam, g in gem:
        if g.contains(pt): return code, naam
    code, naam, g = min(gem, key=lambda x: x[2].distance(pt)); return code, naam
def schoon(w): return re.sub(r'^Wijk \d+\s*', '', w).strip()
SLECHT = re.compile(r'verspreide huizen|buitengebied|bedrijventerrein|industrie|landelijk gebied|recreatie', re.I)
def bestaat(naam, code):
    n = norm(naam)
    for c in cbs[code]:
        c = norm(schoon(c))
        if n == c or (len(n) >= 5 and n in c) or (len(c) >= 5 and c in n): return True
    return False

valk = json.load(open(os.path.join(B, 'steden-valkenberg.json')))
kandidaat = {}   # (naam, prov) -> wijken uit eigen lijsten
for s in valk:
    if s['naam'] not in ALIAS.values(): kandidaat[(s['naam'], s['provincie'])] = s.get('wijken') or []
verplicht = []
for s in OUD: verplicht.append((s[0], s[2])); kandidaat[(s[0], s[2])] = list(s[4])
for pv in PROV:
    for n in pv['plaatsen']:
        if (n, pv['naam']) not in verplicht: verplicht.append((n, pv['naam']))
        kandidaat.setdefault((n, pv['naam']), [])
gekozen = []; mis = []
for k in verplicht:
    i = info(*k)
    if i: gekozen.append((k, i))
    else: mis.append(k[0])
rest = sorted(((k, info(*k)) for k in kandidaat if k not in verplicht and info(*k)), key=lambda x: (-x[1]['n'], -len(kandidaat[x[0]])))
gekozen += rest[:max(0, AANTAL - len(gekozen))]
oud = {s[0]: s for s in OUD}
alle_wp = [(k[0], k[1], sum(float(r['latitude']) for r in rs) / len(rs), sum(float(r['longitude']) for r in rs) / len(rs), len(rs)) for k, rs in wp.items()]
groot = sorted(gekozen, key=lambda x: -x[1]['n'])[:25]
uit = []; weg = collections.Counter(); gevuld = 0
for (naam, prov), i in gekozen:
    code, gnaam = gemeente(i['lat'], i['lon'])
    eigen = kandidaat[(naam, prov)]
    wk = [w for w in eigen if bestaat(w, code)]
    weg[naam] = len(eigen) - len(wk)
    if len(wk) < 3 and norm(gnaam) == norm(naam):
        extra = []
        for w in cbswijk[code]:
            w = schoon(w)
            if w and not SLECHT.search(w) and w not in wk and w not in extra and norm(w) != norm(naam): extra.append(w)
        if len(wk) + len(extra) >= 3: wk = (wk + extra)[:8]; gevuld += 1
    hier = (i['lat'], i['lon'])
    buren = sorted(((km(hier, (j['lat'], j['lon'])), k[0]) for k, j in gekozen if k != (naam, prov)), key=lambda x: x[0])
    burenkm = {b: int(round(d)) for d, b in buren if d <= 35}
    buren = [b for d, b in buren if d <= 35][:6]
    gek = {k[0] for k, _ in gekozen}
    dorpen = sorted(((km(hier, (la, lo)), n) for n, p, la, lo, c in alle_wp if n not in gek and n != ALIAS.get(naam, naam)), key=lambda x: x[0])
    dorpen = [n for d, n in dorpen if d <= 7][:6]
    nab = min(((km(hier, (j['lat'], j['lon'])), k[0]) for k, j in groot if k != (naam, prov)), key=lambda x: x[0])
    o = oud.get(naam)
    uit.append(dict(naam=naam, slug=o[1] if o else slugify(naam), prov=prov, gem=gnaam, net=i['net'], lat=round(i['lat'], 4), lon=round(i['lon'], 4), n=i['n'],
                    wijken=wk[:8], buren=buren, burenkm={b: burenkm[b] for b in buren}, pc=i['pc'], dorpen=dorpen, nabij=nab[1], km=int(round(nab[0])), zin=o[6] if o else ''))
slugs = collections.Counter(p['slug'] for p in uit)
for p in uit:
    if slugs[p['slug']] > 1: p['slug'] += '-' + slugify(p['prov'])
json.dump(uit, open(os.path.join(HIER, 'plaatsen.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(uit), 'plaatsen | per provincie:', dict(collections.Counter(p['prov'] for p in uit)))
print('niet gevonden (verplicht):', mis)
print('met wijken:', sum(1 for p in uit if p['wijken']), '| aangevuld uit CBS:', gevuld, '| wijknamen geschrapt (niet in CBS):', sum(weg.values()), 'bij', sum(1 for v in weg.values() if v), 'plaatsen')
print('meest geschrapt:', weg.most_common(8))
print('gemeente anders dan plaats:', sum(1 for p in uit if norm(p['gem']) != norm(p['naam'])), '| zonder buren:', [p['naam'] for p in uit if not p['buren']])
for n in ['Rotterdam', 'Oss', 'Heerhugowaard', 'Geleen', 'Urk', 'Valkenburg', 'Hoogezand']:
    p = next((p for p in uit if p['naam'] == n), None); print(json.dumps(p, ensure_ascii=False)[:420] if p else n + ' ontbreekt')
