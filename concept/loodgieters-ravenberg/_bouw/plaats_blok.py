# Blokken voor de plaatspagina's (17 dec): spoed, woningen (CBS), problemen, werkwijze, voorkomen, extra vragen.
# Elk blok heeft meerdere handgeschreven varianten; welke een plaats krijgt hangt af van de slug, per blok apart.
import zlib
from cbs import cbs

def k(slug, zout, n): return zlib.crc32(f'{slug}:{zout}'.encode()) % n
def getal(x): return f'{x:,}'.replace(',', '.')

SPOED = [
 "Een gesprongen leiding of een wc die overloopt wacht niet tot maandag. In {n} belt u het lokale nummer {t}, ook 's nachts en op feestdagen. Aan de telefoon hoort u wat u zelf meteen kunt doen, zoals de hoofdkraan dichtdraaien, en wanneer de loodgieter bij u is.",
 "Water op de vloer om drie uur 's nachts: ook dan neemt er iemand op. U belt {t}, vertelt wat er aan de hand is en hoort hoe u de schade klein houdt tot we er zijn. Buiten kantoortijd geldt een toeslag. Die hoort u vooraf.",
 "Bij spoed in {n} telt elke minuut dat het water doorloopt. Draai eerst de hoofdkraan dicht; die zit meestal in de meterkast. Bel daarna {t}. We zeggen eerlijk hoe laat we er kunnen zijn.",
 "Een gesprongen leiding of geen warm water midden in de winter: daarvoor zijn we in {n} dag en nacht bereikbaar op {t}. U hoort aan de telefoon wat het gaat kosten en wanneer we er zijn.",
 "Lang niet elk probleem is spoed. Een druppelende kraan kan tot morgen, een natte plek in het plafond kan dat niet. Twijfelt u, bel dan {t}. We stellen een paar vragen en zeggen of het kan wachten. Dat scheelt u een avond- of weekendtoeslag.",
]

LEK = [
 "Een natte plek in het plafond komt zelden van recht erboven. Water loopt langs balken en leidingen en komt een meter verder naar beneden. We zoeken eerst waar het vandaan komt en maken dan pas iets open.",
 "Loopt de watermeter terwijl alle kranen dicht zijn, dan lekt er ergens een leiding. Vaak zit dat in de kruipruimte of in de vloer, waar u het niet ziet. Hoe eerder u belt, hoe kleiner de schade.",
 "Een koppeling onder het aanrecht of een kraan die blijft druppelen: de meeste lekkages beginnen klein. Zet een emmer neer en draai de kraan dicht waar dat kan. Bel daarna.",
 "Schimmel in een hoek of loslatend behang wijst op vocht dat er al langer zit. Dat kan een lekkende leiding zijn, of water van buiten. We zoeken uit welke van de twee het is.",
 "Bij een lek in een appartement is de eerste vraag van wie de leiding is: van u, van de buren of van de vereniging van eigenaren. We stellen vast waar het water vandaan komt, zodat u weet wie u moet aanspreken.",
]
VERSTOPT = [
 "Een gootsteen die traag leegloopt, zit bijna altijd dicht met vet. Heet water met soda helpt soms. Chemische ontstopper maakt het vaak erger, omdat hij in de buis blijft staan.",
 "Borrelt het doucheputje als u de wc doortrekt, dan zit de verstopping verder weg, in de afvoer die beide delen. Zelf prikken in het putje helpt dan weinig.",
 "Een wc die tot de rand volloopt, trekt u beter geen tweede keer door. Wacht tot het water gezakt is en probeer het met een ontstopper. Lukt dat na een paar keer nog niet, bel dan.",
 "Haren en zeepresten in het doucheputje kunt u zelf weghalen. Komt het water daarna nog steeds omhoog, dan zit het dieper. We halen de verstopping weg met een veer of met hogedruk.",
 "Vochtige doekjes lossen niet op in water, ook als er doorspoelbaar op de verpakking staat. Ze blijven in de bocht hangen en vangen alles wat erna komt. Het is een van de meest voorkomende oorzaken van een verstopte wc.",
]
RIOOL = [
 "Lopen meerdere afvoeren tegelijk slecht weg, dan zit het probleem in het riool. Vraag de buren of zij het ook hebben. Zo ja, dan ligt het waarschijnlijk aan het gemeenteriool en belt u de gemeente {g}. Zo nee, dan zit het op uw eigen terrein en belt u ons.",
 "Stank uit de afvoer zonder dat er iets verstopt lijkt, komt vaak van een drooggevallen sifon of een scheur in de leiding. Bij een putje dat weinig wordt gebruikt helpt een emmer water.",
 "Tot aan de erfgrens is het riool van de eigenaar van het huis, daarna van de gemeente {g}. Een verzakking of breuk onder uw eigen tuin betaalt u dus zelf.",
 "Komt de verstopping steeds terug op dezelfde plek, dan is er meer aan de hand, zoals een verzakte buis of wortels in de leiding. Opnieuw doorspuiten heeft dan weinig zin. We kijken eerst wat er in de buis zit.",
 "Oude riolen zijn van gres: stukken van een meter met naden ertussen. Na tientallen jaren gaan die naden open en groeien er wortels in. Nieuwere riolen zijn van pvc en verzakken eerder dan dat ze breken.",
]
KETEL = [
 "Valt de ketel uit op een koude avond, kijk dan eerst naar de waterdruk. Die hoort tussen 1,5 en 2 bar te staan. Is hij lager, dan vult u bij. Moet dat vaker dan een paar keer per jaar, dan lekt er ergens water weg.",
 "Radiatoren die boven koud blijven, moeten worden ontlucht. Tikt of borrelt de installatie daarna nog, dan zit er te weinig water in of is er iets met de pomp.",
 "Geen warm water terwijl de verwarming wel werkt, wijst meestal op een onderdeel in de ketel en zelden op de hele ketel. Dat is te repareren.",
 "Een ketel die elk jaar wordt nagekeken, gaat langer mee en verbruikt minder gas. Storingen komen zelden zonder waarschuwing: de druk zakt of het warme water wordt lauw.",
 "Lekt er water onder de ketel, zet hem dan uit en draai de kraan eronder dicht. Een druppel bij het overstortventiel is normaal als de ketel opwarmt. Een plas eronder is dat niet.",
]

WERKWIJZE = [
 [("U belt {t}", "U vertelt wat er aan de hand is. We vragen door: waar zit het en wat heeft u al geprobeerd?"),
  ("U hoort de prijs", "Voordat er iemand komt, hoort u de voorrijkosten en het starttarief. Is er meer werk dan gedacht, dan overleggen we eerst."),
  ("De loodgieter komt naar {n}", "Hij kijkt, legt uit wat hij ziet en lost het op. Kan dat niet in één keer, dan maakt hij het eerst veilig en droog."),
  ("Opgeruimd en afgerekend", "De werkplek blijft schoon achter. U betaalt direct en hoort welke garantie er op het werk zit.")],
 [("Eerst de telefoon", "Bel {t} en beschrijf wat u ziet. Vaak kunnen we aan de telefoon al zeggen wat u zelf meteen kunt doen."),
  ("Prijs vooraf", "U krijgt een prijs voordat we beginnen. Zonder uw akkoord gebeurt er niets."),
  ("Aan het werk in {n}", "De loodgieter zoekt de oorzaak en laat u zien wat hij vindt. Daarna herstelt hij het."),
  ("Controle en betaling", "Samen met u controleert hij of alles werkt. Dan rekent u af.")],
 [("Melden", "U belt {t}. Is het spoed, zeg dat er dan meteen bij, dan plannen we u voor."),
  ("Afspreken", "U hoort wanneer de loodgieter in {n} kan zijn en wat u in de tussentijd kunt doen. De kosten noemen we erbij."),
  ("Oplossen", "Op locatie kijkt de loodgieter eerst en vertelt hij wat er moet gebeuren. Valt het anders uit dan gedacht, dan hoort u dat voordat hij verdergaat."),
  ("Afronden", "Hij ruimt op en loopt met u na wat er is gedaan. Op het werk zit garantie. Hoe lang hangt af van de klus.")],
]

VOORKOMEN = [
 ["Weet waar de hoofdkraan zit en draai hem één keer per jaar dicht en weer open. Anders zit hij vast op het moment dat u hem nodig heeft.",
  "Giet geen frituurvet of jus door de gootsteen. Laat het afkoelen en gooi het bij het afval.",
  "Maak de dakgoot leeg als de bladeren gevallen zijn."],
 ["Kijk een paar keer per jaar naar de drukmeter van de cv-ketel. Zakt de druk steeds, dan lekt er iets.",
  "Sluit de buitenkraan af en laat hem leeglopen voor de eerste vorst.",
  "Leg een zeefje in het doucheputje. Dat scheelt de meeste verstoppingen in de badkamer."],
 ["Noteer de stand van de watermeter voordat u een paar dagen weggaat. Is de stand bij thuiskomst hoger, dan lekt er iets.",
  "Spoel een putje dat u weinig gebruikt eens per maand door. Anders valt het droog en gaat het stinken.",
  "Kijk af en toe in de kruipruimte. Staat er water, dan lekt er een leiding of staat het grondwater hoog."],
 ["Vervang flexibele slangen onder wastafel en wc na een jaar of tien. Ze barsten zonder waarschuwing.",
  "Gooi geen vochtige doekjes of wattenstaafjes in de wc.",
  "Ziet u een natte plek, maak er dan een foto van met de datum erbij. Zo weet u later of hij groeit."],
]

def spoed(slug, n, t): return SPOED[k(slug, 'spoed', len(SPOED))].format(n=n, t=t)

def woningen(slug, n, g):
    """Sectie met CBS-cijfers van de gemeente, of '' als er geen cijfers zijn. g is de gemeentenaam zonder toevoeging."""
    c = cbs(g)
    if not c: return ''
    v = k(slug, 'won', 3)
    a = [f"De gemeente {g} telt {getal(c['inw'])} inwoners en {getal(c['won'])} woningen.",
         f"In de gemeente {g} staan {getal(c['won'])} woningen, voor {getal(c['inw'])} inwoners.",
         f"{getal(c['inw'])} mensen wonen in de gemeente {g}, in {getal(c['won'])} woningen."][v]
    if c['wijken'] > 1: a += f" Het CBS deelt de gemeente in {c['wijken']} wijken in."
    e = c['eeng']
    if e >= 80: b = f"{e}% daarvan is een eengezinswoning. Bijna elk huis heeft dus een eigen aansluiting op het riool, en de eigenaar is zelf verantwoordelijk tot aan de erfgrens."
    elif e <= 50: b = f"{e}% is een eengezinswoning, de rest is appartement of flat. Veel bewoners delen dus een standleiding en een afvoer met de buren. Een lek of verstopping raakt dan al snel meer dan één adres."
    else: b = f"{e}% is een eengezinswoning, de rest is appartement of flat. In een rijtjeshuis ligt de afvoer onder uw eigen vloer en tuin. In een flat loopt hij via een gedeelde leiding naar beneden."
    h = f"{c['koop']}% van de woningen is een koopwoning"
    h += f" en {c['corp']}% is van een woningcorporatie. " if c['corp'] else ". "
    h += ["Huurt u, dan meldt u een lekkende leiding of een kapotte ketel eerst bij de verhuurder.", "Bij een huurwoning is groot onderhoud aan leidingen en riool voor de verhuurder.", "Als huurder betaalt u een verstopping door eigen gebruik zelf. De leidingen zijn voor de verhuurder."][k(slug, 'huur', 3)]
    j = c['nieuw']
    if j >= 12: d = f"{j}% van de woningen is in de afgelopen tien jaar gebouwd. Dat is veel. In nieuwbouw ligt een gescheiden riool, en regenwater en vuil water hebben er elk hun eigen buis."
    elif j <= 4: d = f"Maar {j}% van de woningen is in de afgelopen tien jaar gebouwd. De meeste huizen zijn dus ouder, met leidingen die al eens zijn vervangen of daaraan toe zijn."
    else: d = f"{j}% van de woningen is in de afgelopen tien jaar gebouwd. De rest is ouder, en hoe ouder het huis, hoe groter de kans op gres in de grond en staal of koper in de muren."
    return (f'<div class="kopblok"><h2 class="kap">{kop(slug, "woningen", n, g)}</h2><p>Cijfers van het CBS, en wat ze zeggen over de leidingen.</p></div>'
            f'<div class="tekst"><p>{a}</p><p>{b}</p><p>{h}</p><p>{d}</p><p><small>Bron: CBS, Kerncijfers wijken en buurten 2024.</small></p></div>')

def problemen(slug, n, g, dl):
    """Vier blokken met uitleg. dl(dienstslug) geeft de juiste link."""
    def a(s, tekst): return f'<a href="{dl(s)}">{tekst}</a>'
    blokken = [
     (kop(slug, 'lek', n), LEK[k(slug, 'lek', 5)], f"Meer over {a('lekkage', 'lekkage')}, {a('lekdetectie', 'lekdetectie')} en {a('daklekkage', 'daklekkage')}."),
     (kop(slug, 'verstopt', n), VERSTOPT[k(slug, 'verstopt', 5)], f"Lees verder over {a('wc-ontstoppen', 'wc')}, {a('gootsteen-ontstoppen', 'gootsteen')}, {a('doucheputje-ontstoppen', 'doucheputje')} en {a('verstopping', 'afvoer')} ontstoppen."),
     (kop(slug, 'riool', n), RIOOL[k(slug, 'riool', 5)].format(g=g), f"Alles over {a('riolering', 'riool ontstoppen')}."),
     (kop(slug, 'ketel', n), KETEL[k(slug, 'ketel', 5)], f"Zie {a('cv-ketel', 'cv-ketel reparatie')}, {a('cv-ketel-onderhoud', 'onderhoud')} en {a('cv-ketel-installatie', 'een nieuwe ketel')}."),
    ]
    slot = ["Ook voor {s} en {k} kunt u bij ons terecht. Wat het kost, leest u bij {p}.", "Daarnaast doen we {k} en komen we met {s}. De prijzen staan bij {p}.", "Is het dringend, kijk dan bij {s}. Voor kranen en toiletten bij {k}, en voor prijzen bij {p}."][k(slug, 'slot', 3)]
    slot = slot.format(s=a('spoed', 'spoed'), k=a('kranen-sanitair', 'sanitair'), p='<a href="kosten.html">kosten en tarieven</a>')
    return '<div class="pkaarten">' + ''.join(f'<article class="pkaart"><h3>{h}</h3><p>{t} {l}</p></article>' for h, t, l in blokken) + f'</div><p>{slot}</p>'

def werkwijze(slug, n, t):
    st = WERKWIJZE[k(slug, 'werk', len(WERKWIJZE))]
    return '<ol class="zelf">' + ''.join(f'<li><p><b>{h.format(n=n, t=t)}.</b> {x.format(n=n, t=t)}</p></li>' for h, x in st) + '</ol>'

def voorkomen(slug):
    return '<ul>' + ''.join(f'<li>{x}</li>' for x in VOORKOMEN[k(slug, 'voorkomen', len(VOORKOMEN))]) + '</ul>'

def vragen(slug, n, g, t):
    """Vijf extra vragen voor de plaatspagina (platte tekst, ook voor het FAQ-schema)."""
    c = cbs(g)
    v = []
    v.append((f'Wat kost een loodgieter in {n}?', [
        "De voorrijkosten zijn € 45 en het starttarief is vanaf € 149, exclusief btw. 's Avonds, in het weekend en bij spoed komt daar een toeslag bij. U hoort het bedrag altijd voordat we beginnen. Alle prijzen staan op de pagina met tarieven.",
        "Dat hangt af van het werk en het tijdstip. U betaalt voorrijkosten van € 45 en een starttarief vanaf € 149, exclusief btw. Buiten kantoortijd geldt een toeslag. De prijs noemen we vooraf.",
        "Voor een bezoek rekenen we € 45 voorrijkosten en een starttarief vanaf € 149, exclusief btw. Ontstoppen is er vanaf € 139. Avond, weekend en spoed kosten meer. De prijs voor uw klus hoort u voordat we beginnen."][k(slug, 'vkost', 3)]))
    v.append((f"Komt er ook 's nachts of in het weekend een loodgieter naar {n}?", [
        f"Ja, we zijn dag en nacht bereikbaar op {t}, ook op feestdagen. Voor avond, weekend en spoed geldt een toeslag. Die hoort u aan de telefoon, voordat de loodgieter vertrekt.",
        f"Ja. U belt {t} en hoort wanneer we er kunnen zijn. Kan het probleem veilig tot de volgende werkdag wachten, dan zeggen we dat ook. Dat scheelt u de toeslag."][k(slug, 'vnacht', 2)]))
    huur = ["Lekkende leidingen en een kapotte cv-ketel zijn voor de verhuurder. Een verstopping door eigen gebruik, zoals vet of haren, is voor de huurder. Meld schade altijd eerst bij de verhuurder.",
            "Groot onderhoud aan leidingen en ketel hoort bij de verhuurder. Kleine dingen, zoals een verstopte afvoer door eigen gebruik of een nieuw kraanleertje, betaalt de huurder. Bel bij twijfel eerst uw verhuurder."][k(slug, 'vhuur', 2)]
    if c and c['corp']: huur += f" In de gemeente {g} is {c['corp']}% van de woningen van een woningcorporatie."
    v.append((f'Ik huur een woning in {n}. Wie betaalt de loodgieter?', huur))
    v.append(('Hoe weet ik of er nog oude leidingen in mijn huis zitten?', [
        "Kijk in de meterkast naar de leiding bij de watermeter. Lood is grijs, buigt in ronde bochten en klinkt dof als u erop tikt. Het zit alleen nog in huizen van voor 1960. Koper is roodbruin, kunststof wit of grijs.",
        "In huizen van voor 1960 kan nog lood zitten: een grijze, dikke leiding die dof klinkt. Het riool is in oudere huizen van gres en in nieuwere van pvc. Bij een verbouwing is het verstandig om oude stukken meteen te vervangen."][k(slug, 'voud', 2)]))
    v.append(('Krijg ik garantie op het werk?', [
        "Ja, tot zes maanden, afhankelijk van het soort werk. De termijn hoort u vooraf. Op onderdelen geldt daarnaast de garantie van de fabrikant.",
        "Op het werk dat we uitvoeren zit garantie, tot zes maanden. Hoe lang precies hangt af van de klus en hoort u voordat we beginnen."][k(slug, 'vgar', 2)]))
    return v

# ---------- variatie in titels en tussenkoppen (17 dec): niet op elke plaats dezelfde kop ----------
KOPPEN = {
 'eigen': ["Uw loodgieter in {n}", "Loodgieter in {n} en omgeving", "Loodgieter {n}: bel het lokale nummer", "{n}: dag en nacht een loodgieter", "Loodgieter {n} in het kort"],
 'spoed': ["Spoed in {n}", "Met spoed een loodgieter in {n}", "Dag en nacht in {n}", "Bij spoed in {n}"],
 'grond': ["Leidingen en ondergrond in {n}", "Grond en leidingen in {n}", "Wat er in {n} onder de grond ligt", "Bodem en bouw in {n}"],
 'grondgem': ["Grond en leidingen rond {n}", "De ondergrond rond {n}", "Bodem en leidingen rond {n}", "Rond {n}: grond en leidingen"],
 'woningen': ["Woningen in {gg}", "{gg} in cijfers", "Hoe er gewoond wordt in {gg}"],
 'problemen': ["Waarvoor belt u ons in {n}?", "Wat we in {n} oplossen", "Waar het in {n} vaak misgaat", "Waarmee we in {n} helpen", "Veelvoorkomende problemen in {n}"],
 'lek': ["Lekkage in {n}", "Een lek in huis", "Lekkage opsporen en herstellen"],
 'verstopt': ["Verstopte wc, gootsteen of douche", "Verstopping in {n}", "Afvoer of wc verstopt"],
 'riool': ["Riool en afvoer in {n}", "Problemen met het riool", "Het riool in {n}"],
 'ketel': ["Cv-ketel en warm water", "Cv-ketel in {n}", "Verwarming en warm water"],
 'diensten': ["Diensten in {n}", "Alle diensten in {n}", "Wat we doen in {n}", "Ons werk in {n}"],
 'werk': ["Zo werken we in {n}", "Onze werkwijze in {n}", "Wat er gebeurt als u belt", "Zo gaat het in zijn werk"],
 'buurt': ["In de buurt", "Rond {n}", "Plaatsen in de buurt van {n}", "Loodgieter in de omgeving van {n}"],
 'voorkomen': ["Zo voorkomt u problemen", "Problemen voorkomen", "Zelf problemen voor zijn", "Wat u zelf in de gaten kunt houden"],
 'vragen': ["Vragen uit {n}", "Veelgestelde vragen over een loodgieter in {n}", "Wat mensen in {n} ons vragen", "Loodgieter {n}: vragen en antwoorden"],
}
def kop(slug, sleutel, n, g=None):
    v = KOPPEN[sleutel]
    t = v[k(slug, 'kop-' + sleutel, len(v))]
    gg = g if (g is None or n == g) else 'de gemeente ' + g
    t = t.format(n=n, gg=gg or n)
    return t[0].upper() + t[1:]

TITELS = ["Loodgieter {n} | 24/7 bereikbaar | {t}", "Loodgieter {n} 24/7 | Bel {t}", "Loodgieter {n} | 24/7 | {t}", "Loodgieter {n} 24/7 bereikbaar | Bel {t}"]
def titel(slug, n, t):
    x = TITELS[k(slug, 'titel', len(TITELS))].format(n=n, t=t)
    return x if len(x) <= 60 else TITELS[2].format(n=n, t=t)
METAS = ["Loodgieter nodig in {n}? Ravenberg helpt bij lekkage, verstopping en cv-storingen. Dag en nacht bereikbaar, u hoort vooraf de prijs. Bel {t}.",
         "Lekkage, verstopping of een cv-storing in {n}? Bel {t}. Loodgieter sinds 1987, dag en nacht bereikbaar, met de prijs vooraf.",
         "Loodgieter in {n} voor spoed en gepland werk. Lokaal nummer {t}, dag en nacht bereikbaar. U hoort de prijs voordat we beginnen.",
         "Een loodgieter in {n} nodig? Van een verstopte afvoer tot een lekkende leiding. Bel {t}, ook 's avonds en in het weekend."]
def meta(slug, n, t):
    m = METAS[k(slug, 'meta', len(METAS))].format(n=n, t=t)
    if len(m) <= 160: return m
    m = f"Loodgieter nodig in {n}? Ravenberg helpt bij lekkage, verstopping en cv-storingen. Dag en nacht bereikbaar, u hoort vooraf de prijs."
    return m if len(m) <= 160 else f"Loodgieter in {n}: lekkage, verstopping en cv-storingen. Dag en nacht bereikbaar, prijs vooraf."
