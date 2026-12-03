W = 3
P = "Bedrijfskunde"
R = "Ondernemingsrecht"

# ---------- MC bedrijfskunde ----------
mc("fb3-m01", W, P, "Een organisatie heeft veel hiërarchische lagen en elke leidinggevende stuurt maar een paar medewerkers aan. Hoe noem je zo'n organisatie?",
   ["Steil",
    "Plat",
    "Organisch",
    "Matrix"], 0,
   "Veel lagen en een kleine spanwijdte: een steile organisatie. Een platte organisatie heeft weinig lagen en een grote spanwijdte.")
mc("fb3-m02", W, P, "Een afdelingshoofd schoonmaak krijgt er de taak bij om het jaarbudget van het hele facilitair bedrijf mee op te stellen. Wat is dit?",
   ["Taakroulatie",
    "Taakverruiming",
    "Taakspecialisatie",
    "Taakverrijking"], 3,
   "Er komt een taak van een hoger niveau bij: taakverrijking. Bij taakverruiming komen er taken van hetzelfde niveau bij.")
mc("fb3-m03", W, P, "Wat is het belangrijkste nadeel van een matrixorganisatie voor een medewerker?",
   ["Er is maar één leidinggevende, dus weinig variatie in het werk",
    "Er is geen enkele vorm van coördinatie tussen afdelingen",
    "Twee leidinggevenden, met kans op tegenstrijdige opdrachten",
    "De medewerker mag alleen nog adviseren en niet uitvoeren"], 2,
   "In een matrix heeft een medewerker een lijnmanager en een projectleider. Dat geeft flexibiliteit, maar ook kans op tegenstrijdige opdrachten.")
mc("fb3-m04", W, P, "Welke structuur past het best bij een facilitair dienstverlener in een snel veranderende markt met veel unieke klantvragen?",
   ["Een mechanistische structuur met veel regels",
    "Een organische structuur met weinig hiërarchie",
    "Een steile lijnorganisatie",
    "Een machinebureaucratie"], 1,
   "Een complexe, veranderlijke omgeving vraagt om een organische structuur: flexibel, gedecentraliseerd, met onderlinge afstemming.")
mc("fb3-m05", W, P, "Wat teken je volgens de les in een organogram?",
   ["Functies en afdelingen met hun gezagsrelaties",
    "De namen van alle medewerkers",
    "Alleen de primaire processen",
    "De informele contacten tussen medewerkers"], 0,
   "Een organogram toont afdelingen, taken, gezagsopbouw en ondersteunende afdelingen. Je tekent functies en afdelingen, geen namen.")
mc("fb3-m06", W, P, "Welke structuur bestaat naast de formele structuur, en ontstaat vanzelf uit contacten en verhoudingen tussen medewerkers?",
   ["De organieke structuur",
    "De personele structuur",
    "De lijnstructuur",
    "De informele structuur"], 3,
   "De formele structuur (organiek en personeel) is vastgelegd. De informele structuur ontstaat in de praktijk: wie met wie praat, wie invloed heeft zonder formele functie.")

# ---------- MC ondernemingsrecht ----------
mc("fb3-m07", W, R, "Welke wet regelt de inschrijving van ondernemingen bij de KvK?",
   ["De Handelsnaamwet",
    "De Wet op de ondernemingsraden",
    "De Handelsregisterwet",
    "De Wet controle op rechtspersonen"], 2,
   "De Handelsregisterwet regelt de inschrijfplicht. Niet inschrijven is strafbaar via de WED.")
mc("fb3-m08", W, R, "Wat is het doel van de Wet controle op rechtspersonen (Wcor)?",
   ["Eerlijke concurrentie tussen ondernemingen bevorderen",
    "Fraude en financieel misbruik met rechtspersonen tegengaan",
    "De inspraak van werknemers regelen",
    "Handelsnamen beschermen tegen verwarring"], 1,
   "De Wcor is gericht op het tegengaan van fraude en financieel misbruik; de overheid kan vervolgen of de rechtspersoon laten ontbinden. Eerlijke concurrentie is het doel van de WED.")
mc("fb3-m09", W, R, "De eigenaar van een eenmanszaak overlijdt. Wat gebeurt er met de onderneming?",
   ["De erfgenamen worden de nieuwe eigenaar",
    "De eenmanszaak houdt automatisch op te bestaan en de schulden vervallen",
    "De onderneming wordt automatisch een bv",
    "De KvK wordt eigenaar tot er een koper is"], 0,
   "Het voortbestaan van de eenmanszaak is persoonsgebonden. Bij overlijden worden de erfgenamen eigenaar.")
mc("fb3-m10", W, R, "Welke belasting betaalt de eigenaar van een eenmanszaak over de winst?",
   ["Vennootschapsbelasting",
    "Dividendbelasting",
    "Geen belasting",
    "Inkomstenbelasting"], 3,
   "De eenmanszaak is geen rechtspersoon. De winst wordt gezien als inkomen van de eigenaar, die daarover inkomstenbelasting betaalt.")
mc("fb3-m11", W, R, "Een eenmanszaak gaat failliet. Wat is het gevolg voor de eigenaar?",
   ["Na het faillissement is de eigenaar altijd volledig schuldenvrij",
    "Het privévermogen van de eigenaar blijft altijd buiten schot",
    "De eigenaar gaat mee failliet; zonder akkoord blijven schulden bestaan",
    "Alleen het bedrijfsvermogen wordt gebruikt om schulden te betalen"], 2,
   "Faillissement van de eenmanszaak is faillissement van de eigenaar, en andersom. Na afloop is de eigenaar niet schuldenvrij, tenzij er een akkoord met de schuldeisers is.")
mc("fb3-m12", W, R, "Wat geldt voor de oprichting van een eenmanszaak?",
   ["Een notariële akte met statuten is verplicht",
    "Geen oprichtingsvoorschriften; wel inschrijven bij de KvK",
    "Er is een minimumkapitaal van € 45.000 nodig",
    "De oprichting moet worden goedgekeurd door de ondernemingsraad"], 1,
   "Voor een eenmanszaak gelden geen oprichtingsvoorschriften. Na de oprichting moet de onderneming wel worden ingeschreven in het handelsregister.")

# ---------- open ----------
op("fb3-o1", W, P, "Leg uit wat het verschil is tussen een mechanistische en een organische organisatie, en welke omgeving bij elk type past. Geef een facilitair voorbeeld.",
   "Mechanistisch: veel regels, procedures en hiërarchie, eerder centralisatie, gestandaardiseerd werk; past bij een stabiele, voorspelbare omgeving. Voorbeeld: een grote schoonmaakorganisatie met vaste werkprogramma's per object. Organisch: flexibel, weinig hiërarchie, decentralisatie, veel overleg en onderlinge afstemming; past bij een complexe, snel veranderende omgeving. Voorbeeld: een team dat hybride werkconcepten op maat ontwerpt voor verschillende klanten.",
   ["Mechanistisch juist uitgelegd met omgeving", "Organisch juist uitgelegd met omgeving", "Passende facilitaire voorbeelden"])
op("fb3-o2", W, R, "Noem drie gevolgen van het verschil tussen een rechtspersoon en een onderneming zonder rechtspersoonlijkheid (zoals de eenmanszaak). Noem het artikel dat de rechtspersonen opsomt.",
   "Art. 2:3 BW somt de privaatrechtelijke rechtspersonen op. Gevolgen: (1) aansprakelijkheid: bij een rechtspersoon is in beginsel de organisatie zelf aansprakelijk, bij een eenmanszaak de eigenaar met het hele vermogen; (2) faillissement: bij een eenmanszaak gaat de eigenaar mee failliet, bij een rechtspersoon in beginsel alleen de rechtspersoon; (3) belasting: de eigenaar van een eenmanszaak betaalt inkomstenbelasting, een bv of nv vennootschapsbelasting. Ook continuïteit (persoonsgebonden bij een eenmanszaak) en administratieplicht (jaarrekening voor rechtspersonen, art. 2:360 BW e.v.) zijn goede antwoorden.",
   ["Art. 2:3 BW genoemd", "Aansprakelijkheid juist", "Twee andere gevolgen juist"])
op("fb3-o3", W, R, "Leg uit wat de Handelsnaamwet regelt over het overdragen van een handelsnaam en over namen die op elkaar lijken. Noem de artikelen.",
   "Een handelsnaam is de naam waaronder een onderneming wordt gedreven. Volgens art. 2 Hnw kan een handelsnaam alleen worden overgedragen samen met de onderneming die de naam voert; alleen de naam verkopen kan niet (franchising is in de praktijk de uitzondering). Volgens art. 5 Hnw mag je geen handelsnaam voeren die zo veel lijkt op een eerder gevoerde handelsnaam dat er, gezien de aard van de ondernemingen en de plaats van vestiging, verwarring bij het publiek te duchten is.",
   ["Art. 2 Hnw: overdracht alleen met de onderneming", "Art. 5 Hnw: verbod bij verwarringsgevaar", "Factoren aard en plaats van vestiging genoemd"])

# ---------- casus ----------
cs("fb3-c1", W, P, "Structuur van Kinderopvang Zonnestraal",
   "Kinderopvang Zonnestraal (fictief) heeft 12 locaties in drie steden. Elke locatie heeft een locatiemanager met 15 pedagogisch medewerkers. De locatiemanagers vallen onder een regiomanager per stad, en de drie regiomanagers onder de directeur. Op het hoofdkantoor zitten de afdelingen Financiën, HR en Facilitair, die de directeur adviseren. Facilitair bepaalt wel welke schoonmaakmiddelen alle locaties moeten gebruiken. De pedagogisch medewerkers willen meer afwisseling en willen ook de inkoop van speelgoed voor hun locatie mogen doen.",
   [("Welke indeling (f, p, g of m) gebruikt Zonnestraal op het tweede niveau? Wat is de spanwijdte van een locatiemanager, en hoeveel lagen telt de lijn?",
     "Een g-indeling (geografisch: regio per stad). De spanwijdte van een locatiemanager is 15. De lijn telt vier lagen: directeur, regiomanagers, locatiemanagers, pedagogisch medewerkers. De hoofdkantoorafdelingen zijn staf en tellen niet mee.",
     ["g-indeling juist", "Spanwijdte 15", "Vier lagen, staf niet meegeteld"]),
    ("Welke relatie heeft de afdeling Facilitair met de locaties? Leg uit.",
     "Facilitair is een stafafdeling die adviseert, maar met een functionele relatie (functionele staf) op haar vakgebied: ze kan de locaties dwingend voorschrijven welke schoonmaakmiddelen ze gebruiken, zonder dat er een gezagsverhouding is met de locatiemedewerkers.",
     ["Staf herkend", "Functionele relatie met dwingende aanwijzing uitgelegd"]),
    ("De medewerkers willen meer afwisseling en inkoop van speelgoed doen. Welk motief voor arbeidsverdeling en welke vorm van werkstructurering herken je? Geef een kritische kanttekening.",
     "Het sociale (gedragskundige) motief: werk aantrekkelijk maken en ontplooiing bieden. Inkoop van speelgoed erbij doen is een taak met regelende verantwoordelijkheid; als die van een hoger niveau komt (nu bij de locatiemanager of het hoofdkantoor), is het taakverrijking. Kanttekening: het kostenmotief en bestuursmotief spelen ook mee; decentrale inkoop kan duurder zijn (minder inkoopvoordeel) en lastiger te besturen. Volgens de les spelen alle vier de motieven altijd een rol.",
     ["Sociaal motief juist", "Taakverrijking (of taakverruiming met onderbouwing)", "Kanttekening met een ander motief"])])
cs("fb3-c2", W, R, "Fietskoerier Bram",
   "Bram (fictief) start een fietskoeriersdienst als eenmanszaak onder de naam 'PostNL Fietsdienst'. Na een jaar heeft Bram 55 koeriers in dienst, de meeste met een tijdelijk contract voor een paar uur per week. Bram heeft de onderneming nooit ingeschreven bij de KvK. Er is een schuld van € 40.000 bij een fietsleverancier ontstaan die de zaak niet kan betalen.",
   [("Bespreek de keuze van de handelsnaam. Noem het artikel.",
     "De naam lijkt sterk op de handelsnaam van PostNL, een bekende onderneming in dezelfde branche (post- en pakketbezorging). Volgens art. 5 Hnw is het verboden een handelsnaam te voeren die zo veel lijkt op een eerder gevoerde naam dat er verwarring bij het publiek te duchten is, gelet op de aard van de ondernemingen en de plaats van vestiging. Omdat de diensten vergelijkbaar zijn en PostNL landelijk werkt, is verwarring waarschijnlijk: Bram mag de naam niet gebruiken. Daarnaast speelt mogelijk ook merkenrecht (BVIE).",
     ["Art. 5 Hnw genoemd", "Verwarringsgevaar toegepast op aard en plaats", "Conclusie: naam niet toegestaan"]),
    ("Moet Bram een ondernemingsraad instellen? Onderbouw met het artikel.",
     "Ja. Volgens art. 2 WOR moet een ondernemer die een onderneming in stand houdt waarin ten minste 50 personen werkzaam zijn, een OR instellen. Met 55 koeriers is dat het geval. Tijdelijke contracten en kleine contracten tellen mee, en de WOR geldt ook voor een eenmanszaak.",
     ["Ja, met art. 2 WOR en getalscriterium 50", "Tijdelijke en kleine contracten tellen mee; WOR geldt ook voor eenmanszaak"]),
    ("Wat zijn de gevolgen van het niet inschrijven en van de schuld bij de fietsleverancier?",
     "Niet inschrijven: de onderneming bestaat wel (inschrijving is geen oprichtingseis), maar Bram overtreedt de inschrijfplicht van de Handelsregisterwet; dat is een economisch delict (WED) waarvoor een boete kan volgen. Schuld: de eenmanszaak is geen rechtspersoon, dus Bram is met het hele privévermogen aansprakelijk voor de € 40.000. Gaat de zaak failliet, dan gaat Bram persoonlijk failliet en is Bram daarna niet schuldenvrij, tenzij er een akkoord komt.",
     ["Niet inschrijven: bestaat wel, maar strafbaar via WED", "Aansprakelijkheid met privévermogen", "Gevolg faillissement juist"])])
cs("fb3-c3", W, R, "Ondernemingsraad bij Facilitair Bedrijf Unico",
   "Facilitair Bedrijf Unico (fictief) heeft 180 medewerkers en een ondernemingsraad. De directie wil drie dingen: (1) de beveiliging uitbesteden aan een extern bedrijf, (2) een nieuwe regeling invoeren voor reiskostenvergoedingen, en (3) volgende maand een nieuwe koffieautomaat kiezen voor de kantine.",
   [("Welk recht heeft de OR bij besluit 1 en bij besluit 2? Noem de artikelen.",
     "Besluit 1, beveiliging uitbesteden: een belangrijk organisatorisch besluit (werkzaamheden overdragen aan een ander), dus adviesrecht volgens art. 25 WOR. Het advies is niet vrijblijvend. Besluit 2, reiskostenregeling: een regeling op het gebied van het sociale beleid (secundaire arbeidsvoorwaarden), dus instemmingsrecht volgens art. 27 WOR.",
     ["Besluit 1: adviesrecht, art. 25 WOR", "Besluit 2: instemmingsrecht, art. 27 WOR"]),
    ("Heeft de OR bij besluit 3 adviesrecht of instemmingsrecht? Leg uit, en geef aan wat dit betekent voor de directie.",
     "Waarschijnlijk geen van beide: een koffieautomaat kiezen is geen belangrijk organisatorisch of financieel-economisch besluit (art. 25 WOR) en geen regeling over het sociale beleid (art. 27 WOR). De directie kan dit zelf beslissen. Het blijft verstandig de OR te informeren. Kritisch: zou de keuze gevolgen hebben voor arbeidsomstandigheden of het personeel (bijvoorbeeld kosten voor medewerkers), dan kan de beoordeling anders uitvallen.",
     ["Conclusie: geen advies- of instemmingsrecht, met uitleg", "Gevolg voor de directie en kanttekening"])])
