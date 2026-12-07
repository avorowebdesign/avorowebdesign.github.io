"""Controleert de buurtnamen in wijken.py tegen de CBS-indeling 2023 van dezelfde gemeente."""
import json, re, unicodedata, collections, os, sys
from wijken import WIJKEN
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bron')
def props(f): return [g['properties'] for g in list(json.load(open(os.path.join(B, f)))['objects'].values())[0]['geometries']]
def norm(s): return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower().replace('ij', 'y'))
gm = {norm(p['statnaam']): p['statcode'] for p in props('gemeente_2023.topojson')}
cbs = collections.defaultdict(set)
for f in ('wijk_2023.topojson', 'buurt_2023.topojson'):
    for p in props(f): cbs[p['gm_code']].add(norm(re.sub(r'^Wijk \d+\s*', '', p['statnaam'])))
GEM = {'den-haag': "'s-Gravenhage"}
mis = {}
for stad, lijst in WIJKEN.items():
    code = gm.get(norm(GEM.get(stad, stad.replace('-', ' '))))
    if not code: print('gemeente niet gevonden:', stad); continue
    for wijk, soort, zin, buurten in lijst:
        for b in [wijk] + buurten:
            n = norm(re.sub(r'^Almere ', '', b))
            ok = any(n == c or (len(n) >= 5 and n in c) or (len(c) >= 5 and c in n) for c in cbs[code])
            if not ok: mis.setdefault(stad, []).append(f'{wijk}: {b}' if b != wijk else f'[wijk] {b}')
print('steden', len(WIJKEN), '| wijken', sum(len(v) for v in WIJKEN.values()), '| buurtnamen', sum(len(w[3]) for v in WIJKEN.values() for w in v))
for s, l in mis.items(): print(s, '->', '; '.join(l))
