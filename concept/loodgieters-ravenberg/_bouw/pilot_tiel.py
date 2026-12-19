# Proefpagina Loodgieter Tiel (19 dec 2026), naar de feedback van de klant:
# meer over het werk zelf, minder geschiedenis en cijfers, acht dienstenblokken, eigen kostenblok,
# "waarom Ravenberg" en de regels van de gemeente Tiel bij een verstopt riool.
# Bron gemeente: https://www.tiel.nl/verstopt-riool (bel- en herstellijn 0344 63 71 11, belherstel@tiel.nl).
# Pas na akkoord op Tiel wordt deze opbouw voor andere plaatsen gebruikt.

INTRO = ('Zoekt u een loodgieter in Tiel voor een lekkage, een verstopte afvoer of een cv-ketel die uitvalt? '
         'Ravenberg Loodgieters werkt in Tiel en de dorpen eromheen, bij spoed en voor werk dat u vooruit plant. '
         'U belt het lokale nummer en hoort de prijs voordat we beginnen.')

OMGEVING = [
    'Een appartement in de binnenstad, een gezinswoning in Passewaaij of een bedrijfspand op Westroijen: leidingen en afvoeren kunnen overal problemen geven. De oorzaak verschilt wel per wijk en per bouwjaar.',
    'In de oudere straten van de binnenstad, in Drumpt en in Tiel-West liggen nog leidingen en afvoeren van tientallen jaren oud. Verbindingen gaan daar lekken en afvoerbuizen slibben dicht of scheuren. In Passewaaij zijn de huizen jonger, maar zakt de grond rond het huis. Een afvoer die buiten ligt, zakt dan mee.',
    'We zoeken eerst uit waar het probleem begint en bespreken met u welke reparatie nodig is. Ook voor een nieuwe kraan, een toilet of leidingwerk bij een verbouwing kunt u ons bellen.',
]

SPOED_TEKST = ('Een gesprongen leiding of een toilet dat overloopt, geeft in korte tijd veel waterschade. Daarom is ons nummer in Tiel dag en nacht bereikbaar, ook in het weekend en op feestdagen.')
SPOED_LIJST = ['Een gesprongen of lekkende waterleiding', 'Water dat door het plafond of langs de muur komt', 'Een toilet dat overloopt',
               'Rioolwater dat omhoog komt in de douche of de gootsteen', 'Een daklekkage tijdens regen', 'Een cv-ketel die uitvalt terwijl het vriest']
SPOED_SLOT = ('Geef aan de telefoon uw postcode door en vertel wat er aan de hand is. U hoort dan wanneer we er kunnen zijn, welke toeslag er buiten werktijd geldt en wat u in de tussentijd zelf kunt doen, zoals de hoofdkraan dichtdraaien.')

# (kop, tekst, [(linktekst, slug)])
DIENSTEN = [
    ('Lekkage opsporen en verhelpen',
     'Een natte plek op het plafond, een kraan die blijft druppelen of een watermeter die doorloopt terwijl alle kranen dicht zijn: het zijn tekenen van een lek. Vaak zit de oorzaak in een oude verbinding, een leiding in de muur of de aansluiting van de douche. We zoeken uit waar het water vandaan komt, repareren het lek en controleren daarna of de leiding weer droog blijft. Sluit bij een lek altijd eerst de hoofdkraan.',
     [('Lekkage in Tiel', 'lekkage')]),
    ('Lekdetectie in Tiel',
     'Soms ziet u wel de schade, maar niet het lek. Het water komt dan ergens anders tevoorschijn dan waar de leiding lekt, bijvoorbeeld onder de vloer of achter tegels. Bij lekdetectie zoeken we eerst de plek op voordat er iets wordt opengemaakt. Zo blijft de schade aan vloer en wand zo klein mogelijk en weet u vooraf wat er hersteld moet worden. Handig ook voor uw verzekeraar, die vaak wil weten wat de oorzaak was.',
     [('Lekdetectie', 'lekdetectie')]),
    ('Riool ontstoppen',
     'Borrelt het toilet als de wasmachine leegloopt, of lopen meerdere afvoeren tegelijk slecht door? Dan zit de verstopping meestal in het riool onder of rond het huis. We maken de leiding vrij en kijken waardoor hij dichtzat. Komt dezelfde verstopping telkens terug, dan is de buis vaak verzakt of gescheurd. Op de klei van Tiel komt dat regelmatig voor, vooral bij afvoeren die door de tuin lopen.',
     [('Riool ontstoppen', 'riolering')]),
    ('Afvoer en wc ontstoppen',
     'Loopt het water in één toilet, wastafel of afvoer niet weg, dan zit de verstopping dicht bij dat punt. In het toilet gaat het vaak om vochtige doekjes of te veel papier, in de keuken om vet dat in de buis is gestold. We halen de prop weg zonder de pot of de leiding te beschadigen. Gebruik liever geen chemische ontstopper: die tast oude buizen aan en maakt het werk daarna lastiger.',
     [('Wc ontstoppen', 'wc-ontstoppen'), ('Afvoer ontstoppen', 'verstopping')]),
    ('Doucheputje en gootsteen',
     'Blijft u in de douche in een laagje water staan, of ruikt het putje naar riool? Meestal zit er haar en zeep in het putje of in de buis erachter. Bij de gootsteen is het bijna altijd vet en etensresten in de sifon. We maken de afvoer schoon tot waar hij weer vrij is en zetten alles terug. U hoort ook wat u kunt doen om het de volgende keer te voorkomen.',
     [('Doucheputje ontstoppen', 'doucheputje-ontstoppen'), ('Gootsteen ontstoppen', 'gootsteen-ontstoppen')]),
    ('Daklekkage repareren',
     'Water dat bij regen langs de schoorsteen, een dakraam of de dakgoot naar binnen komt, wordt snel erger. Oorzaken zijn een verstopte goot, een losse aansluiting of een scheur in de dakbedekking. We zoeken de plek waar het water binnenkomt en maken die dicht. Bij een plat dak kijken we ook naar de afvoer, want water dat blijft staan vindt altijd een naad.',
     [('Daklekkage', 'daklekkage')]),
    ('Cv-ketel: storing, onderhoud en vervanging',
     'Geen warm water, een ketel die steeds op storing springt of druk die blijft zakken: we zoeken de oorzaak en repareren de ketel. Met een onderhoudsbeurt voorkomt u veel van deze storingen en verbruikt de ketel minder gas. Is repareren niet meer de moeite waard, dan bespreken we een nieuwe ketel en plaatsen die.',
     [('Reparatie', 'cv-ketel'), ('Onderhoud', 'cv-ketel-onderhoud'), ('Installatie', 'cv-ketel-installatie')]),
    ('Sanitair en waterleidingen',
     'Een nieuwe kraan, een hangend toilet, een wastafel of een douche: we sluiten het aan en controleren alle koppelingen op lekken. Bij een verbouwing van de badkamer of de keuken leggen we de waterleidingen en afvoeren opnieuw aan of verleggen we ze. In oudere huizen vervangen we dan ook leidingen die aan het einde van hun tijd zijn, zodat ze niet in de nieuwe muur gaan lekken.',
     [('Sanitair', 'kranen-sanitair')]),
]

LOKAAL_KOP = 'Loodgietersproblemen die we in Tiel vaak zien'
LOKAAL = [
    ('Verzakte afvoeren op rivierklei',
     'Tiel ligt aan de Waal op rivierklei. Die klei krimpt in een droge zomer en zwelt in een natte winter, en de leidingen in de grond bewegen mee. Zakt een afvoer een paar centimeter, dan blijft er water in staan en hoopt vuil zich op. U merkt dat aan een verstopping die na een paar maanden weer terug is.'),
    ('Tuinen die zakken in Passewaaij',
     'Passewaaij is vanaf 1995 gebouwd op lage grond aan de Linge, die is opgehoogd. De huizen staan op palen en blijven op hun plek, de tuin en de bestrating zakken. De afvoer zit vast aan het huis en ligt verderop in de zakkende grond. Bij de gevel kan hij daardoor knikken of losschieten.'),
    ('Oudere leidingen in Tiel-West en de binnenstad',
     'Tiel-West is van de jaren zestig en zeventig. In huizen uit die tijd zitten nog stalen of koperen waterleidingen met verbindingen die na al die jaren gaan lekken. In de binnenstad en in Drumpt staan oudere panden met afvoeren van gres of gietijzer, die kunnen scheuren of dichtgroeien met wortels.'),
    ('Vocht in kelder of kruipruimte',
     'Bij hoog water in de Waal komt er kwel onder de dijk door. In de wijken dicht bij de rivier staat er dan water in de kruipruimte. Dat is grondwater en geen lek. Twijfelt u, dan kijken we of het van een leiding komt of van buiten.'),
]
LOKAAL_SLOT = 'Lopen meerdere afvoeren steeds langzamer leeg, of komt dezelfde verstopping terug? Dan laat een inspectie van het riool zien of de buis verzakt, gescheurd of dichtgegroeid is. Daarna weet u of ontstoppen genoeg is of dat een stuk leiding vervangen moet worden.'

WIJKEN_TEKST = 'We komen in alle wijken van Tiel en in de dorpen van de gemeente.'
WIJKEN = [('Binnenstad', 'Oudere panden, vaak met winkels beneden en woningen erboven. Leidingen lopen hier door meerdere verdiepingen.'),
          ('Tiel-West', 'Rijtjeshuizen en flats uit de jaren zestig en zeventig, met leidingen en afvoeren van die leeftijd.'),
          ('Passewaaij', 'Woningen vanaf 1995 op opgehoogde grond. Het huis blijft staan, de tuin en de afvoer zakken.'),
          ('Drumpt', 'Een oud dorp dat in de stad is opgenomen, met huizen uit heel verschillende jaren naast elkaar.'),
          ('Westroijen', 'Bedrijfspanden, waar een verstopte afvoer of een lek het werk direct stillegt.')]

# (omschrijving, exclusief btw in euro, toelichting)
KOSTEN_KOP = 'Wat kost een loodgieter in Tiel?'
KOSTEN_INTRO = 'U hoort de prijs altijd voordat we beginnen. Hieronder staan de bedragen waar een klus mee begint, zonder en met btw.'
KOSTEN = [('Voorrijkosten', 45, ''), ('Starttarief', 149, 'vanaf'), ('Ontstoppen', 139, 'vanaf'), ('Lekdetectie', 389, 'vanaf'),
          ('Onderhoud cv-ketel', 115, 'vanaf'), ('Toeslag avond', 75, 'vanaf'), ('Toeslag weekend', 125, 'vanaf'), ('Toeslag spoed', 75, 'vanaf')]
KOSTEN_SLOT = 'De prijs hangt af van wat we aantreffen: hoe diep een verstopping zit, of een leiding bereikbaar is en welk materiaal nodig is. Bij grotere klussen krijgt u een vaste prijs. Pas na uw akkoord gaan we aan het werk.'

WAAROM_KOP = 'Waarom mensen in Tiel voor Ravenberg kiezen'
WAAROM = [('Sinds 1987', 'We doen dit werk al bijna veertig jaar.'),
          ('Dag en nacht bereikbaar', 'Ook in het weekend en op feestdagen krijgt u iemand aan de lijn.'),
          ('De prijs vooraf', 'U hoort wat het kost voordat de loodgieter begint.'),
          ('Een lokaal nummer', 'U belt een nummer uit Tiel, met het netnummer 0344.'),
          ('Werkbon met foto\u2019s', 'U ziet achteraf wat er aan de hand was en wat er gedaan is.'),
          ('Garantie op het werk', 'Tot zes maanden, afhankelijk van de klus.')]

RIOOL_KOP = 'Verstopt riool in Tiel: belt u ons of de gemeente?'
RIOOL = [
    'Het hoofdriool onder de straat is van de gemeente Tiel. De leiding op uw eigen terrein, tot aan de erfgrens, is van de eigenaar van het huis. Wie de verstopping moet oplossen, hangt dus af van waar hij zit.',
]
RIOOL_STAPPEN = [
    ('Huurt u de woning?', 'Bel dan eerst uw verhuurder of de woningcorporatie. Die is verantwoordelijk voor de riolering van het huis en bepaalt wie er komt.'),
    ('Hebben de buren ook last?', 'Loopt het water bij meerdere huizen niet weg, dan zit de verstopping waarschijnlijk in het riool van de gemeente.'),
    ('Kijk in het ontstoppingsputje', 'Bij veel huizen zit bij de erfgrens een putje of ontstoppingsstuk in de afvoer. Staat daar water in, dan zit de verstopping verderop, in de richting van de straat. Is het leeg, dan zit hij tussen het putje en uw huis.'),
    ('Verstopping in gemeentegrond', 'Meld het bij de bel- en herstellijn van de gemeente Tiel: 0344 63 71 11 of belherstel@tiel.nl.'),
    ('Verstopping op eigen terrein', 'Dan schakelt u zelf een loodgieter in. Bel ons, dan maken we de leiding vrij en zoeken we de oorzaak.'),
]
RIOOL_SLOT = 'De precieze stappen staan op de website van de gemeente: <a href="https://www.tiel.nl/verstopt-riool" rel="noopener">Verstopt riool, gemeente Tiel</a>. Weet u niet waar de verstopping zit? Bel ons, dan kijken we mee voordat u kosten maakt.'

META = 'Loodgieter in Tiel nodig? Ravenberg helpt bij lekkage, verstopping, sanitair en cv-storingen. Dag en nacht bereikbaar. Bel {tel}.'

# Werk in beeld: algemene foto's van het werk, bewust zonder plaatsnaam (het zijn geen klussen uit Tiel)
WERK_KOP = 'Ons werk in beeld'
WERK_INTRO = 'Zo ziet het werk van onze loodgieters eruit. De foto\u2019s zijn van klussen uit het hele land.'
WERK = [('werk-leiding', 'Lekkende koperen leiding', 'Een koppeling die losschiet, geeft in korte tijd veel water. Eerst de hoofdkraan dicht, dan repareren.'),
        ('werk-lekdetectie-2', 'Lek zoeken met een warmtecamera', 'Op het scherm is te zien waar het vocht in de muur zit, zonder dat er iets open hoeft.'),
        ('werk-doucheput', 'Doucheputje schoonmaken', 'Het rooster eruit en haar en zeepresten weg, tot het water weer doorloopt.'),
        ('werk-afvoer', 'Nieuwe afvoer in de grond', 'Een verzakte buis is vervangen, met een ontstoppingsstuk erbij voor later.'),
        ('werk-cvketel', 'Werk aan een cv-ketel', 'De aansluitingen onder de ketel worden nagelopen en waar nodig vervangen.'),
        ('werk-dak', 'Reparatie op een plat dak', 'Een scheur in de dakbedekking wordt dichtgemaakt voordat er meer water naar binnen komt.'),
        ('werk-wastafel', 'Afvoer van een wastafel', 'De sifon wordt opnieuw aangesloten en op lekken gecontroleerd.'),
        ('werk-ketelopen', 'Storing in een cv-ketel', 'De ketel gaat open om te zien welk onderdeel de storing geeft.'),
        ('werk-sifon', 'Verstopte gootsteen', 'De sifon gaat los, zodat vet en resten eruit kunnen.'),
        ('werk-leidingwerk', 'Nieuwe leidingen', 'Koperen leidingen worden aangesloten naast het expansievat.')]
