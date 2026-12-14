"""Maakt dorpen.json: extra plaatsen (dorpen) bovenop plaatsen.json. De lijst staat in dorpen_lijst.py.
Gebruik: python3 maak_dorpen.py"""
import os, sys, json
HIER = os.path.dirname(os.path.abspath(__file__))
bron = open(os.path.join(HIER, 'maak_plaatsen.py'), encoding='utf-8').read()
exec(bron[:bron.index("valk = json.load")])   # hulpfuncties: info, gemeente, km, slugify
from dorpen_lijst import DORPEN
PL = json.load(open(os.path.join(HIER, 'plaatsen.json'), encoding='utf-8'))
groot = sorted(PL, key=lambda p: -p['n'])[:25]
bezet = {p['slug'] for p in PL}; namen = {p['naam'] for p in PL}
nieuw = []
for bronnaam, prov, naam in DORPEN:
    i = info(bronnaam, prov); assert i, bronnaam
    assert naam not in namen, naam; namen.add(naam)
    code, gnaam = gemeente(i['lat'], i['lon'])
    slug = slugify(naam)
    if slug in bezet: slug += '-' + slugify(prov)
    assert slug not in bezet, slug; bezet.add(slug)
    if gnaam == 'Vijfheerenlanden': prov = 'Utrecht'   # sinds 2019 provincie Utrecht
    nieuw.append(dict(naam=naam, slug=slug, prov=prov, gem=gnaam, net=i['net'], lat=round(i['lat'], 4), lon=round(i['lon'], 4), n=i['n'], wijken=[], pc=i['pc'], dorpen=[], zin=''))
alle = PL + nieuw
for p in nieuw:
    hier = (p['lat'], p['lon'])
    b = sorted((km(hier, (q['lat'], q['lon'])), q['naam']) for q in alle if q is not p)
    p['buren'] = [n for d, n in b if d <= 15][:6]; p['burenkm'] = {n: int(round(d)) for d, n in b if n in p['buren']}
    nab = min((km(hier, (q['lat'], q['lon'])), q['naam']) for q in groot)
    p['nabij'] = nab[1]; p['km'] = int(round(nab[0]))
for p in nieuw:
    if p['naam'] == 'Weurt': p['gem'] = 'Beuningen'
    if p['naam'] == 'Ulvenhout': p['gem'] = 'Breda'   # postcode loopt door in Alphen-Chaam
    p['gem'] = {'Hekendorp': 'Oudewater', 'Oud-Zuilen': 'Stichtse Vecht', 'Leimuiden': 'Kaag en Braassem', 'Kloosterhaar': 'Hardenberg', 'Ursem': 'Koggenland', 'Koedijk': 'Alkmaar', 'Spaarndam': 'Haarlem', 'Feanwâlden': 'Dantumadiel', 'Mildam': 'Heerenveen'}.get(p['naam'], p['gem'])   # middelpunt van de postcode valt net in Nijmegen
json.dump(nieuw, open(os.path.join(HIER, 'dorpen.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(nieuw), 'dorpen;', sorted({p['gem'] for p in nieuw}))
for p in nieuw[:3]: print(json.dumps(p, ensure_ascii=False)[:300])
