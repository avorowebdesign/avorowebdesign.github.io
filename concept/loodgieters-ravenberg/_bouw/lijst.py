"""Toont de dorpen van een provincie die nog geen pagina hebben. Gebruik: python3 lijst.py Limburg"""
import json,csv,collections,sys
prov=sys.argv[1]
PL=json.load(open('plaatsen.json',encoding='utf-8'))+json.load(open('dorpen.json',encoding='utf-8'))
have={p['naam'] for p in PL}
r=list(csv.DictReader(open('bron/4pp.csv',encoding='utf-8')))
seen=set(); cnt=collections.Counter(); pc=collections.Counter()
for x in r:
    pc[(x['woonplaats'],x['provincie'])]+=1
    k=(x['woonplaats'],x['provincie'],x['gemeente'])
    if k not in seen: seen.add(k); cnt[x['woonplaats']]+=1
bg=collections.OrderedDict(); n=0
for x in r:
    if x['provincie']==prov and x['woonplaats'] not in have:
        l=bg.setdefault(x['gemeente'],[]); nm=x['woonplaats']+('*' if cnt[x['woonplaats']]>1 else '')
        if nm not in l: l.append(nm); n+=1
for g in sorted(bg): print(g,':',' | '.join(bg[g]))
print(n)
