# Alle tekst voor één stad. Voor een andere stad: dit bestand kopieren en de tekst per plaats herschrijven.
# Geen bedragen, geen oprichtingsjaar, geen aanrijtijden: dat levert de klant aan.
PLAATS = 'Utrecht'
TEL = '030 781 0024'
SLUG = 'utrecht'
OMGEVING = 'Nieuwegein, Maarssen, De Bilt, Bunnik en Houten'

INTRO = [
 'Een kraan die blijft lopen, een afvoer die borrelt of een natte plek die elke week groter wordt. Als loodgieter in Utrecht komen we bij huiseigenaren, huurders en bedrijven, van de binnenstad tot Leidsche Rijn.',
 'We doen <a href="{R}lekdetectie-utrecht/">lekdetectie</a>, <a href="{R}afvoer-ontstoppen-utrecht/">ontstoppen afvoeren</a> en werken aan leidingen, sanitair en regenpijpen. U hoort vooraf wat er moet gebeuren en wat het kost.',
 'Staat er nu water waar het niet hoort? Bel dan meteen. Onze <a href="{R}spoed-loodgieter-utrecht/">spoedservice</a> is dag en nacht bereikbaar, ook in het weekend.']

SPOED = ['Draai bij een gesprongen leiding eerst de hoofdkraan dicht. Die zit meestal in de meterkast of kruipruimte, en in een bovenwoning soms bij de benedenburen in de hal. Komt het water bij stopcontacten of lampen, schakel dan de stroom uit.',
 'Bel ons daarna en vertel wat u ziet. We zeggen meteen wat u zelf kunt doen en wanneer er iemand kan komen.']

DIENST_INTRO = 'Kies hieronder waar u hulp bij nodig heeft. Per dienst leest u hoe we werken en wat u zelf alvast kunt doen.'

BLOKKEN = [
 dict(id='lekkage', ic='druppel', kop='Lekkage opsporen en verhelpen', foto='lekdetectie', alt='Loodgieter zoekt een lekkage met een warmtebeeldcamera', link='lekdetectie', linktekst='Meer over lekdetectie', t=[
  'Water zoekt de makkelijkste weg. De natte plek zit daarom vaak ergens anders dan het lek zelf. In een portiekflat kan een vlek op uw plafond van twee verdiepingen hoger komen.',
  'We meten vocht en temperatuur en zetten de leiding zo nodig onder druk. Pas als we weten waar het zit, maken we iets open.']),
 dict(id='ontstoppen', ic='afvoer', kop='Afvoer en riool ontstoppen', foto='riool-ontstoppen', alt='Loodgieter bekijkt een afvoer met een camera', link='afvoer-ontstoppen', linktekst='Meer over afvoer ontstoppen', t=[
  'Loopt alleen de gootsteen slecht, dan zit de verstopping dichtbij. Lopen er meer afvoeren tegelijk vol, dan zit het probleem verderop in de standleiding of het <a href="{R}riool-ontstoppen-utrecht/">riool</a>.',
  'Dat verschil bepaalt of we met een veer werken, met waterdruk of eerst met een camera kijken.']),
 dict(id='cv', ic='vlam', kop='Cv-ketel en verwarming', foto='cv-ketel', alt='Radiator en leidingen onder een cv-ketel', link=None, linktekst='', t=[
  'Radiatoren die koud blijven, een ketel die water verliest of een kraan die niet meer dichtdraait. We zoeken uit waar de druk weglekt en vervangen wat versleten is.',
  'Heeft uw huis stadsverwarming, dan hoort de afleverset bij de warmteleverancier. Aan de radiatoren en leidingen erachter kunnen wij wel werken.']),
 dict(id='sanitair', ic='kraan', kop='Sanitair en kraanreparatie', foto='sanitair', alt='Loodgieter controleert de kraan van een wastafel', link='wc-ontstoppen', linktekst='Wc verstopt?', t=[
  'Een kraan die nadruppelt heeft vaak alleen een nieuw binnenwerk nodig. Is hij op, dan plaatsen we een andere. Dat geldt ook voor stortbakken, vlotters en douchemengkranen.',
  'Heeft u zelf al iets gekocht? Dan sluiten we dat aan, als het op uw leidingen past.']),
 dict(id='waterleiding', ic='leiding', kop='Waterleidingen en leidingwerk', foto='leidingwerk', alt='Loodgieter monteert waterleidingen in een badkamer', link=None, linktekst='', t=[
  'We verleggen leidingen bij een verbouwing, maken een aansluiting voor een vaatwasser of buitenkraan en vervangen stukken die lekken.',
  'Woont u in een huis van voor 1960? Laat dan nakijken of er nog lood ligt. Vervangen daarvan is binnenshuis de taak van de eigenaar.']),
 dict(id='daklekkage', ic='dak', kop='Daklekkage en regenwaterafvoer', foto='daklekkage', alt='Loodgieter herstelt een regenpijp op een plat dak', link='daklekkage', linktekst='Meer over daklekkage', t=[
  'Utrecht heeft veel uitbouwen en dakkapellen met een plat dak. Daar ontstaan lekken vooral langs de rand, bij de afvoer of op de naad met de gevel.',
  'We maken de afvoer vrij, dichten de naad en kijken of het dakleer nog goed is.']),
]

LOKAAL_INTRO = 'Utrecht is in stukken gebouwd, en dat merkt u aan het leidingwerk. Een huis in Wittevrouwen heeft andere kwalen dan een flat in Overvecht.'
LOKAAL = [
 ('Binnenstad en vooroorlogse wijken', ['In de binnenstad, Wittevrouwen, Lombok en de Vogelenbuurt staan veel huizen die later zijn gesplitst in appartementen. Er kwamen keukens en badkamers bij, terwijl de standleiding dezelfde bleef. Die loopt daardoor sneller vol, en een verstopping bij de een geeft water bij de ander.', 'In woningen van voor 1960 kunnen ook nog loden waterleidingen liggen. Ze zijn grijs, zacht en geven een doffe tik als u erop klopt.']),
 ('Flats in Kanaleneiland en Overvecht', ['Deze wijken zijn vooral in de jaren vijftig en zestig gebouwd, met veel hoogbouw. Leidingen lopen er door schachten langs meerdere woningen. Kraakt er een afvoer of wordt een muur vochtig, dan is het de vraag van wie de leiding is. Bel bij een gezamenlijke leiding ook de beheerder of de VvE.', 'In de woning zelf zien we versleten stopkranen, dichtgeslibde keukenafvoeren en radiatorkranen die vastzitten.']),
 ('Leidsche Rijn en Vleuten-De Meern', ['Hier staan veel jongere huizen, met kunststof leidingen in de vloer. Die roesten niet, maar bij een lek ziet u de leiding ook niet liggen. Klussers die in de vloer boren raken ze soms. Teken dus af waar de leidingen lopen voordat u gaat boren, of laat ze eerst opsporen.']),
]

KOSTEN = ['Dat hangt af van het werk, het tijdstip en het materiaal. U betaalt voorrijkosten, een starttarief en wat we aan materiaal gebruiken. Voor de avond, het weekend en spoed kan een toeslag gelden.',
 'De loodgieter kijkt eerst en noemt dan de prijs. Pas als u akkoord gaat, begint het werk.']

WERKWIJZE = [('U neemt contact op', 'U vertelt ons wat er aan de hand is en wij bespreken de mogelijkheden.'),
 ('We plannen een afspraak', 'We bekijken wanneer een beschikbare loodgieter bij u langs kan komen.'),
 ('Onderzoek en prijsopgave', 'De loodgieter onderzoekt het probleem en bespreekt vooraf de werkzaamheden en kosten.'),
 ('Uitvoering en controle', 'Na uw akkoord voert de loodgieter de werkzaamheden uit en controleert hij het resultaat.')]

OVER = ['Loodgieter Utrecht werkt voor particulieren, verhuurders en bedrijven in de stad. We komen voor een lekkende kraan, maar ook voor leidingwerk bij een verbouwing.',
 'Onze loodgieters leggen uit wat ze zien en wat er volgens hen moet gebeuren. Kan iets wachten, dan zeggen ze dat ook. Is het werk klaar, dan testen ze het samen met u.']

WAAROM = [('Dag en nacht bereikbaar', 'Ook in het weekend krijgt u iemand aan de telefoon.'),
 ('Duidelijke prijsafspraken', 'U hoort de prijs voordat we beginnen.'),
 ('Ervaren vakmensen', 'Ze kennen oude leidingen net zo goed als nieuwe.'),
 ('Garantie op werkzaamheden', 'Is er iets niet goed, dan komen we terug.'),
 ('Hulp bij spoed', 'Bij een gesprongen leiding helpen we u meteen verder.'),
 ('Voor thuis en voor zaken', 'Van studentenhuis tot winkel of kantoor.')]

WERKGEBIED = ['We werken in alle Utrechtse wijken: van de Binnenstad, Oost en Noordoost tot Zuilen, Overvecht, Kanaleneiland, Hoograven, Leidsche Rijn en Vleuten-De Meern.',
 'Woont u net buiten de stad, in ' + OMGEVING + '? Bel ons gerust, ook daar komen we langs.',
 'Laat bij het maken van de afspraak weten of er in uw straat geparkeerd kan worden. In de binnenstad scheelt dat zoeken, en is de loodgieter sneller bij u.']

WANNEER = ['Niet elke klus vraagt om een vakman. Een zwanenhals onder de gootsteen maakt u zelf schoon met een emmer eronder. In deze gevallen kunt u beter bellen.',
 '<strong>Het komt steeds terug.</strong> Een afvoer die elke maand verstopt raakt of een plek die weer nat wordt, heeft een oorzaak die nog niet is gevonden.',
 '<strong>U kunt er niet bij.</strong> Leidingen in de vloer, in een schacht of achter tegels vragen om meetapparatuur.',
 '<strong>De leidingen zijn oud.</strong> Groene aanslag, roestig water of een zwakke straal laten zien dat vervangen eraan komt. Op een rustig moment is dat prettiger dan na een breuk.',
 '<strong>U gaat verbouwen.</strong> Laat leidingen verleggen voordat de muren en de vloer dichtgaan. In een gesplitst huis kijken we ook of de standleiding een extra badkamer aankan.',
 '<strong>U verhuurt.</strong> Laat kranen, stopkranen en afvoeren nalopen tussen twee huurders in. Dan is de woning leeg en kunnen we overal bij.']

VRAGEN = [('Wat kost een loodgieter in Utrecht?', 'Dat hangt af van het werk, het tijdstip en het materiaal. U betaalt voorrijkosten, een starttarief en het materiaal. De prijs hoort u voordat we beginnen.'),
 ('Hoe snel kan een loodgieter bij mij zijn?', 'Dat ligt aan de drukte en aan waar u woont. Als u belt, hoort u meteen wanneer er iemand kan komen. Water dat blijft stromen gaat voor.'),
 ('Zijn jullie ook in het weekend bereikbaar?', 'Ja, we zijn dag en nacht telefonisch bereikbaar, ook op zaterdag en zondag.'),
 ('Wat moet ik doen bij een waterlekkage?', 'Draai de hoofdkraan dicht en zet daarna een kraan open, zodat de leiding leegloopt. Leg handdoeken neer en haal spullen weg. Woont u boven iemand, waarschuw dan ook de buren.'),
 ('Hoe herken ik een verborgen lekkage?', 'Draai alle kranen dicht en kijk naar de watermeter. Loopt hij door, dan lekt er ergens iets. Een muffe geur of loslatend behang wijst ook op vocht.'),
 ('Wat kan ik doen als mijn afvoer verstopt zit?', 'Maak eerst het putje en de zwanenhals schoon. Helpt een ontstopper niet, gebruik dan geen chemische middelen. Die kunnen leidingen aantasten en maken het werk voor de loodgieter gevaarlijker.'),
 ('Krijg ik vooraf een prijsopgave?', 'Ja. De loodgieter bekijkt het probleem en noemt dan de prijs. U beslist of hij aan het werk gaat.'),
 ('Welke garantie krijg ik op de werkzaamheden?', 'U krijgt garantie op het werk dat we doen. Wat dat voor uw klus betekent, bespreekt de loodgieter vooraf met u.')]

MERKEN = ['Nefit', 'Uponor', 'Honeywell', 'Viega', 'Remeha', 'Geberit', 'Vaillant', 'Wavin', 'Grohe', 'Atag']

# Dienstenpagina's: adres en H1 zijn gelijk aan de bestaande site.
DIENSTEN = [
 dict(slug='afvoer-ontstoppen', naam='Afvoer ontstoppen', foto='afvoer-ontstoppen', alt='Zwanenhals en afvoer onder een wastafel',
  desc='Gootsteen, douche of wastafel verstopt in Utrecht? Wij maken de afvoer vrij en zoeken de oorzaak. Dag en nacht bereikbaar. Bel 030 781 0024.',
  leus='Loopt het water niet meer weg? Bel ons.',
  kort=['Een afvoer raakt zelden van de ene op de andere dag dicht. Eerst loopt het water trager weg, dan hoort u gorgelen en op een dag blijft het staan.', 'We maken de afvoer vrij en kijken waarom hij dichtliep. Zo staat u volgende maand niet weer met een volle gootsteen.'],
  doen_kop='Wat te doen bij een verstopte afvoer in Utrecht?',
  doen=[('Laat geen water meer lopen', 'Zet ook de vaatwasser en wasmachine uit. Die pompen hun water in dezelfde leiding.'), ('Maak het putje en de zwanenhals schoon', 'Zet er een emmer onder en draai de zwanenhals los. Vaak zit de prop daar.'), ('Probeer een ontstopper', 'Dek de overloop af met een natte doek, anders ontsnapt de druk.'), ('Bel als het niet helpt', 'Zeg erbij of er meer afvoeren slecht lopen. Dan weten we waar we moeten zoeken.')],
  oorz_kop='Oorzaken van een verstopte afvoer in Utrecht', oorz_intro='Waar de afvoer zit, zegt meestal al wat erin zit.',
  oorz=[('Vet in de keuken', 'Vet spoelt warm weg en stolt verderop. Etensresten blijven eraan plakken tot er geen gat meer over is.'), ('Haar en zeep in de badkamer', 'Samen vormen ze een taaie prop, meestal vlak onder het doucheputje.'), ('Te weinig afschot', 'Ligt een leiding bijna vlak, dan blijft er vuil liggen. Dat zien we vaker als een badkamer later is bijgebouwd.'), ('Een volle standleiding', 'In een gesplitst huis of flat lozen meerdere keukens op dezelfde pijp. Dan komt het water bij de onderste woning omhoog.')],
  waarom_kop='Waarom een professionele ontstoppingsdienst inschakelen?',
  waarom=['Met een ontstopper duwt u de prop soms alleen een stukje verder. Het water loopt dan een paar dagen weg en daarna begint het opnieuw.', 'Wij halen de prop eruit of spoelen de leiding schoon over de hele lengte. Chemische ontstopper raden we af: die kan rubberen ringen aantasten en blijft in de zwanenhals staan.'],
  aanpak_kop='Onze aanpak voor het ontstoppen van afvoeren in Utrecht',
  aanpak=[('Kijken welke afvoeren meedoen', 'We laten op meer plekken water lopen. Zo weten we of het om één leiding gaat.'), ('De leiding openen', 'Dat doen we bij de zwanenhals of een ontstoppingsstuk, zonder te breken.'), ('Vrijmaken met veer of waterdruk', 'Voor haar en doeken een veer, voor vet waterdruk.'), ('Testen', 'We laten flink wat water lopen en controleren de koppelingen op lekken.')],
  spoed='Komt er water omhoog uit het putje of de douche? Stop met spoelen en bel. We zijn dag en nacht bereikbaar.',
  kosten_kop='Kosten voor het ontstoppen van een afvoer in Utrecht', kosten=['Een verstopte zwanenhals is sneller klaar dan een dichte standleiding. De prijs hangt af van de plek, de tijd en het tijdstip waarop u belt. U hoort hem voordat we aan de slag gaan.', 'Zit de verstopping in een leiding die u met de buren deelt? Vraag dan eerst de VvE of verhuurder wie de rekening betaalt.'],
  tips_kop='Tips om een verstopte afvoer te voorkomen', tips=['Veeg pannen uit met keukenpapier voordat u ze afwast.', 'Leg een zeefje in het doucheputje en maak het elke week leeg.', 'Spoel de keukenafvoer af en toe door met een teil heet water uit de kraan.', 'Gooi koffiedik en rijst in de bak, niet in de gootsteen.'],
  vragen=[('Mag ik soda gebruiken?', 'Bij een afvoer die alleen traag loopt kan dat. Staat het water stil, dan doet soda weinig en blijft het in de leiding achter.'), ('Waarom gorgelt mijn afvoer?', 'Er wordt lucht door het water getrokken. De leiding is dan deels dicht of de ontluchting werkt niet.')]),
 dict(slug='riool-ontstoppen', naam='Riool ontstoppen', foto='riool-ontstoppen', alt='Loodgieter bekijkt een riool met een camera',
  desc='Riool verstopt in Utrecht? Wij sporen de verstopping op met een camera en maken het riool vrij. Dag en nacht bereikbaar. Bel 030 781 0024.',
  leus='Riool verstopt? We zoeken uit waar het zit.',
  kort=['Borrelt de wc als de wasmachine leegloopt? Of ruikt het in de gang naar riool? Dan zit de verstopping niet in één afvoer, maar in de leiding waar alles op uitkomt.', 'We zoeken op waar het riool dichtzit en maken het vrij. Is de buis kapot, dan laten we u dat op het beeld van de camera zien.'],
  doen_kop='Wat te doen bij een verstopt riool in Utrecht?',
  doen=[('Gebruik geen water meer', 'Spoel de wc niet door en laat de was wachten. Al het water komt bij het laagste punt weer omhoog.'), ('Vraag het de buren', 'Hebben zij het ook, dan zit de verstopping waarschijnlijk in een gedeelde leiding of in de straat.'), ('Kijk of u het ontstoppingsputje kent', 'Dat zit vaak in de voortuin, de kruipruimte of de hal. Het scheelt zoekwerk.'), ('Bel ons', 'Vertel welke afvoeren overlopen. We nemen dan het juiste gereedschap mee.')],
  oorz_kop='Oorzaken van rioolverstoppingen in Utrecht', oorz_intro='Een riool heeft een grotere buis dan een gootsteen. Er is dus meer nodig om hem dicht te krijgen.',
  oorz=[('Doekjes en maandverband', 'Vochtige doekjes vallen niet uit elkaar, ook niet als dat op de verpakking staat.'), ('Vet dat zich ophoopt', 'Na jaren zit er een harde laag op de wand. De doorgang wordt steeds kleiner.'), ('Wortels', 'Een boom voor de deur zoekt water. Door een kleine kier in een oude buis groeien wortels naar binnen.'), ('Een verzakte of gebroken buis', 'Oude gresbuizen kunnen scheuren. Op een verzakt stuk blijft vuil liggen.')],
  waarom_kop='Waarom een professionele rioolontstoppingsdienst inschakelen?',
  waarom=['In een riool ziet u zelf niets. Met een huurveer kunt u vastlopen in een bocht of een zwakke buis beschadigen.', 'Wij kijken met een camera hoe de buis eruitziet. Dan weet u of ontstoppen genoeg is of dat er een stuk vervangen moet worden.'],
  aanpak_kop='Onze aanpak voor het ontstoppen van riolen in Utrecht',
  aanpak=[('Bepalen van wie de leiding is', 'Op uw eigen terrein is het riool van u, daarbuiten meestal van de gemeente. We zeggen het erbij als u voor een ander zou betalen.'), ('Openen bij het ontstoppingsputje', 'Zo hoeven we binnen meestal niets open te maken.'), ('Vrijmaken', 'Met waterdruk spoelen we vet en papier weg. Wortels frezen we eruit.'), ('Nakijken met de camera', 'We controleren of de buis heel is en of het water vlot wegloopt.')],
  spoed='Komt er rioolwater in huis? Houd kinderen en huisdieren weg, gebruik geen water en bel ons meteen.',
  kosten_kop='Kosten voor rioolontstopping in Utrecht', kosten=['We rekenen op wat er nodig is: alleen vrijmaken, of ook een inspectie met de camera. De loodgieter kijkt eerst en noemt dan de prijs.', 'Moet er gegraven worden, dan krijgt u daar een aparte prijsopgave voor. U zit nergens aan vast.'],
  tips_kop='Tips om toekomstige rioolverstoppingen te voorkomen', tips=['Spoel alleen wc-papier door.', 'Zet een prullenbak met deksel naast de wc, ook in een studentenhuis.', 'Lever frituurvet in bij een inzamelpunt.', 'Koopt u een oud huis? Laat het riool bekijken voordat u de vloer vernieuwt.'],
  vragen=[('Wie betaalt als het riool in de straat verstopt is?', 'Zit de verstopping in het deel van de gemeente, dan hoeft u die niet zelf te laten verhelpen. Wij kijken eerst waar het zit.'), ('Kan ik blijven douchen?', 'Beter niet. Het water moet door dezelfde buis en kan bij de wc of het laagste putje omhoogkomen.')]),
 dict(slug='wc-ontstoppen', naam='Wc ontstoppen', foto='leidingwerk', alt='Loodgieter werkt aan de leidingen achter een toilet',
  desc='Wc verstopt in Utrecht? Wij ontstoppen het toilet en controleren de leiding erachter. Dag en nacht bereikbaar. Bel 030 781 0024.',
  leus='Wc verstopt? Niet blijven doorspoelen.',
  kort=['Een verstopte wc kan niet lang wachten, zeker niet als het de enige in huis is. Het goede nieuws: de prop zit vaak in de bocht van de pot zelf.', 'We halen hem eruit zonder de wc te beschadigen. Zit het dieper, dan gaan we verder in de leiding.'],
  doen_kop='Wat te doen bij een verstopte wc in Utrecht?',
  doen=[('Spoel niet nog een keer', 'Staat het water hoog, dan loopt de pot over. Draai het kraantje van de stortbak dicht.'), ('Wacht een kwartier', 'Papier wordt zacht en soms zakt het water vanzelf.'), ('Gebruik een wc-ontstopper', 'Zet hem recht op de opening, duw rustig aan en trek hard terug. Herhaal dat een paar keer.'), ('Zakt het niet? Bel', 'Vertel of er iets in de wc is gevallen. Dan duwen we het niet dieper weg.')],
  oorz_kop='Oorzaken van een verstopte wc in Utrecht', oorz_intro='De bocht in een wc-pot is het smalste stuk van de hele afvoer.',
  oorz=[('Te veel papier in één keer', 'Zeker bij een zuinige spoelknop komt er dan te weinig water mee.'), ('Doekjes, watten en tampons', 'Die nemen water op en worden dikker in plaats van losser.'), ('Speelgoed of een wc-blokje', 'Een hard voorwerp blijft dwars in de bocht zitten en vangt al het papier.'), ('Kalk en urinesteen', 'In oudere toiletten wordt de opening elk jaar een beetje kleiner.')],
  waarom_kop='Waarom een loodgieter inschakelen voor een verstopte wc?',
  waarom=['Met een ijzerdraad of kleerhanger maakt u snel krassen in het porselein, en daar hecht vuil zich daarna aan. Bij een hangend toilet kunt u bovendien slecht bij de aansluiting.', 'Wij gebruiken een veer die in de bocht past. Lukt dat niet, dan halen we de pot los en zetten we hem met een nieuwe afdichting terug.'],
  aanpak_kop='Onze aanpak voor het ontstoppen van wc’s in Utrecht',
  aanpak=[('Vloer afdekken', 'We leggen iets neer voordat we beginnen, want er kan water uitkomen.'), ('De prop weghalen', 'Eerst met druk of een veer, vanaf de voorkant.'), ('Zo nodig de pot losnemen', 'Dat doen we alleen als een voorwerp vastzit of de prop erachter ligt.'), ('Meerdere keren doorspoelen', 'Ook met papier, zodat u zeker weet dat het goed is.')],
  spoed='Loopt de wc over of heeft u er maar één? Draai het kraantje dicht en bel ons, ook ’s nachts.',
  kosten_kop='Kosten voor het ontstoppen van een wc in Utrecht', kosten=['Meestal is het een korte klus. Moet de pot los of ligt de verstopping in de standleiding, dan kost het meer tijd. We zeggen dat voordat we eraan beginnen.', 'Huurt u, meld het dan ook bij uw verhuurder. Bij een versleten leiding is de reparatie vaak voor hem.'],
  tips_kop='Tips om een verstopte wc te voorkomen', tips=['Spoel tussendoor als u veel papier gebruikt.', 'Doe het deksel dicht als er kleine kinderen in huis zijn.', 'Hang een wc-blokje goed vast.', 'Ontkalk de pot een paar keer per jaar met azijn.'],
  vragen=[('Helpt cola of heet water?', 'Warm water met afwasmiddel kan papier losmaken. Gebruik geen kokend water, want daar kan het porselein van barsten. Cola doet weinig.'), ('Mijn wc loopt traag, is dat al een verstopping?', 'Vaak wel het begin ervan. Kijk ook of de stortbak helemaal volloopt, want te weinig water geeft hetzelfde beeld.')]),
 dict(slug='lekdetectie', naam='Lekdetectie', foto='lekdetectie', alt='Loodgieter zoekt vocht met een warmtebeeldcamera',
  desc='Vochtplek of een doorlopende watermeter? Wij sporen het lek op in Utrecht voordat er iets open moet. Dag en nacht bereikbaar. Bel 030 781 0024.',
  leus='Eerst zoeken, dan pas openmaken.',
  kort=['Een vlek op het plafond vertelt dat er water is, niet waar het vandaan komt. Wie op de gok gaat hakken, maakt vaak de verkeerde plek open.', 'Met lekdetectie zoeken we het lek van buitenaf. Daarna hoeft er meestal maar één kleine opening te komen.'],
  doen_kop='Wat te doen bij lekkage in Utrecht?',
  doen=[('Sluit de hoofdkraan', 'Stopt het lekken, dan komt het uit de waterleiding. Gaat het door, denk dan aan een afvoer, het dak of de buren.'), ('Lees de watermeter af', 'Doe dat voor het slapengaan en de volgende ochtend. Zo ziet u of er ’s nachts water wegloopt.'), ('Maak foto’s', 'Van de plek en van de schade. Uw verzekeraar vraagt erom en wij zien of de vlek groeit.'), ('Bel ons', 'Vertel wanneer het nat wordt: na het douchen, na regen of altijd.')],
  oorz_kop='Oorzaken van lekkages in Utrecht', oorz_intro='Het moment waarop een plek nat wordt, is de beste aanwijzing.',
  oorz=[('Altijd nat: de waterleiding', 'Daar staat dag en nacht druk op. Ook een klein gaatje blijft dus lopen.'), ('Na het douchen: kit en voegen', 'Water loopt achter de tegels en komt een verdieping lager tevoorschijn.'), ('Na regen: dak of gevel', 'Loodslabben, dakranden en voegen laten water door dat pas later zichtbaar wordt.'), ('In de winter: de verwarming', 'Zakt de druk van uw cv-ketel steeds, dan kan er een leiding in de vloer lekken.')],
  waarom_kop='Waarom een professionele lekdetectieservice inschakelen bij lekkages?',
  waarom=['Een vochtmeter uit de bouwmarkt zegt dat een muur nat is. Dat wist u al. Het gaat om de plek waar het water binnenkomt.', 'Wij vergelijken metingen op meerdere plekken en sluiten oorzaken één voor één uit. In een flat of gesplitst huis weet u dan ook uit welke woning het komt.'],
  aanpak_kop='Onze aanpak voor lekdetectie in Utrecht',
  aanpak=[('Vragen stellen', 'Sinds wanneer is het nat, wat zit erboven en is er kort geleden verbouwd?'), ('Meten', 'Met een warmtebeeldcamera en vochtmeter brengen we het natte gebied in kaart.'), ('De leiding testen', 'We zetten water of verwarming onder druk en kijken of die druk blijft staan.'), ('Aanwijzen en herstellen', 'U ziet waar het lek zit. Daarna maken we het, of u kiest een ander moment.')],
  spoed='Stroomt er water uit het plafond? Zet de stroom uit in die ruimte, sluit de hoofdkraan en bel.',
  kosten_kop='Kosten voor lekdetectie in Utrecht', kosten=['Voor het zoeken betaalt u onderzoekskosten, het repareren komt daar los bij. Beide bedragen hoort u vooraf.', 'Veel woonverzekeringen vergoeden het opsporen van een lek geheel of voor een deel. Bel uw verzekeraar voordat we beginnen, dan weet u waar u aan toe bent.'],
  tips_kop='Tips om lekkages te voorkomen en vroegtijdig op te sporen', tips=['Kijk elke maand even op de watermeter terwijl alles dicht is.', 'Vervang kitranden in de douche zodra ze loslaten.', 'Sluit in de winter de buitenkraan af en laat hem leeglopen.', 'Weet waar uw hoofdkraan zit en draai hem twee keer per jaar open en dicht.'],
  vragen=[('Moet de vloer altijd open?', 'Nee. Soms kunnen we een leiding omleiden of er via de kruipruimte bij. Moet er toch iets open, dan houden we dat zo klein mogelijk.'), ('De vlek is droog, is het dan over?', 'Niet altijd. Een lek na regen of douchen droogt op en komt terug. Een gele rand laat zien dat het vaker is gebeurd.')]),
 dict(slug='daklekkage', naam='Daklekkage', foto='daklekkage', alt='Loodgieter herstelt een regenpijp op een plat dak',
  desc='Daklekkage in Utrecht? Wij zoeken waar het water binnenkomt en herstellen dakrand, goot en regenpijp. Bel 030 781 0024, dag en nacht bereikbaar.',
  leus='Druppels na een regenbui? Wij zoeken de plek.',
  kort=['Bij een daklekkage loopt het water vaak eerst een stuk over een balk of het dakbeschot. De vlek binnen zit dan meters van het gat in het dak.', 'We bekijken het dak, de goten en de aansluitingen, dichten het lek en controleren of het regenwater weer goed wegloopt.'],
  doen_kop='Wat te doen bij daklekkage in Utrecht?',
  doen=[('Vang het water op', 'Hangt er een bult in het plafond? Prik er een gaatje in boven een emmer, dan valt het niet in één keer.'), ('Schakel de stroom uit bij lampen', 'Water en een lichtpunt gaan niet samen.'), ('Ga niet zelf het dak op', 'Een nat dak is glad. Kijk vanaf een raam of vanaf de straat of er iets scheef ligt.'), ('Bel ons', 'Zeg of het een plat of schuin dak is en waar het binnenkomt.')],
  oorz_kop='Oorzaken van daklekkages in Utrecht', oorz_intro='Een dak lekt bijna altijd op een plek waar twee delen elkaar raken.',
  oorz=[('Een verstopte dakafvoer', 'Bladeren van de bomen langs de straat sluiten het putje af. Het water blijft staan en vindt een naad.'), ('Loodslabben die loslaten', 'Bij de schoorsteen, een dakkapel of de muur van de buren.'), ('Scheuren in dakleer', 'Op een plat dak werkt het materiaal door zon en vorst. Na jaren wordt het bros.'), ('Verschoven pannen', 'Na een storm ligt er soms maar één verkeerd. Dat is genoeg.')],
  waarom_kop='Waarom een vakman inschakelen bij een daklekkage?',
  waarom=['Een tube kit op de natte plek houdt het vaak tot de volgende bui. Het water komt er dan gewoon naast binnen.', 'Wij zoeken waar het water het dak in gaat, niet waar het eruit komt. Aan de aansluitingen op goot en regenpijp werken we ook, want daar begint het vaak.'],
  aanpak_kop='Onze aanpak voor daklekkages in Utrecht',
  aanpak=[('Binnen beginnen', 'We volgen het spoor van de vlek naar boven.'), ('Het dak bekijken', 'Naden, randen, doorvoeren, goten en de regenpijp.'), ('Dichten of vervangen', 'Kan het met een reparatie, dan doen we dat. Is het dak op, dan zeggen we dat ook.'), ('Water erop', 'Na het herstel laten we water over het dak lopen om te controleren.')],
  spoed='Regent het nu naar binnen? Bel ons. Kan er door het weer niemand veilig het dak op, dan kijken we eerst hoe we de schade binnen beperken.',
  kosten_kop='Kosten voor het herstellen van een daklekkage in Utrecht', kosten=['Een losse naad is snel gemaakt, een hoog dak zonder veilige toegang vraagt meer tijd. De loodgieter kijkt eerst en geeft dan een prijs.', 'Woont u in een appartement, dan hoort het dak meestal bij de VvE. Meld de lekkage daar voordat u opdracht geeft.'],
  tips_kop='Tips om daklekkages te voorkomen', tips=['Laat goten en dakafvoeren in het najaar leegmaken, als het blad eraf is.', 'Zet een bladvanger op de regenpijp.', 'Kijk na een zware storm vanaf de straat of er pannen verschoven zijn.', 'Laat een plat dak van meer dan vijftien jaar oud eens nakijken.'],
  vragen=[('Kunt u komen als het regent?', 'We kunnen binnen kijken en de schade beperken. Het dak op gaan we pas als dat veilig kan.'), ('Betaalt mijn verzekering dit?', 'Schade binnen is vaak verzekerd, het herstel van een versleten dak meestal niet. Vraag het na bij uw verzekeraar.')]),
 dict(slug='spoed-loodgieter', naam='Spoed loodgieter', foto='spoed-loodgieter', alt='Loodgieter met een nieuwe afvoerleiding in zijn handen',
  desc='Met spoed een loodgieter in Utrecht nodig? Bij een gesprongen leiding of overlopend riool zijn we dag en nacht bereikbaar. Bel 030 781 0024.',
  leus='Een telefoontje en we zijn onderweg!',
  kort=['Water dat door het plafond komt, wacht niet tot maandag. U belt, vertelt wat er gebeurt en wij helpen u aan de telefoon meteen met de eerste stap.', 'Daarna hoort u wanneer er een loodgieter bij u kan zijn. We zijn 24 uur per dag bereikbaar, ook met feestdagen.'],
  doen_kop='Wat te doen terwijl u wacht op de loodgieter?',
  doen=[('Hoofdkraan dicht', 'Kijk in de meterkast, de kruipruimte of bij de voordeur. In een flat zit hij soms in de schacht op de gang.'), ('Stroom uit waar het nat is', 'Zet de groep uit in de meterkast. Sta daarbij niet in het water.'), ('Buren waarschuwen', 'In een bovenwoning of flat zakt het water sneller dan u denkt.'), ('Spullen weg en foto’s maken', 'Dat beperkt de schade en helpt bij de verzekering.')],
  oorz_kop='Wanneer heeft u met spoed een loodgieter in Utrecht nodig?', oorz_intro='Twijfelt u? Bel gerust. Kan het tot morgen wachten, dan zeggen we dat.',
  oorz=[('Een gesprongen leiding', 'Er staat druk op, dus het water stopt niet vanzelf.'), ('Rioolwater in huis', 'Dat is vies en ongezond. Gebruik geen kranen of wc meer.'), ('Geen water', 'Hebben de buren het wel, dan zit het probleem bij u.'), ('Water bij elektra', 'Blijf uit de buurt en schakel de stroom uit als dat veilig kan.')],
  waarom_kop='Waarom kiezen voor een spoed loodgieter in Utrecht?',
  waarom=['Bij spoed telt vooral dat het water stopt. We dichten het lek of sluiten een stuk leiding af, zodat u weer rustig kunt ademhalen.', 'Is een definitieve reparatie ’s nachts niet slim, omdat er materiaal nodig is of een vloer open moet, dan spreken we daar een moment overdag voor af.'],
  aanpak_kop='Onze aanpak als spoed loodgieter in Utrecht',
  aanpak=[('Hulp aan de telefoon', 'We lopen samen langs de hoofdkraan en de stroom.'), ('Water stoppen', 'Dat is het eerste wat we doen als we binnen zijn.'), ('Oorzaak zoeken', 'Pas als het droog is, kijken we wat er stuk is gegaan.'), ('Herstellen of noodreparatie', 'U hoort wat er nu kan en wat er later moet gebeuren.')],
  spoed='Ruikt u gas? Doe geen licht aan, ga naar buiten en bel het Nationaal Storingsnummer Gas en Stroom: 0800 9009 (gratis).',
  kosten_kop='Spoed loodgieter Utrecht: kosten en tarieven', kosten=['Voor hulp met spoed, in de avond of in het weekend geldt een toeslag. We noemen hem aan de telefoon, dus voordat er iemand gaat rijden.', 'Kan het tot de volgende werkdag wachten? Dan zeggen we dat eerlijk en betaalt u geen spoedtoeslag.'],
  tips_kop='Tips om voorbereid te zijn', tips=['Laat iedereen in huis zien waar de hoofdkraan zit.', 'Plak een label op de kraan en op de groepen in de meterkast.', 'Bewaar ons nummer in uw telefoon.', 'Zet bij strenge vorst de verwarming niet helemaal uit als u weggaat.'],
  vragen=[('Komen jullie ook midden in de nacht?', 'We zijn dag en nacht telefonisch bereikbaar. U hoort meteen wanneer er iemand kan komen.'), ('Wat als de hoofdkraan vastzit?', 'Forceer hem niet, want dan kan hij afbreken. Bel ons en bel ook het waterbedrijf, dat kan het water buiten afsluiten.')]),
]

CONTACT_INTRO = ['Bij spoed kunt u het beste bellen. Heeft u een vraag of wilt u een offerte, dan kunt u ook het formulier invullen.', 'Schrijf erbij in welke wijk u woont, om wat voor huis het gaat en wat er aan de hand is. Dan kunnen we gerichter antwoord geven.']
