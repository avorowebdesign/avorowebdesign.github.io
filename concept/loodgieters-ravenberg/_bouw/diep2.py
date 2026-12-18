# Verdieping per dienst, deel 2. Zelfde opbouw als diep1.py.
DIEP2 = {
 'boiler': [
  ('Welk soort boiler hebt u?', 'De klacht en de oplossing verschillen per type.', [
   ('Elektrische boiler', 'Een geïsoleerd vat met een verwarmingselement. Hij warmt meestal \'s nachts op en houdt het water op temperatuur. Is het vat leeg, dan duurt het uren voor er weer warm water is. Komt in flats en in huizen zonder gas het meest voor.'),
   ('Close-in boiler', 'Het kleine vat in het keukenkastje, voor direct warm water bij het aanrecht. Tien tot vijftien liter. Gaat korter mee dan een grote boiler en is bij een lek meestal aan vervanging toe.'),
   ('Boiler bij de cv of warmtepomp', 'Een voorraadvat dat door de ketel of warmtepomp wordt verwarmd. Krijgt u geen warm water terwijl de verwarming het doet, dan zit het vaak in de klep of de sensor en niet in het vat.')]),
  ('Wat er stuk gaat', 'Een boiler heeft weinig onderdelen. Deze vier doen het werk.', [
   ('Het element', 'Het verwarmingselement raakt bedekt met kalk en brandt op den duur door. U merkt het aan lauw water of aan een aardlekschakelaar die uitslaat. Vervangen kan, zolang het vat zelf goed is.'),
   ('De thermostaat', 'Regelt de temperatuur. Als hij defect is, wordt het water te heet of blijft het koud. Een klein onderdeel dat snel te wisselen is.'),
   ('De anode', 'Een staaf in het vat die zich opoffert om roest te voorkomen. Is hij op, dan gaat het vat zelf roesten. Bij onderhoud kijken we hoeveel er nog van over is.'),
   ('De inlaatcombinatie', 'De kraan met overstort onder de boiler. Dat hij druppelt tijdens het opwarmen is normaal: water zet uit. Druppelt hij de hele dag, dan is hij versleten of is de waterdruk te hoog.')]),
  ('Veilig warm water', 'Twee punten waar we bij elke boiler op letten.', [
   ('Zestig graden', 'Stel de boiler niet lager in dan 60 graden. In lauw water dat lang stilstaat kan legionella groeien. Bent u weken weg geweest, laat de boiler dan eerst volledig opwarmen en spoel de kranen door.'),
   ('Druk', 'Een boiler is een drukvat. De inlaatcombinatie laat overdruk weg. Dop de overstort nooit af en hang er geen dichte slang aan. Zit het ventiel vast door kalk, dan moet het vervangen worden.')]),
  ('Repareren of een nieuwe?', 'Zo wegen we het met u af.', [
   ('Levensduur', 'Een elektrische boiler gaat tien tot vijftien jaar mee, in een gebied met hard water korter. Een element of thermostaat vervangen loont bij een vat dat verder gezond is.'),
   ('Lek uit het vat', 'Komt er water uit de mantel of onderkant en niet uit een aansluiting, dan is het vat doorgeroest. Dat is niet te repareren. Sluit het water en de stroom af en bel.'),
   ('De juiste maat', 'Een te kleine boiler is halverwege de tweede douche leeg. Een te grote verwarmt water dat u niet gebruikt. We kijken naar het aantal bewoners en naar of u een bad hebt.')]),
 ],
 'wc-ontstoppen': [
  ('Waar zit de prop?', 'In de pot, in de leiding erachter of in het riool. Het verschil merkt u zelf.', [
   ('In de pot', 'Alleen deze wc doet het niet. Alle andere afvoeren lopen goed. De prop zit in de bocht van de pot of vlak erna. Dit is de verstopping die u met een ontstopper vaak zelf loskrijgt.'),
   ('In de leiding', 'Het borrelt in de wc als de wasmachine pompt of iemand doucht. De wc deelt een leiding met andere afvoeren en die zit deels dicht. Hier is een veer of hoge druk voor nodig.'),
   ('In het riool', 'De wc beneden loopt over en de wc boven werkt gewoon. Of er komt water omhoog in de doucheput op de begane grond. Dan zit het in de leiding naar de straat. Gebruik boven geen water tot het is opgelost.')]),
  ('Wat we uit wc\'s halen', 'Papier is zelden het probleem. Dit wel.', [
   ('Vochtige doekjes', 'Ook de soorten waarop staat dat ze door de wc mogen. Ze vallen niet uit elkaar zoals papier en vormen een streng die achter elke rand blijft haken.'),
   ('Voorwerpen', 'Wc-blokhouders, speelgoed, een tandenborstel, een luchtverfrisser. Ze blijven klem in de bocht en vangen daar al het papier op. Met een ontstopper duwt u ze alleen vaster.'),
   ('Kattengrit en vet', 'Grit klontert tot een steenharde massa in de leiding. Frituurvet stolt zodra het koud wordt. Beide horen in de afvalbak.')]),
  ('Eén toilet, en nu?', 'Tot de loodgieter er is, kunt u zo verder.', [
   ('Overlopen voorkomen', 'Draai het stopkraantje naast de wc dicht en trek niet meer door. Staat het water tot de rand, schep dan een deel in een emmer voordat u gaat pompen.'),
   ('Goed pompen', 'Gebruik een ontstopper met een uitstekende kraag, die sluit de afvoer van een wc af. Een platte gootsteenontstopper doet dat niet. De kop moet onder water staan. Pomp rustig en trek met kracht terug.'),
   ('Wanneer stoppen', 'Zakt het water na een paar pogingen niet, of komt het elders in huis omhoog, stop dan. De prop zit dieper en harder duwen helpt niet.')]),
  ('Als het steeds terugkomt', 'Twee keer per jaar een verstopte wc is geen pech meer.', [
   ('Te weinig spoelwater', 'Een spaarknop of een oude bak die slecht vult, geeft te weinig water om alles tot het riool te brengen. Het blijft halverwege liggen. We controleren hoeveel water de bak echt geeft.'),
   ('Urinesteen en aanslag', 'In de leiding achter de wc groeit een harde, ruwe laag. Papier haakt eraan vast. Onder hoge druk met een freeskop halen we die laag weg.'),
   ('De leiding zelf', 'Een verzakking of ingegroeide wortels houden papier tegen. Met een camera ziet u het zelf. Daarna weet u of reinigen genoeg is of dat er een stuk hersteld moet worden.')]),
 ],
 'doucheputje-ontstoppen': [
  ('Hoe werkt een doucheputje?', 'Wie het principe kent, maakt het zelf schoon.', [
   ('Het waterslot', 'In elk putje blijft een laagje water staan. Dat sluit de leiding af, zodat rioollucht niet naar boven komt. Is dat water weg of vervuild, dan ruikt u het.'),
   ('Klokputje', 'Het klassieke ronde putje met een omgekeerde beker in het midden. Rooster eraf, beker eruit trekken, schoonmaken, terugzetten. De beker moet er weer in, anders hebt u geen waterslot.'),
   ('Douchegoot', 'Een lange smalle goot met een sifon aan één kant of in het midden. Het rooster licht u eruit. Het sifondeel kunt u er meestal uit trekken of draaien. Haar verzamelt zich over de hele lengte.')]),
  ('Wat er in zit', 'De prop in een douche is bijna altijd dezelfde mix.', [
   ('Haar', 'Haar spoelt niet weg. Het blijft achter het rooster en in de eerste bocht hangen en vangt daar de rest op.'),
   ('Zeep en verzorgingsproducten', 'Zeepresten, conditioner en scrub hechten aan het haar en aan de wand van de buis. Samen met kalk wordt het een grijze, taaie laag.'),
   ('Zand en bouwstof', 'Na een strandvakantie of een verbouwing ligt er zand of tegellijm in de sifon. Dat spoelt niet weg en moet eruit geschept worden.')]),
  ('Loopt het traag zonder prop?', 'Soms is het putje schoon en blijft het water toch staan.', [
   ('Te weinig afschot', 'De leiding onder de vloer hoort af te lopen. In een verbouwde badkamer ligt hij soms bijna vlak, omdat er geen hoogte was. Het water loopt dan langzamer weg dan de douche het aanvoert.'),
   ('Te veel water', 'Een regendouche geeft tot twee keer zoveel water als een gewone douchekop. Een afvoer van veertig millimeter kan dat niet altijd aan. Een spaarzamere kop of een grotere afvoer lost het op.'),
   ('Geen lucht', 'Een afvoer heeft lucht nodig om te stromen. Zonder ontluchting trekt het water vacuüm en klokt het weg. U hoort dat. Een beluchter in de leiding verhelpt het.')]),
  ('Vloer en onderburen', 'Een putje dat overloopt geeft schade op plekken die u niet ziet.', [
   ('Kitnaden', 'Staat het water in de douche hoog, dan komt het boven de naad tussen vloer en wand. Is die kit niet meer goed, dan loopt het erachter.'),
   ('Houten vloeren', 'In een bovenwoning zit onder de douche een houten vloer en daaronder het plafond van de buren. Een lekkende sifon geeft daar eerder een vlek dan bij u.'),
   ('Na het ontstoppen', 'We laten de douche een paar minuten vol lopen en controleren of de aansluitingen droog blijven. Dat hoort bij de klus.')]),
 ],
 'gootsteen-ontstoppen': [
  ('Zo zit de afvoer onder uw aanrecht', 'Drie onderdelen, en elk kan dichtzitten.', [
   ('De sifon', 'De bocht of beker direct onder de spoelbak. Hij houdt water vast tegen de rioollucht en vangt alles op wat zwaar is: koffiedik, rijst, een theelepel. Losdraaien kan met de hand. Zet er een emmer onder.'),
   ('De muurbuis', 'Het stuk van de sifon naar de wand en verder. Hier stolt vet. Van buiten ziet u niets. Dit stuk is met een korte veer vanuit het kastje te bereiken.'),
   ('De aansluiting van de vaatwasser', 'De slang van de vaatwasser komt op de sifon uit. Zit daar een prop, dan pompt de machine zijn water de spoelbak in. Dat lijkt een verstopte gootsteen, maar het zit in dat ene aansluitstuk.')]),
  ('Vet: het echte probleem', 'Negen van de tien keukenverstoppingen bestaan uit vet.', [
   ('Hoe het ontstaat', 'Warm vet is vloeibaar en spoelt weg. Een meter verder is de buis koud en stolt het tegen de wand. Elke afwas legt er een laagje op. Na een paar jaar is er van de buis een rietje over.'),
   ('Waarom heet water alleen niet genoeg is', 'Heet water smelt de bovenste laag en neemt die mee. Bij een beginnende verstopping loopt de afvoer daarna weer even door. Verderop koelt het water af en zet het vet zich opnieuw vast, nu op een plek waar u niet bij kunt.'),
   ('Wat wel werkt', 'De laag mechanisch van de wand halen. Met een veer boort u een gang door het vet. Met hoge druk gaat de hele laag eraf. Het eerste houdt weken, het tweede jaren.')]),
  ('Flat of bovenwoning', 'In een gestapelde woning is uw keukenafvoer niet alleen van u.', [
   ('De standleiding', 'Alle keukens boven elkaar lozen op één verticale leiding. Vet van alle verdiepingen komt daarin samen. Onderaan, waar de leiding de bocht maakt, loopt hij het eerst dicht.'),
   ('Hoe u het merkt', 'Er komt water omhoog in uw spoelbak terwijl u niets doet. Of het borrelt als de bovenburen afwassen. Uw eigen sifon schoonmaken verandert daar niets aan.'),
   ('Wie belt u?', 'De standleiding is gezamenlijk. Meld het bij de VvE of de verhuurder. Die geeft opdracht om de hele leiding te reinigen. Dat is voor iedereen goedkoper dan per woning doorprikken.')]),
  ('Zelf de sifon schoonmaken', 'Tien minuten werk, en vaak is het daarmee opgelost.', [
   ('Voorbereiden', 'Haal het kastje leeg en zet een emmer of teiltje onder de sifon. Leg een oude handdoek neer. Hebt u net ontstopper gebruikt, doe dit dan niet zelf.'),
   ('Losdraaien en legen', 'Draai de wartels met de hand los, tegen de klok in. Laat het water in de emmer lopen en haal de inhoud eruit. Spoel de delen schoon onder een andere kraan of buiten.'),
   ('Terugzetten', 'Controleer of de rubberen ringen op hun plek zitten en draai de wartels handvast aan. Laat de kraan lopen en voel of alles droog blijft. Loopt het nog steeds traag, dan zit de prop voorbij de muur.')]),
 ],
 'daklekkage': [
  ('Waar lekt een dak?', 'Zelden midden in het vlak. Bijna altijd bij een onderbreking.', [
   ('Schoorsteen en opgaand werk', 'Waar het dak tegen een schoorsteen of muur aan komt, zit lood of zink. Dat scheurt na tientallen jaren of laat los uit de voeg. Water loopt erachter langs naar binnen.'),
   ('Doorvoeren', 'Ventilatiepijpen, de rookgasafvoer van de ketel, dakramen, de kabels van zonnepanelen. Elk gat in het dak heeft een manchet of een kraag. Die verouderen sneller dan het dak zelf.'),
   ('Goten en afvoeren', 'Een verstopte goot of een dichte afvoer op een plat dak laat water staan. Het zoekt dan een weg over de rand of door een naad. Soms is schoonmaken de hele reparatie.')]),
  ('Plat dak of schuin dak', 'De oorzaken en de aanpak zijn anders.', [
   ('Plat dak', 'Bitumen gaat twintig tot dertig jaar mee, kunststof en rubber dakbedekking vaak langer. Slijtage begint bij de randen, de hoeken en rond de afvoer. Blazen en plassen die blijven staan zijn een waarschuwing.'),
   ('Schuin dak', 'Pannen gaan heel lang mee. Wat eerder opgeeft is wat eromheen zit: het lood, de nokvorsten, de kilgoot. Na een storm ligt er soms één pan scheef en dat is genoeg.'),
   ('Oude daken zonder folie', 'Onder de pannen van een vooroorlogs huis ligt hout en geen waterkerende laag. Stuifsneeuw en slagregen komen er bij harde wind doorheen. Dat is geen gat, maar het geeft wel vocht.')]),
  ('Is het wel het dak?', 'Een natte plek onder het dak heeft niet altijd met regen te maken.', [
   ('Condens', 'Warme, vochtige lucht uit huis slaat neer tegen een koud dakbeschot. U ziet druppels of zwarte plekken, vooral in de winter en ook als het droog is. Beter ventileren of isoleren lost dat op.'),
   ('Een leiding', 'Op zolder lopen vaak waterleidingen, cv-leidingen en de afvoer van de ketel. Een lek daarin geeft dezelfde vlek. Lekt het ook als het dagen droog is, dan kijken we daar eerst.'),
   ('De gevel', 'Slagregen op een poreuze muur of een slechte voeg trekt naar binnen en komt onder de dakrand uit. De plek zit dan aan de kant waar de wind vandaan komt.')]),
  ('Wat u doet bij storm en regen', 'Veiligheid eerst, het dak komt daarna.', [
   ('Binnen', 'Vang het water op, verplaats spullen en prik een bol plafond op het laagste punt door met een emmer eronder. Schakel de stroom uit als water bij een lamp of stopcontact komt.'),
   ('Niet het dak op', 'Een nat dak is glad en bij wind onvoorspelbaar. Laat het aan iemand met valbeveiliging. Vanaf zolder kunt u vaak al zien waar het binnenkomt. Maak daar een foto van.'),
   ('Tijdelijk dicht', 'Bij aanhoudende regen dekken we de plek eerst af. De blijvende reparatie doen we op een droog dak, want lijm en brandwerk hechten niet op een natte ondergrond.')]),
 ],
 'cv-ketel-onderhoud': [
  ('Wat we bij een beurt doen', 'Een onderhoudsbeurt is meer dan stofzuigen onder de kap.', [
   ('Reinigen', 'We maken de brander en de warmtewisselaar schoon. Daar zet verbrandingsresidu zich af, en elke millimeter kost rendement. De sifon voor het condenswater spoelen we door. Als die dichtslibt, loopt de ketel vol.'),
   ('Meten', 'Met een meter in de rookgasafvoer controleren we de verbranding: hoeveel zuurstof, hoeveel koolmonoxide. Die waarden vertellen of de ketel veilig en zuinig brandt. Zo nodig stellen we hem bij.'),
   ('Controleren', 'Waterdruk, voordruk van het expansievat, de werking van de pomp en de driewegklep, de afdichtingen en de rookgasafvoer tot aan het dak of de gevel. Wat we vinden, hoort u.')]),
  ('Waarom het loont', 'Onderhoud kost geld. Dit krijgt u ervoor terug.', [
   ('Minder storingen', 'De meeste winterstoringen komen van onderdelen die al maanden vervuild of versleten waren. Bij een beurt in het najaar vangen we die voordat het koud wordt.'),
   ('Lager verbruik', 'Een vervuilde warmtewisselaar geeft zijn warmte slechter af aan het water. De ketel stookt langer voor dezelfde temperatuur. Schoon brandt zuiniger.'),
   ('Veiligheid en garantie', 'Een slechte verbranding of een lekke afvoer kan koolmonoxide geven. Dat meet u niet zelf. Veel fabrikanten stellen periodiek onderhoud bovendien als voorwaarde voor de garantie.')]),
  ('Hoe vaak, en wanneer?', 'Er is geen wettelijke termijn voor eigenaren. Dit is wat verstandig is.', [
   ('De richtlijn', 'Fabrikanten raden elke één tot twee jaar aan. Een nieuwe ketel kan met tweejaarlijks toe. Boven de tien jaar, of bij intensief gebruik, is jaarlijks verstandiger.'),
   ('Het beste moment', 'Het voorjaar en de zomer. De ketel hoeft dan niet te stoken, en u zit niet in de drukte van de eerste koude week waarin iedereen tegelijk belt.'),
   ('Huurders', 'In een huurwoning is de ketel van de verhuurder. Die regelt en betaalt het onderhoud. U zorgt dat de monteur erbij kan en meldt storingen op tijd.')]),
  ('Wat u er zelf van merkt', 'Signalen dat de ketel een beurt nodig heeft, ook als hij het nog doet.', [
   ('Geluid', 'Tikken, borrelen of een fluittoon. Lucht in het systeem, kalk in de warmtewisselaar of een pomp die slijt.'),
   ('Warm water', 'Het duurt langer voor het warm wordt, of de temperatuur schommelt onder de douche. De platenwisselaar voor het tapwater slibt dicht met kalk.'),
   ('Druk', 'U moet vaker bijvullen dan een of twee keer per jaar. Er lekt ergens water weg of het expansievat houdt geen druk meer vast.')]),
 ],
 'cv-ketel-installatie': [
  ('De juiste ketel kiezen', 'Twee getallen bepalen of een ketel bij uw huis past.', [
   ('Warm water', 'De CW-klasse zegt hoeveel warm water de ketel per minuut levert. Voor één douche is CW3 of CW4 genoeg. Hebt u een bad, een regendouche of twee badkamers, dan komt u bij CW5 of CW6 uit.'),
   ('Vermogen', 'Het vermogen voor verwarmen hangt af van de grootte en de isolatie van het huis. Een te zware ketel schakelt steeds aan en uit en slijt daardoor sneller. Bij een goed geïsoleerd huis is minder nodig dan u denkt.'),
   ('Regeling', 'Een modulerende thermostaat laat de ketel zachter branden in plaats van aan en uit te gaan. Dat geeft een gelijkmatiger temperatuur en een lager verbruik. We sluiten hem aan en stellen hem in.')]),
  ('Hoe de dag verloopt', 'Een ketel wisselen op dezelfde plek is meestal in één dag klaar.', [
   ('Afkoppelen', 'We tappen de installatie af, koppelen gas, water en stroom los en halen de oude ketel weg. Die voeren we af.'),
   ('Spoelen', 'Oude leidingen en radiatoren zitten vol zwart slib. Dat spoelen we eruit voordat de nieuwe ketel erop gaat. Slaan we dit over, dan zit het slib binnen een jaar in de nieuwe warmtewisselaar.'),
   ('Plaatsen en inregelen', 'De nieuwe ketel gaat aan de wand, met een nieuwe rookgasafvoer als de oude niet past of niet meer goed is. We vullen, ontluchten, meten de verbranding en lopen met u door hoe hij werkt.')]),
  ('Waar hangt hij en waar gaat de afvoer heen?', 'In veel huizen is dit het lastigste deel.', [
   ('Dezelfde plek', 'Het goedkoopst en het snelst. Aansluitingen en afvoer liggen er al. Nieuwe ketels zijn kleiner dan oude, dus passen doet het bijna altijd.'),
   ('Een andere plek', 'Wilt u de ketel van de keuken naar zolder, dan moeten gas, water, cv-leidingen en afvoer worden omgelegd. Dat kan, maar het is een grotere klus. We tekenen vooraf uit wat erbij komt kijken.'),
   ('Appartement', 'In een flat voert de ketel vaak af op een gezamenlijk kanaal. Niet elke ketel mag daarop. De VvE of de verhuurder weet welk systeem er zit. Vraag het na voordat u kiest.')]),
  ('Ketel, hybride of warmtepomp?', 'Een vraag die we bij bijna elke vervanging krijgen.', [
   ('Alleen een ketel', 'De eenvoudigste en goedkoopste vervanging. Past in elk huis dat nu een ketel heeft. U blijft volledig afhankelijk van gas.'),
   ('Hybride', 'Een kleine warmtepomp neemt het grootste deel van het verwarmen over. De ketel springt bij als het vriest en voor warm water. Daarvoor is ruimte buiten nodig voor een buitenunit en een redelijk geïsoleerd huis.'),
   ('Ons advies', 'We kijken naar uw huis, uw verbruik en uw plannen. Wilt u over een paar jaar isoleren of verhuizen, dan weegt dat mee. Voor subsidies verwijzen we u naar de actuele regeling van de overheid.')]),
 ],
}
