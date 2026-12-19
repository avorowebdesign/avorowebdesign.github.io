"""Controle na elke bouw: dode links, pagina's zonder inkomende links, dubbele titels,
relatieve verwijzingen, schema en gelijkenis tussen pagina's.  Gebruik: python3 controle.py ../ontwerp-1"""
import os, re, sys, json, html, itertools
UIT = os.path.abspath(sys.argv[1])
ROOT = '/concept/loodgieters-ravenberg/ontwerp-1/'
BASIS = 'https://avoroweb.nl' + ROOT
paginas = {}
for d, _, fs in os.walk(UIT):
    if 'index.html' in fs:
        rel = os.path.relpath(d, UIT).replace(os.sep, '/')
        paginas['' if rel == '.' else rel + '/'] = open(os.path.join(d, 'index.html'), encoding='utf-8').read()
fout = []; inkomend = {p: set() for p in paginas}; inhoud_in = {p: set() for p in paginas}
titels = {}; descs = {}
def bestaat(pad):
    return os.path.exists(os.path.join(UIT, pad)) or pad in paginas
for p, t in paginas.items():
    m = re.search(r'<title>(.*?)</title>', t); titels.setdefault(m.group(1), []).append(p)
    m = re.search(r'<meta name="description" content="(.*?)"', t); descs.setdefault(m.group(1), []).append(p)
    if len(html.unescape(m.group(1))) > 160: fout.append(f'beschrijving te lang ({len(html.unescape(m.group(1)))}): {p}')
    c = re.search(r'<link rel="canonical" href="(.*?)"', t).group(1)
    if c != BASIS + p: fout.append(f'canonical klopt niet: {p} -> {c}')
    if len(re.findall(r'<h1[ >]', t)) != 1: fout.append(f'niet precies 1 h1: {p}')
    for s in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try:
            g = json.loads(s)
            for u in re.findall(r'"(https://avoroweb\.nl[^"]*)"', s):
                if u.startswith(BASIS):
                    doel = u[len(BASIS):].split('#')[0]
                    if '.html' in doel or not bestaat(doel): fout.append(f'schema-adres bestaat niet: {p} -> {u}')
        except Exception as e: fout.append(f'schema ongeldig: {p}: {e}')
    main = t[t.index('<main'):t.index('</main>')] if '<main' in t else ''
    for bron, deel in (('pagina', t), ('inhoud', main)):
        for a in re.findall(r'(?:href|src|action|data-u)="([^"]*)"', deel):
            a = html.unescape(a)
            if a.startswith(('http', '#', 'tel:', 'mailto:', 'data:')): continue
            if not a.startswith(ROOT): fout.append(f'relatieve of vreemde verwijzing: {p} -> {a}'); continue
            pad, _, frag = a[len(ROOT):].partition('#')
            pad = pad.partition('?')[0]   # de offerteknop geeft ?plaats= mee
            if not bestaat(pad): fout.append(f'dode link: {p} -> {a}'); continue
            if pad in paginas:
                if frag and not re.search(r'id="' + re.escape(frag) + '"', paginas[pad]): fout.append(f'anker bestaat niet: {p} -> {a}')
                if pad != p: (inkomend if bron == 'pagina' else inhoud_in)[pad].add(p)
    for ss in re.findall(r'(?:srcset|imagesrcset)="([^"]*)"', t):
        for deel in html.unescape(ss).split(','):
            u = deel.strip().split(' ')[0]
            if u.startswith('http'): continue
            if not u.startswith(ROOT) or not bestaat(u[len(ROOT):]): fout.append(f'afbeelding bestaat niet: {p} -> {u}')
    for u in re.findall(r'url\(([^)]*)\)', t):
        u = u.strip('\'"')
        if u.startswith('data:'): continue
        if not u.startswith(ROOT) or not bestaat(u[len(ROOT):]): fout.append(f'bestand in css bestaat niet: {p} -> {u}')
for k, v in titels.items():
    if len(v) > 1: fout.append(f'dubbele titel: {k} ({", ".join(v)})')
for k, v in descs.items():
    if len(v) > 1: fout.append(f'dubbele beschrijving: {", ".join(v)}')
for p in paginas:
    if p and not inkomend[p]: fout.append(f'geen inkomende links: {p}')
    if p and p != 'sitemap/' and not inhoud_in[p]: fout.append(f'alleen via menu of voet bereikbaar (geen link in tekst): {p}')
# gelijkenis: woordgroepen van 5 woorden in de hoofdtekst, per paginatype
def tekst(t):
    m = t[t.index('<main'):t.index('</main>')]
    m = re.sub(r'<section class="sectie[^"]*" id="reviews">.*?</section>', ' ', m, flags=re.S)
    m = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', m, flags=re.S)
    w = re.findall(r'[a-zà-ÿ0-9]+', html.unescape(re.sub(r'<[^>]+>', ' ', m)).lower())
    return w
sh = {p: set(zip(*[tekst(t)[i:] for i in range(5)])) for p, t in paginas.items()}
woorden = {p: len(tekst(t)) for p, t in paginas.items()}
def soort(p):
    d = p.count('/')
    return 'wijk' if p.startswith('loodgieter/') and d == 4 else 'blog' if p.startswith('blog/') and d == 2 else 'plaats' if p.startswith('loodgieter/') and d == 3 else 'provincie' if p.startswith('loodgieter/') and d == 2 else 'dienststad' if p.startswith('diensten/') and d == 3 else 'dienst' if p.startswith('diensten/') and d == 2 else 'overig'
paren = []
for a, b in itertools.combinations(paginas, 2):
    if soort(a) != soort(b) or soort(a) == 'overig': continue
    j = len(sh[a] & sh[b]) / max(1, len(sh[a] | sh[b]))
    paren.append((j, a, b))
paren.sort(reverse=True)
print(f"{len(paginas)} pagina's gecontroleerd")
for s in ('plaats', 'wijk', 'provincie', 'dienst', 'dienststad', 'blog'):
    ps = [x for x in paren if soort(x[1]) == s]
    if ps: print(f'gelijkenis {s}: hoogste {ps[0][0]:.0%} ({ps[0][1]} / {ps[0][2]}), gemiddeld {sum(x[0] for x in ps)/len(ps):.0%}; woorden gemiddeld {sum(woorden[p] for p in paginas if soort(p)==s)//max(1,sum(1 for p in paginas if soort(p)==s))}')
print('minste inkomende links:', sorted((len(v), p) for p, v in inkomend.items() if p)[:3])
print('FOUTEN:', len(fout))
for f in sorted(set(fout))[:40]: print(' -', f)
sys.exit(1 if fout else 0)
