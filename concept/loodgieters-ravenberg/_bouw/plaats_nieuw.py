# Vaste opbouw van de plaatspagina's (19 dec 2026), afgeleid van de proefpagina Tiel.
# Per blok staan hier meerdere versies; bouw.py kiest er per plaats één, zodat twee plaatsen
# niet dezelfde tekst krijgen. {n} = plaatsnaam, {g} = gemeente, {t} = lokaal nummer.
# Alleen bevestigde feiten over Ravenberg: jarenlange ervaring (geen oprichtingsjaar noemen), dag en nacht bereikbaar, prijs vooraf,
# lokaal nummer, werkbon met foto's, garantie tot zes maanden afhankelijk van het werk.

INTRO = [
    'Een loodgieter in {n} nodig? Ravenberg Loodgieters staat 24/7 voor u klaar bij lekkages, verstoppingen en cv-storingen. Zowel particulieren als bedrijven kunnen bij ons terecht voor spoedreparaties, onderhoud en installatie. U weet vooraf wat de werkzaamheden kosten.',
    'Ravenberg Loodgieters is uw loodgieter in {n} voor lekkages, verstopte afvoeren en storingen aan de cv-ketel. Wij werken voor particulieren en bedrijven, bij spoed en op afspraak. Voordat we beginnen, hoort u wat de reparatie kost.',
    'Heeft u in {n} een lekkage, een verstopping of een cv-ketel die uitvalt? De gecertificeerde loodgieters van Ravenberg helpen u dag en nacht. Ook voor onderhoud, nieuw sanitair en leidingwerk kunt u bij ons terecht. De kosten bespreken we vooraf.',
    'Zoekt u een vakkundige loodgieter in {n}? Ravenberg Loodgieters verhelpt lekkages, ontstopt afvoeren en riolen en repareert cv-ketels. Particulieren en bedrijven bellen ons voor spoed, onderhoud en installatie. U krijgt vooraf een duidelijke prijs.',
    'In {n} staat Ravenberg Loodgieters voor u klaar, ook \u2019s nachts en in het weekend. Wij lossen lekkages, verstoppingen en cv-storingen op en plaatsen sanitair en leidingen. Wij werken al jaren voor particulieren en bedrijven, met een prijs die u vooraf kent.',
]

OMGEVING_KOP = ['Uw loodgieter in {n}', 'Loodgieter in {n} voor reparatie en onderhoud', 'Ravenberg, uw loodgieter in {n}', 'Een loodgieter in {n} voor elke klus', 'Loodgieterswerk in {n} door Ravenberg']
# Eerste tekstblok: twee alinea's, samen rond de honderd woorden; de eigen alinea van de plaats komt ervoor.
OMGEVING_TEKST = [
    ['Heeft u last van een lekkende waterleiding, een verstopte afvoer of een cv-ketel die niet meer werkt? Onze loodgieters helpen u bij uiteenlopende werkzaamheden in {n}, van het opsporen van verborgen lekkages tot het vervangen van sanitair en het aanleggen van nieuwe leidingen.',
     '{wijkzin}',
     'Vooraf bespreken we de oorzaak, de mogelijke oplossingen en de kosten. Pas na uw akkoord beginnen we met de werkzaamheden. Na afloop ontvangt u een werkbon met foto\u2019s en garantie op het uitgevoerde werk.'],
    ['Een leiding die lekt, een toilet dat niet doorspoelt of een woning zonder warm water: voor al het loodgieterswerk in {n} kunt u bij Ravenberg terecht. Onze loodgieters sporen lekkages op, ontstoppen afvoeren en riolen en onderhouden, repareren en vervangen cv-ketels.',
     '{wijkzin}',
     'De loodgieter stelt eerst vast waar het probleem vandaan komt. Daarna hoort u welke oplossing hij voorstelt en wat die kost. U beslist of we het werk uitvoeren. Het resultaat leggen we vast op een werkbon met foto\u2019s, en op de reparatie krijgt u garantie.'],
    ['Ravenberg Loodgieters werkt in {n} voor huiseigenaren, huurders, verenigingen van eigenaren en bedrijven. U schakelt ons in voor een spoedreparatie, voor onderhoud aan de cv-ketel en voor installatiewerk, zoals een nieuwe badkamer, een keukenaansluiting of het vervangen van oude leidingen.',
     '{wijkzin}',
     'U weet bij ons vooraf waar u aan toe bent. De loodgieter legt uit wat er aan de hand is, welke mogelijkheden er zijn en wat de kosten zijn. Na uw akkoord gaat hij aan het werk. Achteraf ontvangt u een werkbon met foto\u2019s en garantie op het werk.'],
    ['Loodgieterswerk vraagt om iemand die eerst de oorzaak zoekt en daarna pas repareert. Zo werken de gecertificeerde loodgieters van Ravenberg al jaren, ook in {n}. Wij verhelpen lekkages en verstoppingen, repareren cv-ketels en plaatsen kranen, toiletten en leidingen.',
     '{wijkzin}',
     'Aan de telefoon hoort u wanneer de loodgieter bij u kan zijn. Ter plekke bespreekt hij de oorzaak, de oplossing en de prijs. Pas als u akkoord bent, begint hij. U ontvangt een werkbon met foto\u2019s, en op het uitgevoerde werk zit garantie.'],
]
WIJKZIN = ['Of u nu in {w1} woont of in {w2}, wij stemmen onze werkzaamheden af op uw woning en installatie.',
           'Van {w1} tot {w2}: in elke wijk kijken we naar uw woning en de installatie die er ligt.',
           'In {w1}, {w2} en de andere wijken van {n} stemmen we het werk af op uw woning en installatie.']
WIJKZIN_ALG = ['Of u nu in een oudere woning woont of in een nieuwbouwhuis, wij stemmen onze werkzaamheden af op uw woning en installatie.',
               'Elke woning is anders. In een ouder huis liggen andere leidingen dan in nieuwbouw, en daar stemmen wij ons werk op af.',
               'Een oud huis vraagt om een andere aanpak dan een nieuwbouwwoning. Wij kijken naar uw woning en uw installatie.']
SPOED_KOP = ['Met spoed een loodgieter in {n} nodig?', 'Spoedloodgieter in {n} nodig?', 'Direct een loodgieter nodig in {n}?', 'Loodgieter met spoed nodig in {n}?', 'Spoedservice van onze loodgieter in {n}']
DIENSTEN_KOP = ['Onze loodgietersdiensten']
REVIEWS_KOP = ['Wat klanten over Ravenberg vertellen', 'Wat klanten zeggen', 'Ervaringen van klanten']
SLOT_KOP = ['Direct een loodgieter nodig?', 'Bel Ravenberg in {n}', 'Een afspraak maken in {n}?']

SPOED_TEKST = [
    'Een gesprongen leiding, een toilet dat overloopt of rioolwater dat omhoogkomt: bij zulke problemen telt elk uur. Hoe langer het water blijft lopen, hoe groter de schade aan vloeren, plafonds en meubels. In {n} kunt u ons daarom dag en nacht bellen, ook in het weekend en op feestdagen.',
    'Sommige problemen kunnen niet wachten tot de volgende ochtend. Lekt er water door het plafond, staat de keuken blank of valt de cv-ketel uit terwijl het vriest, dan wilt u direct iemand aan de lijn. In {n} kunt u ons ook \u2019s nachts en in het weekend bellen; er wordt altijd opgenomen.',
    'Water dat op de verkeerde plek terechtkomt, richt in korte tijd veel schade aan. Dat geldt voor een lekkende leiding in de meterkast en ook voor een afvoer waar het water uit terugkomt. Voor spoed in {n} zijn onze loodgieters daarom zeven dagen per week bereikbaar, overdag en \u2019s nachts.',
    'Bij een lekkage, een verstopt riool of een ketel die het midden in de winter opgeeft, heeft u snel een loodgieter nodig. In {n} belt u Ravenberg op elk moment van de dag. Er neemt altijd iemand op, ook \u2019s nachts, in het weekend en op feestdagen.',
    'Een spoedgeval herkent u meestal direct: er loopt water waar het niet hoort, de afvoer loopt over of er is geen verwarming meer. Wacht in dat geval niet af. Onze loodgieters zijn voor {n} dag en nacht bereikbaar, het hele jaar door.',
]
# tweede alinea van het spoedblok: wat de loodgieter doet
SPOED_TEKST2 = [
    'De loodgieter beperkt eerst de schade: hij stopt het water, maakt de afvoer vrij of stelt de ketel veilig. Daarna zoekt hij de oorzaak en bespreekt hij met u wat nodig is voor een definitief herstel en wat dat kost.',
    'Ook bij spoed hoort u de prijs voordat de loodgieter begint. Na afloop ontvangt u een werkbon met foto\u2019s. Is er daarna vervolgwerk nodig, zoals het vervangen van een stuk leiding, dan krijgt u daarvoor apart een prijs.',
    'Spoed betekent voor ons eerst de schade stoppen en daarna pas herstellen. De loodgieter sluit het water af of maakt de afvoer vrij, controleert of de situatie veilig is en bespreekt dan met u het verdere herstel.',
    'De loodgieter bekijkt de situatie, legt uit wat hij gaat doen en noemt het bedrag. Na uw akkoord begint hij. Wat er aan de hand was en wat er is gedaan, leest u terug op de werkbon met foto\u2019s.',
]
SPOED_LIJST = ['Een gesprongen of lekkende waterleiding', 'Water dat door het plafond of langs de muur komt', 'Een toilet dat overloopt',
               'Rioolwater dat omhoogkomt in de douche of de gootsteen', 'Een daklekkage tijdens regen', 'Een cv-ketel die uitvalt terwijl het vriest',
               'Een kraan die niet meer dicht wil', 'Een afvoer waar het water uit terugkomt', 'Een lek bij de meterkast']
SPOED_SLOT = [
    'Geef aan de telefoon uw postcode door en vertel wat er aan de hand is. U hoort dan wanneer we er kunnen zijn, welke toeslag er buiten werktijd geldt en wat u in de tussentijd zelf kunt doen. Bij een lek is dat de hoofdkraan dichtdraaien.',
    'Vertel aan de telefoon waar u woont en wat u ziet. We zeggen wanneer de loodgieter er kan zijn en welke toeslag er geldt. Lekt er water, draai dan intussen de hoofdkraan dicht.',
    'Aan de telefoon vragen we naar uw postcode en naar wat er gebeurt. U hoort eerlijk wanneer we kunnen komen en wat de toeslag buiten werktijd is. Lekt er water, sluit dan intussen de hoofdkraan.',
]

# Acht dienstenblokken: (kop-varianten, [(linktekst, dienstslug)], tekst-varianten)
DIENSTEN = [
    (['Lekkage opsporen en verhelpen', 'Lekkage in {n}', 'Een lek laten repareren', 'Lekkende leiding of kraan'],
     [('Lekkage', 'lekkage')],
     ['Een natte plek op het plafond, een kraan die blijft druppelen of een watermeter die doorloopt terwijl alle kranen dicht zijn: het zijn tekenen van een lek. Vaak zit de oorzaak in een oude verbinding, een leiding in de muur of de aansluiting van de douche. We zoeken uit waar het water vandaan komt, repareren het lek en controleren daarna of de leiding droog blijft. Sluit bij een lek altijd eerst de hoofdkraan.',
      'Water zoekt de makkelijkste weg. Een lek in de badkamer ziet u daardoor soms pas als vlek in de kamer eronder. We volgen het spoor terug naar de bron, of dat nu een koppeling, een leiding of een afvoer is. Daarna maken we het lek dicht en kijken we of er nog meer zwakke plekken zitten. Zet een emmer onder het lek en draai de hoofdkraan dicht tot we er zijn.',
      'Loopt uw watermeter terwijl niemand water gebruikt? Dan lekt er ergens een leiding, ook als u nog niets ziet. Andere tekenen zijn een muffe geur, bladderende verf of een hogere rekening. We sporen het lek op en repareren het. U hoort eerst wat er nodig is en wat het kost. Een klein lek verhelpen we daarna meestal in hetzelfde bezoek.',
      'Een lekkage begint vaak klein: een druppel bij een koppeling of een vochtige rand onder de wastafel. Wacht er niet mee, want hout, stucwerk en vloeren nemen het water op. We vervangen de kapotte koppeling of het stuk leiding en testen of alles weer dicht is. Bij water in de buurt van stopcontacten zet u eerst de stroom van die groep uit.']),
    (['Lekdetectie in {n}', 'Lekdetectie'],
     [('Lekdetectie', 'lekdetectie')],
     ['Soms ziet u wel de schade, maar niet het lek. Het water komt dan ergens anders tevoorschijn dan waar de leiding lekt, bijvoorbeeld onder de vloer of achter tegels. Bij lekdetectie zoeken we eerst de plek op voordat er iets wordt opengemaakt. Zo blijft de schade aan vloer en wand zo klein mogelijk en weet u vooraf wat er hersteld moet worden. Handig ook voor uw verzekeraar, die vaak wil weten wat de oorzaak was.',
      'Een vochtplek die steeds terugkomt, of een cv-ketel die elke week bijgevuld moet worden: dan lekt er iets op een plek waar u niet bij kunt. Met lekdetectie bepalen we waar, zodat alleen dat stukje vloer of muur open hoeft. U krijgt te horen wat we gevonden hebben en wat de reparatie inhoudt.',
      'Niet elk lek laat zich zien. Leidingen lopen door vloeren, wanden en kruipruimtes, en het water duikt meters verderop op. Daarom zoeken we eerst en breken we pas daarna. U weet dan waar het lek zit, wat de oorzaak is en hoeveel herstel er nodig is. Dat scheelt hakwerk en kosten.',
      'Twijfelt u of het vocht van een leiding komt of van buiten? Dat is precies waar lekdetectie voor dient. We sluiten uit wat het niet is en wijzen aan wat het wel is. Met die uitkomst kunt u ook bij uw verzekeraar of verhuurder terecht.']),
    (['Riool ontstoppen', 'Riool ontstoppen in {n}', 'Verstopt riool', 'Problemen met het riool'],
     [('Riool ontstoppen', 'riolering')],
     ['Borrelt het toilet als de wasmachine leegloopt, of lopen meerdere afvoeren tegelijk slecht door? Dan zit de verstopping meestal in het riool onder of rond het huis. We maken de leiding vrij en kijken waardoor hij dichtzat. Komt dezelfde verstopping telkens terug, dan is de buis vaak verzakt of gescheurd.',
      'Als het water op de begane grond omhoogkomt terwijl u boven doortrekt, zit het riool dicht. De oorzaak is meestal vet, doekjes of wortels die in de buis zijn gegroeid. We ontstoppen het riool en gaan na of de leiding zelf nog in orde is. Is hij verzakt, dan hoort u wat de opties zijn.',
      'Een rioollucht in huis, afvoeren die borrelen en water dat traag wegloopt: samen wijzen ze op een verstopping in het riool. We maken de leiding schoon tot aan de erfgrens. Blijkt de buis gebroken of verzakt, dan bespreken we of een stuk vervangen moet worden.',
      'Loopt het water in huis nergens meer goed weg, dan ligt het zelden aan één afvoer. Het probleem zit dan verderop, in de leiding naar de straat. We halen de verstopping weg en zoeken uit hoe hij is ontstaan, zodat u er niet over een paar maanden opnieuw mee zit.']),
    (['Afvoer ontstoppen', 'Verstopte afvoer', 'Afvoer verstopt in {n}'],
     [('Wc ontstoppen', 'wc-ontstoppen'), ('Afvoer ontstoppen', 'verstopping')],
     ['Loopt het water in één toilet, wastafel of afvoer niet weg, dan zit de verstopping dicht bij dat punt. In het toilet gaat het vaak om vochtige doekjes of te veel papier, in de keuken om vet dat in de buis is gestold. We halen de prop weg zonder de pot of de leiding te beschadigen. Gebruik liever geen chemische ontstopper: die tast oude buizen aan en maakt het werk daarna lastiger.',
      'Stijgt het water in de pot na het doortrekken? Trek dan niet nog een keer door, want dan loopt hij over. Meestal zit er iets vast in de bocht van het toilet of vlak erachter. We halen het weg en spoelen de leiding na. Voor een wastafel of afvoer in de keuken werkt het op dezelfde manier.',
      'Een verstopte wc of afvoer is het makkelijkst te verhelpen als u er op tijd bij bent. Wacht u te lang, dan drukt het water zich een weg naar een ander afvoerpunt. We maken de leiding vrij en vertellen wat erin zat. Vochtige doekjes, ook die waar doorspoelbaar op staat, zijn de meest voorkomende oorzaak.',
      'Borrelt de afvoer of loopt de wastafel steeds trager leeg? Dat is een verstopping in opbouw. We halen de aanslag en de prop eruit voordat het water helemaal blijft staan. Doe intussen geen kokend water of ontstopper in de afvoer: bij kunststof buizen kan dat de leiding vervormen.']),
    (['Doucheputje of gootsteen verstopt', 'Verstopte douche of gootsteen', 'Water blijft staan in douche of gootsteen'],
     [('Doucheputje ontstoppen', 'doucheputje-ontstoppen'), ('Gootsteen ontstoppen', 'gootsteen-ontstoppen')],
     ['Blijft u in de douche in een laagje water staan, of ruikt het putje naar riool? Meestal zit er haar en zeep in het putje of in de buis erachter. Bij de gootsteen is het bijna altijd vet en etensresten in de sifon. We maken de afvoer schoon tot waar hij weer vrij is en zetten alles terug. U hoort ook wat u kunt doen om het de volgende keer te voorkomen.',
      'Een doucheputje raakt langzaam vol met haar en zeepresten. Eerst loopt het water trager weg, later blijft het staan. We halen het putje leeg en maken de leiding erachter schoon. In de keuken doen we hetzelfde met de sifon onder de gootsteen, waar vet en koffiedik zich ophopen.',
      'Stinkt het doucheputje? Dan staat het waterslot droog of zit het vol aanslag. Loopt de gootsteen niet leeg? Dan zit de sifon of de buis in de muur dicht. Beide zijn goed te verhelpen. We maken de afvoer schoon en controleren of het water daarna vlot wegloopt.',
      'Vet dat warm de gootsteen in gaat, stolt een paar meter verder in de leiding. In de douche klit haar samen met zeepresten. We verwijderen de prop en spoelen de buis door. Een zeefje in het putje en vet in de afvalbak voorkomen de meeste van deze verstoppingen.']),
    (['Daklekkage repareren', 'Daklekkage in {n}', 'Lekkage aan dak of dakgoot', 'Water door het dak'],
     [('Daklekkage', 'daklekkage')],
     ['Water dat bij regen langs de schoorsteen, een dakraam of de dakgoot naar binnen komt, wordt snel erger. Oorzaken zijn een verstopte goot, een losse aansluiting of een scheur in de dakbedekking. We zoeken de plek waar het water binnenkomt en maken die dicht. Bij een plat dak kijken we ook naar de afvoer, want water dat blijft staan vindt altijd een naad.',
      'Een vlek op het plafond van de bovenste verdieping, die groter wordt na elke bui: dan lekt het dak of de goot. Vaak is een aansluiting rond de schoorsteen of een dakdoorvoer losgeraakt. We sporen de plek op en dichten hem. Zet intussen een emmer neer en haal spullen onder het lek weg.',
      'Dakgoten en regenpijpen raken vol met blad. Het water loopt dan over de rand en langs de gevel naar binnen. We maken de goot en de afvoer vrij en herstellen wat lek is. Bij een plat dak controleren we of het water naar de afvoer loopt en niet blijft staan.',
      'Een daklekkage zit zelden recht boven de vlek die u ziet. Water loopt eerst langs balken en folie voordat het ergens doorkomt. We zoeken daarom op het dak en eronder. Is de plek gevonden, dan maken we hem dicht en hoort u of er meer onderhoud nodig is.']),
    (['Cv-ketel in {n}', 'Uw cv-ketel'],
     [('Reparatie', 'cv-ketel'), ('Onderhoud', 'cv-ketel-onderhoud'), ('Installatie', 'cv-ketel-installatie')],
     ['Geen warm water, een ketel die steeds op storing springt of druk die blijft zakken: we zoeken de oorzaak en repareren de ketel. Met een onderhoudsbeurt voorkomt u veel van deze storingen en verbruikt de ketel minder gas. Is repareren niet meer de moeite waard, dan bespreken we een nieuwe ketel en plaatsen die.',
      'Valt de verwarming uit of blijft de douche koud? Kijk eerst naar de waterdruk op de ketel. Staat die onder de 1 bar, dan moet er water bij. Helpt dat niet of zakt de druk steeds terug, dan komen we kijken. We repareren storingen, doen het jaarlijkse onderhoud en vervangen ketels die op zijn.',
      'Een cv-ketel geeft een storing meestal aan met een code op het scherm. Noteer die als u belt, dat scheelt zoektijd. We verhelpen de storing en lopen de ketel na. Een ketel die elk jaar een beurt krijgt, gaat langer mee en valt minder vaak uit op het moment dat het koud is.',
      'Tikkende leidingen, radiatoren die niet warm worden of een ketel die aan- en uitslaat: het zijn klachten die we vaak horen. Soms is ontluchten of bijvullen genoeg, soms is er een onderdeel versleten. We zoeken het uit, repareren het en adviseren eerlijk wanneer vervangen verstandiger is.']),
    (['Sanitair en waterleidingen', 'Sanitair en leidingwerk', 'Kranen, toiletten en leidingwerk'],
     [('Sanitair', 'kranen-sanitair')],
     ['Een nieuwe kraan, een hangend toilet, een wastafel of een douche: we sluiten het aan en controleren alle koppelingen op lekken. Bij een verbouwing van de badkamer of de keuken leggen we de waterleidingen en afvoeren opnieuw aan of verleggen we ze. In oudere huizen vervangen we dan ook leidingen die aan het einde van hun tijd zijn, zodat ze niet in de nieuwe muur gaan lekken.',
      'Een kraan die blijft druppelen, een stortbak die doorloopt of een toilet dat loszit: het zijn kleine klussen die veel water kosten als u ze laat zitten. We repareren of vervangen ze. Voor een nieuwe badkamer of keuken leggen we de leidingen aan en sluiten we het sanitair aan.',
      'Wilt u een toilet vervangen, een extra wastafel of een buitenkraan? We plaatsen het en zorgen dat aanvoer en afvoer kloppen. Bij een verbouwing denken we mee over waar de leidingen het best kunnen lopen. Verouderde leidingen vervangen we op uw verzoek door nieuwe.',
      'Nieuw sanitair is pas goed als het goed is aangesloten. We monteren kranen, toiletten, wastafels en douches en testen elke koppeling. Moeten er leidingen worden verlegd of bijgelegd, dan doen we dat erbij. U hoort vooraf wat het werk inhoudt en wat het kost.']),
]

LOKAAL_KOP = ['Veelvoorkomende loodgietersproblemen in {n}', 'Loodgietersproblemen in {n} en hun oorzaak', 'Leidingen en afvoeren in {n}: dit gaat vaak mis']
LOKAAL_INTRO = ['De grond en de bouwjaren bepalen wat er met leidingen en afvoeren gebeurt.', 'Welke problemen een woning krijgt, hangt samen met de leidingen, de afvoer en eerdere verbouwingen.', 'Elke plaats heeft zijn eigen grond en zijn eigen soort huizen. Dat merkt u aan de leidingen.']
LOKAAL_SLOT = [
    'Lopen meerdere afvoeren steeds langzamer leeg, of komt dezelfde verstopping terug? Dan laat een inspectie van het riool zien of de buis verzakt, gescheurd of dichtgegroeid is. Daarna weet u of ontstoppen genoeg is of dat een stuk leiding vervangen moet worden.',
    'Keert een probleem steeds terug, dan zit de oorzaak meestal dieper dan de plek waar u het merkt. We kijken dan naar de leiding zelf: ligt hij nog goed, is hij heel en loopt hij af naar de straat? Pas dan weet u wat een blijvende oplossing is.',
    'Twijfelt u waar een probleem in uw huis vandaan komt? Bel ons, dan kijken we of het om slijtage gaat, om een verzakking of om iets wat eenvoudig te verhelpen is.',
]

WIJKEN_KOP = ['Loodgieterswerk in de wijken van {n}', 'Loodgieter in de wijken van {n}', 'In welke wijken van {n} werken wij?']
WIJKEN_TEKST = ['We komen in alle wijken van {n}.', 'In elke wijk van {n} kunt u ons bellen.', 'Van het centrum tot de buitenwijken: we werken in heel {n}.']

KOSTEN_KOP = ['Wat kost een loodgieter in {n}?', 'Kosten van een loodgieter in {n}', 'Tarieven voor loodgieterswerk in {n}']
# 21 dec: de klant wil de tarieven alleen op de tarievenpagina; op plaats- en wijkpagina's staat daarom geen bedrag meer
KOSTEN_INTRO_ZT = ['U hoort de prijs altijd voordat we beginnen. Onze tarieven staan op de tarievenpagina.',
                   'Geen rekening achteraf die u niet zag aankomen: u hoort eerst de prijs. De tarieven vindt u op onze tarievenpagina.',
                   'Wie een loodgieter belt, wil weten waar hij aan toe is. Daarom noemt de loodgieter de prijs van uw klus voordat hij start.',
                   'Over de kosten zijn we open. Onze tarieven staan op één pagina bij elkaar, en voor uw eigen klus krijgt u vooraf de prijs te horen.',
                   'De prijs voor uw situatie hoort u van de loodgieter, en pas na uw akkoord gaat hij aan het werk.',
                   'Wat uw klus kost, vertelt de loodgieter u ter plekke, voordat hij begint. De tarieven waar we mee rekenen, staan op de tarievenpagina.']
KOSTEN_INTRO = ['U hoort de prijs altijd voordat we beginnen. Hieronder staan de bedragen waar een klus mee begint, exclusief btw.', 'Dit zijn de bedragen waar we mee rekenen, exclusief btw. De prijs voor uw klus hoort u voordat de loodgieter begint.', 'Geen rekening achteraf die u niet zag aankomen: u hoort eerst de prijs. De bedragen waar een klus mee begint, staan hieronder, exclusief btw.']
KOSTEN = [('Voorrijkosten', 45, ''), ('Starttarief', 149, 'vanaf'), ('Ontstoppen', 139, 'vanaf'), ('Lekdetectie', 389, 'vanaf'),
          ('Onderhoud cv-ketel', 115, 'vanaf'), ('Toeslag avond', 75, 'vanaf'), ('Toeslag weekend', 125, 'vanaf'), ('Toeslag spoed', 75, 'vanaf')]
KOSTEN_SLOT = ['De prijs hangt af van wat we aantreffen: hoe diep een verstopping zit, of een leiding bereikbaar is en welk materiaal nodig is. Pas na uw akkoord gaan we aan het werk.',
               'Wat een klus kost, hangt af van de tijd en het materiaal. Daarom kijkt de loodgieter eerst en noemt hij dan de prijs. U beslist daarna of we beginnen.',
               'Elke klus is anders. Een leiding achter een wand kost meer tijd dan een koppeling onder het aanrecht. U hoort de prijs ter plekke, en bij groter werk krijgt u een vast bedrag. Zonder uw akkoord beginnen we niet.']

WAAROM_KOP = ['Waarom kiezen voor Ravenberg?']
# twee formuleringen per reden; de zin over het lokale nummer krijgt het netnummer mee ({net})
WAAROM = [(['Jarenlange ervaring', 'Meer dan 10 jaar ervaring'], ['We doen dit werk al meer dan tien jaar.', 'Ravenberg doet al jaren niets anders dan loodgieterswerk.']),
          (['Dag en nacht bereikbaar', '24/7 aan de telefoon'], ['Ook in het weekend en op feestdagen krijgt u iemand aan de lijn.', 'Ook midden in de nacht en op zondag neemt er iemand op.']),
          (['De prijs vooraf', 'Eerst de prijs, dan het werk'], ['U hoort wat het kost voordat de loodgieter begint.', 'De loodgieter noemt de prijs en begint pas na uw akkoord.']),
          (['Werkbon met foto\u2019s', 'U ziet wat er gedaan is'], ['Na afloop krijgt u een werkbon met foto\u2019s van de oorzaak en van het herstel.', 'Na afloop krijgt u een werkbon met foto\u2019s van het werk.']),
          (['Garantie op het werk', 'Garantie'], ['Tot zes maanden, afhankelijk van de klus.', 'Op ons werk zit garantie: tot zes maanden, afhankelijk van de klus.'])]

WERKWIJZE_KOP = ['Onze werkwijze']

WERK_KOP = ['Onze loodgieters aan het werk', 'Ons werk in beeld']
WERK_INTRO = ['Zo ziet het werk van onze loodgieters eruit. De foto\u2019s zijn van klussen uit het hele land.', 'Een indruk van het werk dat we doen. De foto\u2019s komen van klussen door heel Nederland.']
WERK = [('werk-leiding', 'Lekkende koperen leiding', 'Een koppeling die losschiet, geeft in korte tijd veel water. Eerst de hoofdkraan dicht, dan repareren.'),
        ('werk-lekdetectie-2', 'Een verborgen lek opsporen', 'Eerst de plek bepalen, dan pas openmaken.'),
        ('werk-doucheput', 'Doucheputje schoonmaken', 'Het rooster eruit en haar en zeepresten weg, tot het water weer doorloopt.'),
        ('werk-afvoer', 'Nieuwe afvoer in de grond', 'Een verzakte buis is vervangen, met een ontstoppingsstuk erbij voor later.'),
        ('werk-cvketel', 'Werk aan een cv-ketel', 'De aansluitingen onder de ketel worden nagelopen en waar nodig vervangen.'),
        ('werk-dak', 'Reparatie op een plat dak', 'Een scheur in de dakbedekking wordt dichtgemaakt voordat er meer water naar binnen komt.'),
        ('werk-wastafel', 'Afvoer van een wastafel', 'De sifon wordt opnieuw aangesloten en op lekken gecontroleerd.'),
        ('werk-ketelopen', 'Storing in een cv-ketel', 'De ketel gaat open om te zien welk onderdeel de storing geeft.'),
        ('werk-sifon', 'Verstopte gootsteen', 'De sifon gaat los, zodat vet en resten eruit kunnen.'),
        ('werk-leidingwerk', 'Nieuwe leidingen', 'Koperen leidingen worden aangesloten naast het expansievat.')]

# Verstopt riool: algemene regel. Alleen voor Tiel zijn de stappen en het nummer bij de gemeente nagelezen
# (zie pilot_tiel.py); voor andere gemeenten noemen we geen nummer en verwijzen we naar de gemeente zelf.
RIOOL_KOP = ['Van wie is het riool in {n}?', 'Verstopt riool in {n}: belt u ons of de gemeente?', 'Riool verstopt: wie lost het op?']
RIOOL_INTRO = ['Het hoofdriool onder de straat is van de gemeente {g}. De leiding op uw eigen terrein, tot aan de erfgrens, is van de eigenaar van het huis. Wie de verstopping moet oplossen, hangt dus af van waar hij zit.',
               'Tot aan de erfgrens is het riool van de eigenaar van het huis. Daarna is het van de gemeente {g}. Waar de verstopping zit, bepaalt dus wie hem moet verhelpen.',
               'De gemeente {g} beheert het riool onder de straat. Het stuk op uw eigen grond is van uzelf. Daarom is de eerste vraag bij een verstopt riool altijd: waar zit de verstopping?']
RIOOL_STAPPEN = [
    [('Huurt u de woning?', 'Bel dan eerst uw verhuurder of de woningcorporatie. Die bepaalt wie er komt.'),
     ('Hebben de buren ook last?', 'Loopt het water bij meerdere huizen niet weg, dan zit de verstopping waarschijnlijk in het riool van de gemeente.'),
     ('Kijk in het ontstoppingsputje', 'Bij veel huizen zit bij de erfgrens een putje in de afvoer. Is het leeg, dan zit de verstopping meestal op uw eigen terrein. Staat het vol, dan zit hij meestal in het riool van de gemeente.'),
     ('Verstopping bij de gemeente', 'Meld het bij de gemeente {g}. Op de website van de gemeente staat hoe u dat doet.'),
     ('Verstopping op eigen terrein', 'Dan schakelt u zelf een loodgieter in. Bel ons, dan maken we de leiding vrij en zoeken we de oorzaak.')],
    [('Bent u huurder?', 'Meld de verstopping dan bij uw verhuurder. Die is verantwoordelijk voor de riolering van de woning.'),
     ('Zoek het ontstoppingsputje', 'Dat ligt meestal op de grens van uw perceel. Een leeg putje wijst op een verstopping op uw eigen terrein, een vol putje op een verstopping in het riool van de gemeente.'),
     ('Vraag het de buren', 'Hebben zij hetzelfde probleem, dan ligt het vrijwel zeker aan het riool onder de straat.'),
     ('Ligt het aan het riool van de gemeente?', 'Geef het door aan de gemeente {g}. Hoe u een melding doet, staat op de website van de gemeente.'),
     ('Ligt het op uw eigen grond?', 'Dan is het aan u als eigenaar. Bel ons, dan ontstoppen we de leiding en kijken we waardoor hij dichtzat.')],
]
RIOOL_SLOT = ['Weet u niet waar de verstopping zit? Bel ons, dan helpen we u aan de telefoon uitzoeken aan welke kant van de erfgrens het zit.', 'Twijfelt u aan welke kant van de erfgrens de verstopping zit? Bel ons, dan helpen we u dat eerst uit te zoeken.']

BUURT_KOP = ['Loodgieter in de buurt van {n}', 'Ook in de plaatsen rond {n}', 'Loodgieter in de omgeving']
VRAGEN_KOP = ['Veelgestelde vragen in {n}']

META = ['Loodgieter in {n} nodig? Ravenberg helpt bij lekkage, verstopping, sanitair en cv-storingen. Dag en nacht bereikbaar. Bel {t}.',
        'Loodgieter {n}: hulp bij lekkage, verstopte afvoer, riool en cv-ketel. 24/7 bereikbaar, prijs vooraf. Bel {t}.',
        'Zoekt u een loodgieter in {n}? Ravenberg komt voor lekkage, verstopping en cv-storing. Dag en nacht bereikbaar via {t}.']

# Dorpen krijgen een kortere pagina (richtlijn klant: 1.000 tot 1.300 woorden): vier compacte dienstenblokken.
DIENSTEN_KORT = [
    (['Lekkage en lekdetectie', 'Lekkage in {n}', 'Een lek laten opsporen en repareren'],
     [('Lekkage', 'lekkage'), ('Lekdetectie', 'lekdetectie'), ('Daklekkage', 'daklekkage')],
     ['Een natte plek, een druppelende koppeling of een watermeter die doorloopt: we zoeken waar het water vandaan komt en repareren het lek. Ziet u wel schade maar geen lek, dan sporen we de plek eerst op voordat er iets opengaat. Draai bij een lek de hoofdkraan dicht.',
      'Water komt vaak ergens anders tevoorschijn dan waar het lekt. We volgen het spoor terug naar de leiding, het dak of de afvoer en maken het lek dicht. Bij een verborgen lek zoeken we eerst en breken we pas daarna, zodat de schade klein blijft.',
      'Of het nu om een leiding, een kraan of het dak gaat: bij een lek telt elk uur. We repareren wat lek is en kijken of er meer zwakke plekken zitten. Is het lek niet te zien, dan zoeken we het op met lekdetectie.']),
    (['Riool, wc en afvoer ontstoppen', 'Verstopping in {n}', 'Ontstoppen van riool en afvoer'],
     [('Riool ontstoppen', 'riolering'), ('Wc ontstoppen', 'wc-ontstoppen'), ('Afvoer ontstoppen', 'verstopping'), ('Doucheputje', 'doucheputje-ontstoppen'), ('Gootsteen', 'gootsteen-ontstoppen')],
     ['Loopt het water in één afvoer niet weg, dan zit de verstopping dicht bij dat punt. Lopen meerdere afvoeren slecht door of borrelt het toilet, dan zit hij in het riool. We maken de leiding vrij en kijken waardoor hij dichtzat. Gebruik liever geen chemische ontstopper.',
      'Een toilet dat volloopt, een douche waar het water blijft staan of een gootsteen die niet leegloopt: we halen de prop weg en spoelen de leiding na. Komt de verstopping steeds terug, dan kijken we of de buis verzakt of gescheurd is.',
      'Vet, haar en vochtige doekjes zijn de meest voorkomende oorzaken van een verstopping. We ontstoppen het toilet, de afvoer of het riool en vertellen wat erin zat. Bij een verstopping in het riool zoeken we ook uit of de leiding zelf nog goed ligt.']),
    (['Cv-ketel: storing en onderhoud', 'Cv-ketel in {n}', 'Reparatie en onderhoud van de cv-ketel'],
     [('Reparatie', 'cv-ketel'), ('Onderhoud', 'cv-ketel-onderhoud'), ('Installatie', 'cv-ketel-installatie')],
     ['Geen warm water of een ketel die op storing springt? We zoeken de oorzaak en repareren de ketel. Met een jaarlijkse beurt voorkomt u veel storingen. Is de ketel op, dan bespreken we een nieuwe en plaatsen die.',
      'Zakt de druk steeds weg of worden de radiatoren niet warm, dan komen we kijken. We verhelpen storingen, doen het onderhoud en vervangen ketels die niet meer te repareren zijn. Noteer de storingscode als u belt.',
      'Een cv-ketel die uitvalt, merkt u meteen aan de douche en de verwarming. We repareren hem en lopen de ketel na. Onderhoud en een nieuwe ketel plaatsen doen we ook.']),
    (['Sanitair en leidingwerk', 'Kranen, toiletten en leidingen', 'Sanitair in {n}'],
     [('Sanitair', 'kranen-sanitair')],
     ['Een nieuwe kraan, een toilet of een wastafel: we sluiten het aan en controleren de koppelingen. Bij een verbouwing leggen we de waterleidingen en afvoeren aan of verleggen we ze.',
      'Een druppelende kraan of een stortbak die doorloopt, kost meer water dan u denkt. We repareren of vervangen ze. Ook voor nieuw sanitair en leidingwerk bij een verbouwing kunt u ons bellen.',
      'We plaatsen kranen, toiletten, wastafels en douches en testen elke aansluiting. Moeten er leidingen worden bijgelegd of vervangen, dan doen we dat erbij.']),
]

# Wat de grondsoort met leidingen doet: komt onder de lokale tekst als die grondsoort daarin genoemd wordt.
GROND_LEIDING = [
    (r'\b(rivierklei|zeeklei|klei|kleigrond|komgrond)\b', ['Klei krimpt in een droge zomer en zwelt in een natte winter. Leidingen in de grond bewegen mee, en een afvoer die een paar centimeter zakt, slibt sneller dicht.',
                                                               'Kleigrond werkt: hij krimpt bij droogte en zwelt bij regen. Een afvoer in de grond kan daardoor verzakken, wat u merkt aan een verstopping die steeds terugkomt.']),
    (r'\b(veen|veengrond|laagveen|hoogveen)\b', ['Veen zakt langzaam in. Een huis op palen blijft staan, maar de afvoer buiten zakt mee met de grond en kan bij de gevel knikken of losschieten.',
                                                          'Op veen daalt de bodem elk jaar een beetje. Leidingen en afvoeren in de tuin dalen mee, terwijl een huis op palen blijft staan. Bij de gevel ontstaat dan spanning op de buis.']),
    (r'\b(zand|zandgrond|zandrug|zandhoogte|zandkop|dekzand|stuwwal|duinzand)\b', ['Zandgrond is stabiel. Leidingen blijven er goed liggen, maar boomwortels vinden makkelijk de naden van een oud riool en groeien de buis in.',
                                                                    'Op zand verzakt een leiding niet snel. Verstoppingen in het riool komen hier vaker door wortels die via een naad de buis in groeien.']),
    (r'\b(löss|helling|hellingen)\b', ['Op hellingen stroomt regenwater snel naar het laagste punt. Putten en afvoeren onderaan krijgen dan in korte tijd veel water te verwerken.']),
]

# Extra varianten (19 dec, laat): minder gelijke pagina's. Variant 1 van INTRO en OMGEVING_TEKST blijft de tekst van de klant voor Arnhem.
import json as _json, os as _os
_hier = _os.path.dirname(_os.path.abspath(__file__))
_X = _json.load(open(_os.path.join(_hier, 'varianten_extra.json'), encoding='utf-8'))
DIENSTEN = [(k, l, t + _X['DIENSTEN'][i]) for i, (k, l, t) in enumerate(DIENSTEN)]
for _naam in ('INTRO', 'OMGEVING_TEKST', 'WIJKZIN', 'WIJKZIN_ALG', 'SPOED_TEKST', 'SPOED_TEKST2', 'KOSTEN_INTRO', 'KOSTEN_SLOT'):
    globals()[_naam] = globals()[_naam] + _X[_naam]
# Algemene probleemblokken voor plaatsen zonder eigen stadstekst: per pagina drie, gekozen op de plaats
_P = _json.load(open(_os.path.join(_hier, 'problemen_algemeen.json'), encoding='utf-8'))
PROB_INLEIDING, PROBLEMEN = _P['inleiding'], _P['problemen']
