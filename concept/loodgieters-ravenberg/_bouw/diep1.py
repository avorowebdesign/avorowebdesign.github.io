# Verdieping per dienst, deel 1. Opbouw: slug -> [(kop, zin onder de kop, [(tussenkop, alinea), ...]), ...]
DIEP1 = {
 'spoed': [
  ('Wat is spoed en wat kan wachten?', 'Niet elk probleem hoeft midden in de nacht opgelost te worden. Zo maakt u het onderscheid.', [
   ('Direct bellen', 'Water dat blijft stromen en dat u met de hoofdkraan niet stopt. Rioolwater dat omhoog komt in huis. Een gaslucht bij de ketel: dan gaat u eerst naar buiten en belt u het storingsnummer van de netbeheerder, 0800-9009. Ook een verstopte wc is spoed als het uw enige toilet is.'),
   ('Kan tot de ochtend', 'Een lek dat stopt zodra de hoofdkraan dicht is. Een kraan die druppelt. Een ketel die uitvalt terwijl het buiten niet vriest. U zit dan een nacht zonder water of warmte, maar de schade wordt niet groter. Overdag bespaart u de toeslag.'),
   ('Twijfelt u?', 'Bel gerust. Aan de telefoon vragen we wat u ziet en hoort. Vaak kunt u met één handeling de nacht door, en dan zeggen we dat ook.')]),
  ('De eerste tien minuten', 'Wat u doet voordat de loodgieter er is, bepaalt hoe groot de schade wordt.', [
   ('Water afsluiten', 'De hoofdkraan zit meestal in de meterkast, bij de watermeter. In oudere huizen vindt u hem in de kelder of de kruipruimte, vlak achter de voordeur. Draai hem met de klok mee dicht. Zit hij vast, forceer hem dan niet: een afgebroken kraan maakt het erger.'),
   ('Stroom en spullen', 'Loopt er water langs een stopcontact of lamp, schakel dan de groep uit in de meterkast. Zet meubels op blokjes of folie. Prik bij een bol plafond een klein gat op het laagste punt, met een emmer eronder. Het water loopt dan op één plek weg in plaats van zich te verspreiden.'),
   ('Vastleggen', 'Maak foto\'s en een korte video voordat u gaat opruimen. De verzekeraar vraagt erom. Schrijf op hoe laat u het ontdekte.')]),
  ('Na het spoedbezoek', 'Een spoedreparatie stopt het probleem. Soms is er daarna nog werk.', [
   ('Noodreparatie of definitief', 'Als het kan, maken we het in één keer goed. Bij een gesprongen leiding in een muur zetten we soms eerst een klem en komen we terug als de muur droog is. U hoort vooraf welke van de twee het wordt en wat het vervolg kost.'),
   ('Drogen', 'Een natte vloer of muur heeft weken nodig. Ventileer en stook licht door. Bij veel water is een bouwdroger nodig. Te snel dichtmaken geeft schimmel achter het stucwerk.'),
   ('Verzekering', 'Meld de schade binnen een paar dagen. Onze werkbon met oorzaak en foto\'s kunt u meesturen. Of de schade en de reparatie vergoed worden, hangt af van uw polis.')]),
  ('Spoed in een huurwoning of appartement', 'Wie belt u, en wie betaalt?', [
   ('Huurder', 'Stop eerst de schade: hoofdkraan dicht, water opvangen. Bel daarna uw verhuurder of de storingsdienst van de woningcorporatie. Die hebben vaak een eigen loodgieter. Krijgt u niemand te pakken en loopt de schade op, dan mag u zelf hulp inschakelen. Bewaar de rekening en leg vast dat u de verhuurder hebt geprobeerd te bereiken.'),
   ('Appartement', 'Zit het lek in een leiding die alleen uw woning bedient, dan is het uw zaak. Een standleiding, het dak en het riool zijn van de VvE. Bij nood belt u eerst ons om de schade te stoppen en meldt u het daarna bij het bestuur of de beheerder.'),
   ('De buren', 'Komt het water van boven en is er niemand thuis, dan kunnen we bij u de schade beperken. De woning erboven mogen we niet in zonder toestemming van de bewoner. Hebt u een telefoonnummer van de buren of de beheerder, houd dat bij de hand.')]),
 ],
 'riolering': [
  ('Hoe zit uw riool in elkaar?', 'Wie weet hoe de leidingen lopen, begrijpt sneller waar het vastzit.', [
   ('Van afvoer tot straat', 'Elke afvoer in huis komt uit op een verzamelleiding onder de vloer. Die loopt door de voortuin naar het gemeenteriool onder de straat. Het stuk op uw eigen grond heet de huisaansluiting. Dat deel is van u, ook als het onder de oprit ligt.'),
   ('Het materiaal zegt veel', 'Tot in de jaren zestig werd gres gebruikt: korte keramische buizen met veel naden. Daarna kwam beton en vanaf de jaren zeventig pvc. Gres en beton gaan bij de naden wijken. Pvc blijft dicht, maar kan verzakken als de grond eronder inklinkt.'),
   ('Gescheiden riool', 'In nieuwere wijken liggen twee buizen: één voor vuil water en één voor regen. Is bij een verbouwing iets op de verkeerde buis gezet, dan geeft dat stank of water op plekken waar u het niet verwacht.')]),
  ('Wie betaalt: u of de gemeente?', 'De grens ligt bij de rand van uw perceel.', [
   ('Het ontstoppingsputje', 'Vlak bij de erfgrens zit vaak een putje of een stuk met een deksel. Staat daar water in, dan zit de verstopping verderop en is de gemeente aan zet. Is het putje droog, dan zit het op uw eigen terrein.'),
   ('Geen putje te vinden', 'Dan zoeken we het met u op of kijken we met een camera vanaf het huis. Hebben de buren op hetzelfde moment last, dan wijst dat op het hoofdriool. Meld het in dat geval bij uw gemeente voordat u kosten maakt.'),
   ('Huurwoning en VvE', 'Als huurder houdt u de afvoeren in de woning zelf vrij. Een gebrek aan de leiding, zoals een verzakking of ingegroeide wortels, is voor de verhuurder. In een appartementencomplex is de gezamenlijke leiding van de VvE.')]),
  ('Technieken die we gebruiken', 'Welke we kiezen hangt af van wat er in de buis zit.', [
   ('Veer', 'Een stalen veer met een kop boort door een prop heen. Geschikt voor een losse verstopping van papier of doekjes. De wand van de buis wordt er niet schoon van, dus bij vet of aanslag komt het terug.'),
   ('Hoge druk', 'Een slang met een spuitkop trekt zichzelf de leiding in en spuit naar achteren. Vet, zand en aanslag komen los en spoelen mee. Dit is de grondigste manier van reinigen. Bij oude, broze buizen passen we de druk aan.'),
   ('Frezen en camera', 'Wortels snijden we weg met een frees. Daarna kijken we met een camera hoe de buis erbij ligt. U ziet de beelden mee. Is er een naad gaan wijken, dan groeien de wortels terug en bespreken we wat er blijvend aan te doen is.')]),
  ('Repareren, relinen of vervangen', 'Als reinigen niet meer genoeg is, zijn er drie wegen.', [
   ('Plaatselijk repareren', 'Bij één breuk of één verzakking graven we op die plek en zetten we er een nieuw stuk tussen. De camera-inspectie vertelt op de decimeter waar dat is, zodat er niet meer open hoeft dan nodig.'),
   ('Relinen', 'Hierbij komt er een nieuwe kunststof binnenwand in de oude buis, zonder graven. Dat kan als de buis nog op zijn plek ligt en genoeg afschot heeft. Bij een verzakte leiding lost het niets op.'),
   ('Vervangen', 'Is het hele stuk tot de straat versleten, dan is vervangen op termijn goedkoper dan elk jaar ontstoppen. We rekenen beide voor u uit, zodat u kunt kiezen.')]),
 ],
 'verstopping': [
  ('Waar komt een verstopping vandaan?', 'Bijna elke prop heeft één van deze drie oorzaken.', [
   ('Wat erin gaat', 'Vet uit de keuken, haar en zeep uit de badkamer, vochtige doekjes in de wc. Het spoelt weg uit het zicht en blijft een meter verder hangen. Dit is de oorzaak die u zelf kunt voorkomen.'),
   ('Wat zich opbouwt', 'Ook bij normaal gebruik zet zich een laag af op de wand van de buis: zeepresten, kalk, urinesteen. De buis wordt elk jaar iets nauwer. Op een dag blijft er iets achter haken en zit hij dicht.'),
   ('De leiding zelf', 'Te weinig afschot, een verzakking, een scherpe bocht of een buis die te smal is voor wat erop is aangesloten. Dan komt de verstopping steeds op dezelfde plek terug, hoe voorzichtig u ook bent.')]),
  ('Zo vindt u zelf waar het zit', 'Met een paar waarnemingen weet u al veel.', [
   ('Eén afvoer traag', 'Loopt alleen de wastafel of alleen de douche slecht weg, dan zit de prop dichtbij: in de sifon of het eerste stuk leiding. Vaak krijgt u die zelf los.'),
   ('Meerdere afvoeren tegelijk', 'Borrelt de douche als u de wc doortrekt, of komt er water omhoog in het laagste putje? Dan zit de prop in de verzamelleiding of het riool. Daar komt u met een ontstopper niet bij.'),
   ('Alleen beneden', 'Werkt boven alles en beneden niets, dan zit het in de leiding onder de vloer of richting straat. Gebruik boven dan zo min mogelijk water: het komt beneden omhoog.')]),
  ('Fouten die het erger maken', 'Wat we in de praktijk het vaakst tegenkomen.', [
   ('Chemische ontstopper', 'Het middel wordt heet en bijt. In een volle sifon blijft het staan en tast het rubbers en oude leidingen aan. Wie daarna de sifon losdraait, krijgt het over zijn handen. Meld het ons altijd als u het gebruikt hebt.'),
   ('Kokend water', 'Heet kraanwater is prima. Kokend water uit de ketel kan pvc vervormen en porselein laten barsten. Bij een vetprop duwt het de prop bovendien alleen verder de leiding in, waar hij opnieuw stolt.'),
   ('Blijven doorspoelen', 'Elke keer doortrekken of de kraan laten lopen zet meer water in een leiding die al vol is. Dat komt er ergens weer uit, meestal op de laagste plek in huis.')]),
  ('Voorkomen', 'Een paar gewoontes schelen de meeste verstoppingen.', [
   ('In de keuken', 'Veeg pannen uit met keukenpapier voordat u ze afwast. Giet vet in een oude fles en lever het in. Draai de vaatwasser af en toe op een heet programma, zodat vet in de afvoer smelt en wegspoelt.'),
   ('In de badkamer', 'Leg een haarvanger op het putje en maak hem na het douchen leeg. Haal eens per maand het binnenwerk uit het putje en spoel het schoon.'),
   ('In de wc', 'Alleen wc-papier. Doekjes waar doorspoelbaar op staat lossen in de praktijk niet op. Zet een pedaalemmer naast de pot, dan is de verleiding kleiner.')]),
 ],
 'lekkage': [
  ('Waar komt het water vandaan?', 'Een natte plek zit zelden recht onder het lek. Dit zijn de bronnen die we het vaakst vinden.', [
   ('Waterleiding', 'Staat onder druk, dus lekt altijd, ook als niemand thuis is. U herkent het aan een watermeter die loopt terwijl alle kranen dicht zijn. De plek wordt gestaag groter.'),
   ('Afvoer', 'Lekt alleen als er water doorheen gaat. De vlek groeit na het douchen of na de was en droogt daarna weer op. Vaak zit het bij een verbinding of een gescheurde sifon.'),
   ('Verwarming', 'Een lek in een cv-leiding merkt u aan de druk op de ketel, die steeds zakt. Het water is vaak iets bruin of zwart. In de vloer geeft het een warme plek.'),
   ('Van buiten', 'Dak, gevel, kozijn of kitnaad rond de douche. De plek wordt groter na regen of na gebruik van de badkamer. Dat is geen leidinglek, maar we zoeken het wel voor u uit.')]),
  ('Het materiaal van uw leidingen', 'Het bouwjaar van het huis voorspelt wat er kan gaan lekken.', [
   ('Lood', 'In huizen van voor 1960 kan nog lood zitten. Het is zacht en grijs en u kunt er met een mes in krassen. Lood lekt bij oude soldeernaden en is ongezond in drinkwater. Vervangen is het advies, ook zonder lek.'),
   ('Staal en koper', 'Verzinkt staal uit de jaren vijftig tot zeventig roest van binnenuit. Eerst zakt de druk, dan komt er een speldenprik. Koper gaat lang mee, maar kan in beton of bij een slechte soldeerverbinding gaan lekken.'),
   ('Kunststof', 'Moderne leidingen lekken zelden in de buis. Als het misgaat, is het bij een koppeling die niet goed geperst is. Dat komt meestal in de eerste jaren na de bouw of verbouwing aan het licht.')]),
  ('Wat er gebeurt als u wacht', 'Een klein lek lijkt onschuldig. De schade loopt in stappen op.', [
   ('De eerste dagen', 'Stucwerk en hout nemen water op. U ziet een vlek of een bolle plek. Nu is het nog een kwestie van lek dichten en laten drogen.'),
   ('Na een paar weken', 'Er komt schimmel achter het behang of onder de vloer. Laminaat krult, deuren klemmen. Het herstel wordt duurder dan de reparatie van het lek zelf.'),
   ('Na maanden', 'Houten balken en vloerdelen gaan rotten. In een appartement loopt het door naar de buren, en dan komt de vraag wie wat betaalt. Vroeg bellen is hier echt goedkoper.')]),
  ('Verzekering en aansprakelijkheid', 'Wat wij weten uit de praktijk. Uw polis is leidend.', [
   ('Wat meestal gedekt is', 'Schade door een plotseling lek, zoals een gesprongen leiding, valt doorgaans onder de opstal- of inboedelverzekering. De kosten om het lek op te sporen vaak ook. De reparatie van de leiding zelf meestal niet.'),
   ('Wat meestal niet gedekt is', 'Schade die langzaam is ontstaan door slecht onderhoud, zoals verweerde kitnaden of een dak dat al jaren lekte. De verzekeraar vraagt daarom naar de oorzaak. Die zetten wij op de werkbon.'),
   ('Lek bij de buren', 'Komt het water van boven, bel dan eerst aan. De bovenbuur moet de kraan dichtdraaien. Wie de schade betaalt, hangt af van de oorzaak. Leg alles vast met foto\'s en meld het bij uw eigen verzekeraar.')]),
 ],
 'cv-ketel': [
  ('De meest voorkomende storingen', 'Vier klachten zijn samen goed voor het grootste deel van onze bezoeken.', [
   ('Druk te laag', 'Onder 1 bar valt de ketel uit. Bijvullen lost het op, maar zakt de druk binnen weken opnieuw, dan lekt er water weg of is het expansievat leeg. Dat vat vangt het uitzetten van het water op. Zonder werkend vat schommelt de druk bij elke stookbeurt.'),
   ('Wel verwarming, geen warm water', 'Of andersom. De driewegklep stuurt het water naar de radiatoren of naar de kraan. Blijft hij hangen, dan werkt één van de twee niet. Een bekend onderdeel dat we vaak kunnen vervangen zonder de ketel leeg te laten lopen.'),
   ('Ketel start en stopt', 'De ketel slaat aan, tikt en valt weer uit. Vaak is de ontsteking of de ionisatiepen vervuild, of krijgt de ketel te weinig lucht. Soms zit de condensafvoer dicht en loopt de ketel vol water.'),
   ('Storingscode', 'Schrijf de code op voordat u reset. Hij vertelt ons waar we moeten zoeken. Eén keer resetten mag. Komt de code terug, laat de ketel dan uit.')]),
  ('Repareren of vervangen?', 'Een eerlijke afweging hangt af van drie dingen.', [
   ('Leeftijd', 'Een cv-ketel gaat gemiddeld een jaar of vijftien mee. Bij een ketel van acht jaar loont repareren bijna altijd. Bij een ketel van zestien jaar wordt elk nieuw onderdeel een gok.'),
   ('Het onderdeel', 'Een pomp, een klep of een sensor is te overzien. Een lekkende warmtewisselaar is het hart van de ketel. Die vervangen kost een flink deel van een nieuw toestel.'),
   ('Hoe vaak', 'De derde storing in één winter zegt meer dan de leeftijd. We leggen de kosten van repareren en vervangen naast elkaar. U beslist.')]),
  ('Veiligheid', 'Een cv-ketel verbrandt gas. Een paar dingen moet u weten.', [
   ('Koolmonoxide', 'Bij slechte verbranding of een lekke rookgasafvoer komt koolmonoxide vrij. U ruikt en ziet het niet. Hoofdpijn en misselijkheid die buiten verdwijnen zijn een signaal. Hang een CO-melder in de ruimte waar de ketel hangt.'),
   ('Wie mag eraan werken', 'Werk aan een cv-ketel en de rookgasafvoer mag in Nederland alleen worden gedaan door een bedrijf met een wettelijk verplicht CO-certificaat. Vraag er gerust naar bij wie u ook inschakelt.'),
   ('Gaslucht', 'Ruikt u gas, open dan ramen en deuren, gebruik geen schakelaars en ga naar buiten. Bel daar het landelijke storingsnummer 0800-9009. Daarna pas de loodgieter.')]),
  ('Zo houdt u de ketel gezond', 'Tussen twee onderhoudsbeurten kunt u zelf veel doen.', [
   ('Druk controleren', 'Kijk eens per maand op de meter. Tussen 1,5 en 2 bar bij een koude installatie is goed. Vul bij met de vulslang en ontlucht de slang eerst, anders brengt u lucht in.'),
   ('Ontluchten', 'Tikt een radiator of blijft hij bovenaan koud, dan zit er lucht in. Zet de ketel uit, wacht tot de radiator is afgekoeld en open het ontluchtingsventiel tot er water komt. Controleer daarna de druk.'),
   ('Zomerstand', 'Laat de ketel in de zomer aan voor warm water en zet de thermostaat laag. Draai radiatorkranen af en toe open en dicht, zodat ze niet vast gaan zitten.')]),
 ],
 'lekdetectie': [
  ('Waarom eerst zoeken?', 'Hakken op de gok is de duurste manier om een lek te vinden.', [
   ('De vlek liegt', 'Water volgt de weg van de minste weerstand. Het loopt langs een leiding, over een balk of door een naad in het beton en komt meters verder tevoorschijn. Wie openmaakt waar het nat is, vindt daar vaak niets.'),
   ('Minder breekwerk', 'Met meetapparatuur bepalen we de plek op enkele tientallen centimeters. Dan gaat er één tegel uit in plaats van een halve badkamer. Bij een vloer met vloerverwarming is dat verschil het grootst.'),
   ('Een rapport', 'U krijgt op papier waar het lek zit, wat de oorzaak is en hoe het hersteld kan worden, met foto\'s. Verzekeraars en VvE\'s vragen daar bijna altijd om.')]),
  ('De meetmethodes', 'We combineren er meestal twee of drie. Welke hangt af van de leiding.', [
   ('Druktest', 'We sluiten een deel van de leiding af en zetten het onder druk. Zakt de druk, dan zit het lek in dat deel. Zo sluiten we stap voor stap uit: koud water, warm water, verwarming.'),
   ('Warmtebeeld', 'Een warmtecamera laat temperatuurverschillen zien. Een lekkende warmwaterleiding of cv-leiding tekent zich af als een warme vlek in de vloer of muur. Bij koud water werkt het omgekeerd, maar minder duidelijk.'),
   ('Luisteren', 'Water dat onder druk uit een leiding spuit, maakt geluid. Met een grondmicrofoon horen we waar dat het sterkst is. Dit werkt goed bij leidingen in beton en in de grond.'),
   ('Tracergas', 'We vullen de lege leiding met een onschadelijk gasmengsel. Het gas ontsnapt bij het lek en stijgt op door vloer of muur. Een gevoelige meter wijst de plek aan. Geschikt voor kleine lekken die geen geluid maken.'),
   ('Vochtmeting en camera', 'Met een vochtmeter brengen we in kaart hoe het vocht zich heeft verspreid. Een endoscoop kijkt via een klein gaatje achter een wand of in een koof.')]),
  ('Wanneer is lekdetectie zinvol?', 'Niet bij elk lek is meten nodig.', [
   ('Wel', 'De watermeter loopt en u ziet nergens water. De cv-druk zakt steeds en geen radiator lekt. Er is een vochtplek zonder duidelijke bron. Of er is een geschil met de buren of de VvE over waar het vandaan komt.'),
   ('Niet', 'U ziet het water uit een koppeling of sifon komen. Dan is het een gewone reparatie en betaalt u geen onderzoek. Dat zeggen we aan de telefoon als uw beschrijving daarop wijst.'),
   ('Zelf vooraf testen', 'Noteer de meterstand, gebruik twee uur geen water en kijk opnieuw. Doe de test nog eens met de kraan van de wc-stortbak dicht. Verschil tussen beide testen wijst op een doorlopend toilet.')]),
  ('Na de meting', 'Vinden is de helft. Daarna moet het dicht.', [
   ('Herstel', 'Zit het lek op een bereikbare plek, dan repareren we het vaak meteen. Ligt het diep in een vloer, dan bespreken we of openmaken of een nieuwe leiding omleggen de minste schade geeft.'),
   ('Drogen', 'De constructie is nat geworden. Afhankelijk van hoe lang het lekte, moet de vloer of muur weken drogen voordat u hem afwerkt. Meten met een vochtmeter laat zien wanneer het kan.'),
   ('Kosten verhalen', 'Veel opstalverzekeringen vergoeden de opsporing en het herstel van de gevolgschade. Stuur het rapport mee met uw melding. Wat u terugkrijgt bepaalt uw verzekeraar.')]),
 ],
 'kranen-sanitair': [
  ('Kraan repareren of vervangen', 'Een druppelende kraan hoeft niet meteen weg.', [
   ('Hoe een kraan dicht gaat', 'Oude kranen sluiten met een rubber leertje dat u dichtdraait. Moderne mengkranen hebben keramische schijven in een binnenwerk. Een leertje kost bijna niets. Een keramisch binnenwerk is duurder, maar nog altijd goedkoper dan een nieuwe kraan.'),
   ('Wanneer vervangen', 'Als het huis van de kraan is aangetast door kalk, als onderdelen niet meer te krijgen zijn of als de kraan aan de voet lekt. Bij een thermostaatkraan die niet meer regelt is een nieuw element vaak genoeg.'),
   ('Wat een druppel kost', 'Een kraan die elke seconde druppelt, verspilt duizenden liters per jaar. Bij een warmwaterkraan betaalt u ook het gas of de stroom om dat water te verwarmen.')]),
  ('Het toilet', 'De meeste klachten zitten in de stortbak, niet in de pot.', [
   ('Doorlopend toilet', 'U hoort het ruisen of ziet een straaltje langs de achterkant van de pot. De bodemklep sluit niet meer of de vlotter stopt te laat. Een doorlopende wc kan honderden liters per dag kosten. Het onderdeel vervangen duurt meestal kort.'),
   ('Inbouwreservoir', 'Bij een hangend toilet zit de bak in de muur. Via de bedieningsplaat kunnen we bij het binnenwerk. Er hoeft dus geen tegel uit voor een nieuwe vlotter of klep.'),
   ('Pot los of lek aan de voet', 'Een wc die beweegt of water bij de voet: de aansluiting op de afvoer is gaan schuiven. Dat lekt ongemerkt in de vloer. Laat dit niet lang zitten.')]),
  ('Nieuw sanitair plaatsen', 'Waar u op let als u iets nieuws wilt.', [
   ('Past het op wat er zit?', 'Een nieuwe wastafel of wc moet aansluiten op de bestaande afvoer en waterleiding. Een andere maat of plek betekent breekwerk. We meten vooraf op, zodat u weet wat de keuze voor een model in werk betekent.'),
   ('Waterdruk en doorstroming', 'Een regendouche vraagt meer water per minuut dan een gewone douchekop. Uw ketel of boiler en de leidingen moeten dat kunnen leveren. Anders wordt het een dun straaltje.'),
   ('Kitnaden en afdichting', 'De meeste lekkages in een badkamer komen niet uit een leiding, maar door een naad. We werken aansluitingen waterdicht af en zeggen het als een bestaande kitnaad aan vervanging toe is.')]),
  ('Kalk', 'Hard water is in grote delen van Nederland de stille oorzaak van slijtage.', [
   ('Wat kalk doet', 'Kalk zet zich af waar water wordt verwarmd of opdroogt: in de perlator, op de douchekop, in het binnenwerk van de kraan. De straal wordt dunner en de kraan gaat zwaar.'),
   ('Wat u zelf doet', 'Schroef de perlator van de kraan en leg hem een uur in schoonmaakazijn. Doe hetzelfde met de douchekop. Droog kranen na gebruik af als u in een gebied met hard water woont.'),
   ('Hoe hard is uw water?', 'Uw waterbedrijf vermeldt de hardheid per postcode op zijn website. Op onze plaatspagina\'s staat welk waterbedrijf bij u levert.')]),
 ],
}
