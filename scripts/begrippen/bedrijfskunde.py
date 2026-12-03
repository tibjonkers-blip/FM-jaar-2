"""Begrippen Facilitaire Bedrijfskunde (7S-model en ondernemingsrecht), per les.
Alles komt uit de samenvattingen in scripts/samenvattingen/bedrijfskunde/. Waar de samenvatting zegt dat iets een
gangbare invulling is (de slide was een afbeelding of gaf alleen de naam), staat dat in de uitleg.
Zie inkoop_recht.py voor de velden.
"""
from begrip import b

G = " (Gangbare invulling: de slide noemt alleen de naam of toont een afbeelding.)"

B = [
    # ---------------- Hoorcollege 1.1: inleiding en ontwikkeling organisatiekunde
    b("fb-w1-inl", "Organisatie", "Een doelgericht samenwerkingsverband dat blijvend is. Drie kenmerken: samenwerkingsvorm, doelgericht en continuïteit."),
    b("fb-w1-inl", "Synergie-effect", "Het resultaat van het geheel is groter dan de optelsom van de losse prestaties.", ook=("synergie",)),
    b("fb-w1-inl", "Bedrijf", "Een organisatie die goederen en/of diensten voortbrengt met het doel die op een afzetmarkt te verkopen."),
    b("fb-w1-inl", "Onderneming", "Een bedrijf dat altijd gericht is op het maken van winst."),
    b("fb-w1-inl", "Scientific Management", "Stroming (ca. 1900-1935) als reactie op inefficiëntie: lopende band, taakverdeling, tijdstudies en standaardisatie voor maximale efficiëntie.", ook=("wetenschappelijk management",)),
    b("fb-w1-inl", "Human Relations-benadering", "Stroming (ca. 1935-1955) als reactie op de te technische aanpak: aandacht voor motivatie, samenwerking en sociale relaties van het individu.", ook=("human relations",)),
    b("fb-w1-inl", "Systeemtheorie", "Stroming (ca. 1955-2000) die de organisatie ziet als samenhangend geheel, met oog voor interne en externe factoren en een balans tussen mens, structuur en omgeving."),
    b("fb-w1-inl", "Economisch kringloopmodel", "Model dat laat zien hoe geld en goederen rondgaan tussen consumenten (huishoudens), producenten, banken en de overheid.", ook=("kringloopmodel",)),
    b("fb-w1-inl", "7S-model", "Model van McKinsey met zeven samenhangende aspecten van een organisatie: strategy, structure, systems, staff, style, skills en shared values. Verandert één S, dan raakt dat de andere.", ook=("7S-model van McKinsey", "McKinsey")),

    # ---------------- Hoorcollege 1.2: strategie
    b("fb-w1-str", "Strategisch management", "Hoe de gestelde organisatiedoelen kunnen worden bereikt en op welke uitgedachte manier."),
    b("fb-w1-str", "Missie", "Uitspraken over het brede doel van de organisatie, haar waarden en haar plaats in de wereld: waarom bestaan we?"),
    b("fb-w1-str", "Visie", "Een toekomstbeeld op lange termijn: hoe ziet de toekomst van de organisatie eruit?"),
    b("fb-w1-str", "Ondernemingsplanning", "Proces in drie fasen: strategieontwikkeling, planontwikkeling, en uitvoering, controle en bijsturing.", ook=("businessplan", "ondernemingsplan")),
    b("fb-w1-str", "BCG-model", "Model voor de interne analyse van de productportfolio op relatief marktaandeel en marktgroei: question mark, star, cash cow en dog.", ook=("BCG-matrix", "Boston Consulting Group")),
    b("fb-w1-str", "Cash cow", "Product in het BCG-model met een hoog relatief marktaandeel in een markt met weinig groei: zeer winstgevend, stabiele inkomsten."),
    b("fb-w1-str", "Vijfkrachtenmodel", "Model van Porter voor de meso-omgeving: concurrentie tussen bestaande bedrijven, nieuwe toetreders, macht van afnemers, macht van leveranciers en substituten.", ook=("vijfkrachtenmodel van Porter", "five forces")),
    b("fb-w1-str", "DESTEP", "Indeling voor de macroanalyse van trends waarop de organisatie nauwelijks invloed heeft: demografisch, economisch, sociaal-maatschappelijk, technologisch, ecologisch en politiek."),
    b("fb-w1-str", "Confrontatiematrix", "Matrix waarin je kansen en bedreigingen tegenover sterktes en zwaktes zet om tot strategische opties te komen."),
    b("fb-w1-str", "Strategische kloof", "Het verschil tussen wat je bij ongewijzigd beleid bereikt en wat je wilt bereiken; is die te groot, dan ontwikkel je een nieuwe strategie."),
    b("fb-w1-str", "Emerging strategy", "De strategie die werkelijk ontstaat doordat de bedachte strategie (intended strategy) zich aanpast aan wat er in de omgeving gebeurt.", ook=("emergent strategy",)),
    b("fb-w1-str", "Concurrentiestrategieën van Porter", "Strategieën om concurrentievoordeel te halen: kostenleiderschap, differentiatie en focus." + G, ook=("generieke strategieën",)),
    b("fb-w1-str", "Groeistrategieën van Ansoff", "Vier groeirichtingen met bestaande of nieuwe producten en markten: marktpenetratie, productontwikkeling, marktontwikkeling en diversificatie.", ook=("Ansoff", "Ansoff-matrix")),
    b("fb-w1-str", "Diversificatie", "Groeistrategie van Ansoff: een nieuw product op een nieuwe markt (slagingskans ca. 5%), gerelateerd binnen de bedrijfskolom of ongerelateerd daarbuiten."),
    b("fb-w1-str", "Waardestrategieën van Treacy en Wiersema", "Kies één waardediscipline om in uit te blinken: operational excellence, product leadership of customer intimacy.", ook=("Treacy en Wiersema", "waardedisciplines")),
    b("fb-w1-str", "Blauwe oceaan", "Een nieuwe marktruimte zonder directe concurrentie, gecreëerd door innovatie (Kim en Mauborgne). Tegenover de rode oceaan, waar iedereen binnen dezelfde grenzen strijdt.", ook=("blue ocean",)),

    # ---------------- Hoorcollege 2.2: structure en systems
    b("fb-w2-ss", "Organisatiestructuur", "Hoe functies zijn verdeeld, wie welke bevoegdheden en verantwoordelijkheden heeft en hoe de coördinatie plaatsvindt.", ook=("structuur", "structure")),
    b("fb-w2-ss", "Structure follows strategy", "De structuur is een middel om de doelen te bereiken en wordt ingericht op basis van de strategie (het waarom)."),
    b("fb-w2-ss", "Motieven van arbeidsverdeling", "Bij het verdelen van werk spelen altijd vier motieven: het bestuursmotief, het kostenmotief, het sociale (gedragskundige) motief en het maatschappelijke motief.", ook=("vier motieven",)),
    b("fb-w2-ss", "Sociaal motief", "Motief van arbeidsverdeling: het werk moet aantrekkelijk blijven en mogelijkheden tot ontplooiing bieden, bijvoorbeeld variatie in het werk.", ook=("gedragskundig motief",)),
    b("fb-w2-ss", "Interne differentiatie", "Werkzaamheden die naar hun aard bij elkaar horen worden samengevoegd: een indeling naar functie (f-indeling).", ook=("f-indeling",)),
    b("fb-w2-ss", "Interne specialisatie", "Werkzaamheden van verschillende disciplines worden samengevoegd rond één product (p), gebied (g) of markt (m)."),
    b("fb-w2-ss", "Taakroulatie", "Werkstructurering waarbij medewerkers op gezette tijden elkaars taken overnemen."),
    b("fb-w2-ss", "Taakverruiming", "Werkstructurering waarbij er taken van hetzelfde niveau bijkomen." + G),
    b("fb-w2-ss", "Taakverrijking", "Werkstructurering waarbij er een taak van een hoger niveau bijkomt, zoals een afdelingshoofd dat ook directietaken doet."),
    b("fb-w2-ss", "Spanwijdte", "Het aantal medewerkers dat direct onder één leidinggevende valt.", ook=("span of control", "horizontale spanwijdte")),
    b("fb-w2-ss", "Spandiepte", "Het aantal hiërarchische lagen in een organisatie; staffuncties tellen niet mee.", ook=("depth of control",)),
    b("fb-w2-ss", "Staf", "Afdeling die de lijn ondersteunt en alleen adviesbevoegdheid heeft, bijvoorbeeld HRM.", ook=("staffunctie",)),
    b("fb-w2-ss", "Functionele staf", "Stafafdeling die dwingende aanwijzingen kan geven zonder dat er een gezagsverhouding is (functionele relatie).", ook=("functionele relatie",)),
    b("fb-w2-ss", "Machinebureaucratie", "Configuratie van Mintzberg met de technostructuur dominant en coördinatie door standaardisatie van werkprocessen: veel regels, stabiele omgeving. Voorbeeld McDonald's."),
    b("fb-w2-ss", "Professionele bureaucratie", "Configuratie van Mintzberg met de uitvoerende kern dominant en coördinatie door standaardisatie van vaardigheden: professionals met veel vrijheid, zoals een ziekenhuis."),
    b("fb-w2-ss", "Adhocratie", "Configuratie van Mintzberg (innovatieve organisatie): creatief en organisch, coördinatie door onderlinge afstemming, vaak project- of matrixorganisatie.", ook=("innovatieve organisatie",)),
    b("fb-w2-ss", "Systeem", "Een coherent geheel van elementen met wederkerige afhankelijkheid, waarbij het geheel meer is dan de som van de delen."),
    b("fb-w2-ss", "Waardeketen", "Model van Porter met primaire activiteiten (logistiek, operaties, marketing en verkoop, service) en ondersteunende activiteiten. FM valt onder infrastructuur.", ook=("waardeketen van Porter",)),
    b("fb-w2-ss", "ITO-model", "Een proces zet input via throughput om in output.", ook=("input-throughput-output",)),
    b("fb-w2-ss", "Primair proces", "Proces waarin het product of de dienst tot stand komt en dat direct waarde levert voor de klant. Welk proces primair is, hangt af van de organisatie.", ook=("primaire processen",)),

    # ---------------- Werkcollege 3.1: structure
    b("fb-w3-wc", "Matrixorganisatie", "Organisatiestelsel dat een combinatie is van een lijn- en een projectorganisatie.", ook=("matrix",)),
    b("fb-w3-wc", "Mechanistische organisatie", "Organisatie die past bij een stabiele omgeving, met veel regels en hiërarchie en eerder centralisatie dan decentralisatie."),

    # ---------------- Recht les 1: algemene aspecten en de eenmanszaak
    b("fb-w3-or", "Rechtspersoon", "Organisatie die zelf drager is van rechten en plichten en in beginsel zelf aansprakelijk is voor haar schulden: vereniging, coöperatie, onderlinge waarborgmaatschappij, nv, bv en stichting.", art="art. 2:3 BW"),
    b("fb-w3-or", "Handelsnaam", "De naam waaronder een onderneming wordt gedreven. Alleen over te dragen samen met de onderneming.", art="art. 2 Hnw"),
    b("fb-w3-or", "Merk", "Teken dat onderscheidend vermogen geeft aan producten of diensten: woord-, beeld-, kleur- of vormmerk. Geregeld in het BVIE.", ook=("merkenrecht",)),
    b("fb-w3-or", "Handelsregister", "Openbaar register bij de KvK voor informatievoorziening en rechtszekerheid; iedere onderneming is inschrijfplichtig (Handelsregisterwet).", ook=("KvK",)),
    b("fb-w3-or", "Ondernemingsraad", "Orgaan waarmee het personeel invloed heeft op de directie en het beleid; verplicht vanaf 50 personen die in de onderneming werken.", art="art. 2 WOR", ook=("OR",)),
    b("fb-w3-or", "Adviesrecht", "Recht van de OR om advies te geven over belangrijke bedrijfsorganisatorische of financieel-economische besluiten; het advies is niet vrijblijvend.", art="art. 25 WOR"),
    b("fb-w3-or", "Instemmingsrecht", "Recht van de OR om in te stemmen met besluiten over het sociale beleid, zoals regelingen over secundaire arbeidsvoorwaarden.", art="art. 27 WOR"),
    b("fb-w3-or", "Eenmanszaak", "Onderneming met één eigenaar, geen rechtspersoon. De eigenaar is met het gehele eigen vermogen aansprakelijk; personeel mag."),

    # ---------------- Hoorcollege 4.2: staff en style
    b("fb-w4-ss", "Drie B's", "Binden (aantrekken), boeien (motiveren en betrokken houden) en behouden (ongewenst verloop voorkomen).", ook=("binden, boeien, behouden",)),
    b("fb-w4-ss", "Personeelsbeleid", "Het strategische, externe en toekomstgerichte deel van HRM: inspelen op markt, technologie en samenleving. Tegenover personeelsbeheer (operationeel, intern)."),
    b("fb-w4-ss", "HRM-model van Ulrich", "Vier rollen van HR: strategische partner, change agent, employee champion en administratief expert.", ook=("Ulrich",)),
    b("fb-w4-ss", "IDU-model", "Model voor de personeelsstroom (instroom, doorstroom en uitstroom) met als doel de juiste persoon op de juiste plaats.", ook=("instroom, doorstroom, uitstroom",)),
    b("fb-w4-ss", "Secundaire arbeidsvoorwaarden", "Arbeidsvoorwaarden naast het salaris, zoals pensioen, een auto van de zaak of extra verlof."),
    b("fb-w4-ss", "Theorie X en Y", "Mensbeelden van McGregor: X gaat uit van luie medewerkers die controle nodig hebben (autocratisch), Y van medewerkers die verantwoordelijkheid willen (participatief).", ook=("McGregor",)),
    b("fb-w4-ss", "Situationeel leiderschap", "Model van Hersey en Blanchard: de leider past de stijl (S1 instrueren, S2 begeleiden, S3 ondersteunen, S4 delegeren) aan het ontwikkelingsniveau van de medewerker aan.", ook=("Hersey en Blanchard",)),
    b("fb-w4-ss", "Contingentietheorie van Fiedler", "Een leider heeft een vaste stijl (taak- of relatiegericht); effectiviteit hangt af van de match met de situatie: relatie, taakstructuur en machtspositie.", ook=("Fiedler",)),
    b("fb-w4-ss", "Managerial Grid", "Model van Blake en Mouton met aandacht voor de taak (eerste getal) en voor de mens (tweede getal), elk 1 tot 9. 9.9 is teamgericht management.", ook=("Blake en Mouton",)),
    b("fb-w4-ss", "Mediation", "Directe conflictinterventie waarbij een onafhankelijke buitenstaander de partijen helpt zelf tot een oplossing te komen."),
    b("fb-w4-ss", "Arbitrage", "Directe conflictinterventie waarbij een persoon of commissie een uitspraak doet."),
    b("fb-w4-ss", "Rationele besluitvorming", "Besluitvorming op basis van onderzoek in drie fasen: probleemdefinitie, mogelijke oplossingen en keuze."),
    b("fb-w4-ss", "Behoeftepiramide van Maslow", "Vijf lagen behoeften, van onder naar boven: fysiologisch, veiligheid, sociaal, waardering en zelfontplooiing. Eerst de lagere behoefte.", ook=("Maslow",)),
    b("fb-w4-ss", "Linking pin", "Model van Likert: de leidinggevende is de verbindende schakel tussen de eigen afdeling en de laag erboven.", ook=("linking-pinmodel",)),

    # ---------------- Recht les 2: vereniging, nv, bv en stichting
    b("fb-w5-or", "Vereniging", "Rechtspersoon met leden, gericht op een bepaald doel anders dan winst verdelen onder de leden. Ontstaat door een meerzijdige rechtshandeling: mondeling, schriftelijk of bij notariële akte.", art="art. 2:26 BW"),
    b("fb-w5-or", "Algemene ledenvergadering", "Het hoogste orgaan van de vereniging: heeft alle bevoegdheden die niet aan het bestuur of anderen zijn toegekend.", art="art. 2:40 BW", ook=("ALV",)),
    b("fb-w5-or", "Naamloze vennootschap", "Rechtspersoon met een in aandelen verdeeld kapitaal; aandelen zijn vrij verhandelbaar. Minimumkapitaal € 45.000.", art="art. 2:64 BW", ook=("nv",)),
    b("fb-w5-or", "Besloten vennootschap", "Rechtspersoon met een in aandelen verdeeld kapitaal, aandelen vaak minder vrij verhandelbaar (blokkeringsregeling); geen minimumkapitaal.", art="art. 2:175 BW", ook=("bv",)),
    b("fb-w5-or", "Directeur-grootaandeelhouder", "Bestuurder die zelf (een groot deel van) de aandelen van de bv houdt.", ook=("DGA",)),
    b("fb-w5-or", "Stichting", "Rechtspersoon zonder leden die met een daartoe bestemd vermogen een doel verwezenlijkt; uitkeringen aan oprichters of bestuurders zijn niet toegestaan.", art="art. 2:285 BW"),

    # ---------------- Hoorcollege 6.2: skills en shared values
    b("fb-w6-sv", "Skills", "De kennis, vaardigheden en houding (competenties) waarover de organisatie moet beschikken om nu en straks succesvol te zijn.", ook=("competenties",)),
    b("fb-w6-sv", "Unieke sleutelpositie", "Waarin de organisatie zich onderscheidt; bepaalt welke sleutelvaardigheden (kerncompetenties) nodig zijn.", ook=("sleutelvaardigheden", "kerncompetenties")),
    b("fb-w6-sv", "Golden circle", "Model van Simon Sinek: succesvolle organisaties beginnen bij het waarom, daarna het hoe en het wat."),
    b("fb-w6-sv", "Integrale kwaliteitszorg", "Kwaliteitszorg die de hele organisatie omvat en uitgaat van relatieve kwaliteit: aansluiten bij de wensen van de klant.", ook=("TQM", "total quality management")),
    b("fb-w6-sv", "PDCA-cirkel", "Verbetercyclus van Deming: Plan, Do, Check, Act.", ook=("PDCA", "Deming-cirkel")),
    b("fb-w6-sv", "INK-managementmodel", "Model met tien aandachtsgebieden: vijf organisatiegebieden, vier resultaatgebieden en verbeteren en vernieuwen.", ook=("INK",)),
    b("fb-w6-sv", "Balanced Scorecard", "Instrument dat doelen vertaalt naar kritische succesfactoren (wat) en meetbare prestatie-indicatoren (hoeveel).", ook=("BSC",)),
    b("fb-w6-sv", "KPI", "Kritische prestatie-indicator: de meetbare waarde waarmee je controleert of je op koers ligt, bijvoorbeeld een rapportcijfer van minstens 7,5.", ook=("kritische prestatie-indicator",)),
    b("fb-w6-sv", "Kaizen", "Japanse filosofie van continu verbeteren, waarin kwaliteit het referentiekader is voor alles wat de organisatie doet."),
    b("fb-w6-sv", "Shared values", "De gedeelde waarden: de cultuur in het midden van het 7S-model, die alle andere S'en verbindt.", ook=("gedeelde waarden",)),
    b("fb-w6-sv", "Cultuurniveaus van Schein", "Drie niveaus van cultuur: artefacten (zichtbaar), beleden waarden (wat de organisatie uitdraagt) en onderliggende waarden (onbewuste basisveronderstellingen).", ook=("Schein",)),
    b("fb-w6-sv", "Rolcultuur", "Cultuurtype van Harrison en Handy: iedereen houdt zich aan de formele rol, veel regels; macht laag gespreid en weinig samenwerking. Past bij de machinebureaucratie."),
    b("fb-w6-sv", "Taakcultuur", "Cultuurtype van Harrison en Handy: zelfstandige professionals werken samen aan complexe taken; past bij de adhocratie."),
    b("fb-w6-sv", "Machtsafstand", "Cultuurdimensie van Hofstede: in hoeverre minder machtigen een ongelijke verdeling van macht accepteren."),
    b("fb-w6-sv", "Onzekerheidsvermijding", "Cultuurdimensie van Hofstede: in hoeverre mensen zich bedreigd voelen door onzekere situaties en die met regels proberen te voorkomen."),
]
