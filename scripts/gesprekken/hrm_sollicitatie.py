# Sollicitatiegesprekken (workshop 2). Functie uit de workshop: Coördinator Facilitair Servicepunt.
# De acteur speelde in de workshop drie kandidaten: doorvragen achter onzekerheid, feiten onderscheiden en structuur bewaken bij lange antwoorden.

VACATURE = ("De vacature: Coördinator Facilitair Servicepunt. Je stuurt zes facilitaire medewerkers aan, coördineert storingsmeldingen, "
            "plant werkzaamheden, hebt contact met interne klanten, bewaakt de servicekwaliteit en denkt mee over procesverbeteringen. "
            "Selectiecriteria: leidinggeven, prioriteiten stellen, klantgericht communiceren, kwaliteitsgericht werken en analytisch en initiatiefrijk handelen.")

G("sol-onzeker", "sollicitatie", "De onzekere kandidaat",
  "Kim lijkt weinig ervaring te hebben, maar zegt vooral weinig. Haal het gedrag boven tafel.",
  ("Kim Verhoef", "kandidaat, 27 jaar, nu medewerker servicedesk bij een hogeschool"),
  "Jij bent leidinggevende van het facilitaire team en voert het eerste gesprek. Je hebt tien minuten.",
  [VACATURE,
   "Kim werkt drie jaar op de servicedesk van een hogeschool en heeft nog nooit formeel leidinggegeven. Op papier is Kim een twijfelgeval. "
   "De recruiter schreef erbij: 'Komt onzeker over, maar collega's noemen Kim de rots in de branding.'"],
  ["Kim heeft geen leidinggevende functie gehad", "Het cv noemt 'meedenken bij calamiteiten', zonder voorbeeld"],
  ["Open professioneel in zes stappen", "Onderzoek met STARR of Kim kan leidinggeven en prioriteiten stellen", "Sluit af met een concrete reactietermijn"],
  "Kim zwakt de eigen ervaring af en geeft korte antwoorden. Neem 'nee' niet aan als eindpunt en vul niets in voor Kim.",
  "(Kim komt binnen, geeft je een hand en gaat wat voorzichtig zitten.) Goedemorgen.",
  "Je bent Kim Verhoef, 27 jaar, sinds drie jaar medewerker op de servicedesk van een hogeschool. Je solliciteert op Coördinator Facilitair Servicepunt. "
  "Je bent zenuwachtig en bescheiden: je geeft korte antwoorden en zwakt je ervaring af ('Ik heb nooit echt leidinggegeven'). "
  "Wat je pas vertelt als de gespreksvoerder rustig en open doorvraagt naar een concrete situatie: vorig jaar viel op de open dag het registratiesysteem uit "
  "met zestig wachtende bezoekers. Je liet twee collega's papieren lijsten maken, splitste de rij in twee groepen en belde de IT-dienst; na twintig minuten "
  "liep het weer en niemand ging weg. Daarna vroeg de teamleider je een noodprocedure te schrijven. Achteraf had je de leiding eerder willen inlichten. "
  "Bij gesloten of suggestieve vragen zeg je alleen 'ja' of 'nee'. Als de gespreksvoerder je ervaring wegzet ('dus je hebt geen ervaring'), word je nog onzekerder. "
  "Als de gespreksvoerder een eigen verhaal gaat vertellen, knik je en zeg je weinig.",
  [
    B("Openen en contact maken", "Regulerend", "Open het gesprek.", [
        O("goed", "Welkom, Kim. Ik ben leidinggevende van het facilitaire team. We hebben ongeveer tien minuten: eerst jouw motivatie, dan vragen over je ervaring en daarna ruimte voor jouw vragen. Vind je het goed dat ik aantekeningen maak?",
          "Sterke opening: welkom, wie je bent, doel en duur, de opbouw en toestemming voor aantekeningen. Zo geef je een onzekere kandidaat houvast. Begin straks met een open vraag.",
          "Ja, prima. Dank je. Ik ben wel een beetje zenuwachtig, eerlijk gezegd."),
        O("matig", "Welkom, Kim, fijn dat je er bent! Ik ben leidinggevende van het facilitaire team en ik heb je brief met veel plezier gelezen. Zullen we meteen maar beginnen? Vertel eens, waarom wil je deze baan eigenlijk?",
          "Hartelijk, maar je slaat doel, duur, opbouw en toestemming voor aantekeningen over. Kim weet niet waar het gesprek heen gaat, en dat maakt een onzekere kandidaat nog onzekerder.",
          "Eh... ja. Nou, ik zag de vacature en ik dacht: dat lijkt me wel wat."),
        O("zwak", "Goedemorgen. Ik heb je cv gelezen, dus dat slaan we over. Je werkt nu drie jaar op de servicedesk, klopt dat?",
          "Geen opening: je noemt doel, duur en opbouw niet, en je begint met een gesloten vraag over iets wat al in het cv staat. Volgens de workshop herhaal je geen cv-feiten, maar laat je opvallende zaken toelichten.",
          "Ja, klopt."),
    ]),
    B("Motivatie en functiebeeld", "Luisteren", "Vraag naar de motivatie van Kim.", [
        O("goed", "Neem gerust de tijd. Wat sprak je aan in deze functie?",
          "Open vraag over de functie, met een geruststellend zinnetje ervoor. Dat geeft ruimte zonder druk.",
          "Ik regel nu al veel op de servicedesk. Als er iets misgaat, kijken collega's vaak naar mij. Dus coördineren lijkt me leuk. Al heb ik nog nooit officieel leidinggegeven."),
        O("matig", "Waarom wil je eigenlijk weg bij je huidige werkgever?",
          "Wel open, maar de vraag gaat over weggaan in plaats van over deze functie. Bij een onzekere kandidaat roept dat eerder verdediging op dan motivatie.",
          "Weg? Nee, ik heb het daar prima. Ik zoek meer uitdaging, denk ik. Collega's kijken vaak naar mij als er iets misgaat, maar ik heb nooit echt leidinggegeven."),
        O("zwak", "Je bent toch wel gemotiveerd voor een leidinggevende rol?",
          "Gesloten en suggestief: er is maar één goed antwoord. Je krijgt 'ja' en weet daarna niets meer. Vervang zo'n vraag door 'wat' of 'hoe'.",
          "Ja, ja, zeker. Al heb ik nog nooit echt leidinggegeven."),
    ]),
    B("Informatie verzamelen", "Luisteren", "Kim heeft geen formele leidinggevende ervaring. Onderzoek wat er wél is.", [
        O("goed", "Je zegt dat collega's naar je kijken als er iets misgaat. Kun je een concrete situatie noemen waarin dat gebeurde?",
          "Precies goed: je pakt een detail uit het antwoord op (LSD) en vraagt naar één echt gebeurde situatie. Dat is de S van STARR.",
          "Eh, ja. Vorig jaar op de open dag viel het registratiesysteem uit. Toen heb ik het een beetje opgevangen."),
        O("matig", "Dat is helemaal niet erg, hoor. Leidinggeven leer je vanzelf in de praktijk, en wij hebben een goed inwerkprogramma.",
          "Vriendelijk bedoeld, maar je geeft een mening en advies in plaats van informatie te verzamelen (OMA: oordeel, mening en advies thuislaten). Je weet nog steeds niet wat Kim kan.",
          "Oké. Ja, hopelijk. Ik heb wel eens iets opgevangen op de open dag, toen het systeem uitviel, maar dat was niet echt leidinggeven."),
        O("zwak", "Dus je hebt eigenlijk geen ervaring met leidinggeven? Dat is wel een belangrijke eis.",
          "Je trekt een conclusie voordat je hebt doorgevraagd (ANNA: altijd navragen, nooit aannemen) en zet de kandidaat onder druk. De kans dat Kim nog iets laat zien, wordt kleiner.",
          "Nee... niet echt. Ja, één keer op de open dag, toen het systeem uitviel, maar dat stelde niks voor. Misschien is dit toch geen goed idee."),
    ]),
    B("STARR: taak en actie", "Luisteren", "Vraag door op die situatie: wat deed Kim zelf?", [
        O("goed", "Wat was op dat moment jouw taak, en wat deed je zelf, stap voor stap?",
          "Je vraagt naar de T en de A van STARR en naar concreet gedrag van Kim zelf. 'Stap voor stap' helpt een kandidaat die kort antwoordt.",
          "Ik stond er gewoon als baliemedewerker. Maar er stonden zestig bezoekers te wachten. Ik heb twee collega's papieren lijsten laten maken, zelf de rij in twee groepen gesplitst en de IT-dienst gebeld. Na twintig minuten liep het weer."),
        O("matig", "En hoe liep het af? Was het een succes?",
          "Je springt van situatie naar resultaat en slaat taak en actie over. Bovendien is 'was het een succes' gesloten. Juist de actie laat zien of Kim kan coördineren.",
          "Ja, het liep wel goed af, uiteindelijk. We hebben papieren lijsten gemaakt en ik heb de rij verdeeld, of zo."),
        O("zwak", "O, dat ken ik! Bij ons viel vorig jaar ook het systeem uit, toen hebben we alles met de hand moeten doen.",
          "Je neemt het gesprek over met je eigen verhaal. De kandidaat hoort hoe het bij jou ging, jij hoort niets over Kim. Het gaat om de ander.",
          "(knikt) O, oké. Ja. Bij ons ging het ook wel goed."),
    ]),
    B("STARR: resultaat en reflectie", "Luisteren", "Maak de STARR af.", [
        O("goed", "Wat leverde jouw aanpak op, en wat zou je de volgende keer anders doen?",
          "Je maakt STARR af met resultaat en reflectie. Vooral de reflectie zegt iets over het leervermogen, wat bij een starter belangrijk is.",
          "Niemand is weggegaan, en de teamleider vroeg me daarna een noodprocedure te schrijven. Anders? Ik zou eerder de leiding inlichten. Ik wilde het eerst zelf oplossen."),
        O("matig", "Dus je kunt goed met stress omgaan, toch?",
          "Je vult in voor Kim (NIVEA: niet invullen voor een ander) en maakt van gedrag weer een bewering. Bovendien is het een gesloten vraag.",
          "Eh, ja, dat denk ik wel."),
        O("zwak", "Mooi. Dan gaan we naar het volgende onderwerp: wat zijn je salariswensen?",
          "Je kapt de STARR af zonder resultaat en reflectie en springt naar een ander onderwerp zonder overgang. Zo blijft het bewijs voor het criterium half.",
          "O. Eh, daar heb ik nog niet zo over nagedacht."),
    ]),
    B("Samenvatten en afsluiten", "Regulerend", "Rond het gesprek af.", [
        O("goed", "Ik vat samen: je hebt nog geen formele leidinggevende rol gehad, maar je pakt wel de regie bij storingen, zoals op de open dag. Wil je nog iets aanvullen of vragen? Je hoort uiterlijk vrijdag of je door bent naar de tweede ronde.",
          "Volledige afsluiting: samenvatting met het bewijs, ruimte voor aanvulling en vragen, en een concrete reactietermijn. Dat laatste vergeten veel studenten.",
          "Nee, dat is helder. Dank je wel. Ik vond het fijner dan ik had verwacht."),
        O("matig", "Nou, ik heb een goed beeld van je gekregen, dank je wel. Heb je zelf nog vragen over de functie of het team? Nee? Dan hoor je zo snel mogelijk van ons; we spreken nog meer mensen, dus het kan even duren.",
          "Je geeft ruimte voor vragen, maar je vat niet samen en 'zo snel mogelijk' is geen concrete termijn. De kandidaat gaat weg zonder te weten wanneer er nieuws komt.",
          "Eh, nee... Oké. Dan wacht ik maar af."),
        O("zwak", "Oké, dat was het wel. Bedankt voor je komst, we bellen je.",
          "Abrupt einde: geen samenvatting, geen ruimte om aan te vullen of te vragen, geen vervolgprocedure of termijn. Zo eindig je met een slechte indruk van de organisatie.",
          "O. Oké. Wanneer ongeveer?"),
    ]),
  ],
  "Workshop 2, sollicitatiegesprekken: de kandidaat bij wie je doorvraagt achter onzekerheid.",
  prep=[("Schrijf je opening in zes stappen uit.", "Welkom, wie ben ik, doel en duur van het gesprek, de opbouw, toestemming voor aantekeningen, en beginnen met een open vraag."),
        ("Welk selectiecriterium toets je met STARR, en met welke startvraag?", "Leidinggeven of prioriteiten stellen. Startvraag: vertel over één situatie waarin jij het werk van anderen moest bijsturen. Wat speelde er?"),
        ("Welke doorvraag houd je achter de hand als Kim alleen 'nee' of 'ja' zegt?", "Een open vraag die een detail uit het antwoord oppakt: 'Je zegt dat collega's naar je kijken. Wanneer gebeurde dat voor het laatst?'")])


G("sol-bluf", "sollicitatie", "De kandidaat die groot praat",
  "Robin klinkt indrukwekkend. Zoek uit wat Robin zelf deed en wat het team deed.",
  ("Robin Jansen", "kandidaat, 41 jaar, nu teamleider schoonmaak op een kantoorlocatie"),
  "Jij bent leidinggevende van het facilitaire team en voert het eerste gesprek. Je hebt tien minuten.",
  [VACATURE,
   "Robin is acht jaar werkzaam in de schoonmaak, waarvan vier als teamleider van twaalf schoonmakers. Op het cv staat: 'Kwaliteitssysteem opgezet, klanttevredenheid van 6 naar 8.' "
   "Robin is welbespraakt en maakt een sterke eerste indruk."],
  ["Robin heeft ervaring met aansturen", "Het cv zegt niet welk deel van het kwaliteitssysteem Robin zelf deed"],
  ["Onderscheid beweringen van feiten", "Achterhaal met STARR wat Robin zelf deed", "Blijf objectief: laat je niet meeslepen door een sterke eerste indruk"],
  "Robin zegt steeds 'wij' en 'ik heb alles opgezet'. Accepteer geen bewering zonder voorbeeld en geef geen oordeel tijdens het gesprek.",
  "(Robin komt zelfverzekerd binnen.) Goedemorgen! Mooi gebouw hebben jullie, zeg.",
  "Je bent Robin Jansen, 41 jaar, vier jaar teamleider van twaalf schoonmakers op een kantoorlocatie. Je solliciteert op Coördinator Facilitair Servicepunt. "
  "Je bent charmant, praat makkelijk en maakt jezelf groter dan je bent: 'Ik heb daar het hele kwaliteitssysteem opgezet', 'Wij hebben de klanttevredenheid van 6 naar 8 gebracht.' "
  "De werkelijkheid, die je pas vertelt als de gespreksvoerder concreet vraagt wat jij zelf deed: de accountmanager maakte het plan en koos de VSR-metingen. "
  "Jij deed de maandelijkse metingen, besprak de uitkomsten met je ploeg en paste de werkroosters aan op de knelpunten. De klachten over de toiletten halveerden binnen drie maanden. "
  "Achteraf had je je ploeg eerder willen betrekken: zij voelden de metingen eerst als controle. "
  "Bij een vraag die al een conclusie bevat ('dus jij was projectleider?') ga je daar graag in mee. Bij complimenten blijf je in algemene termen praten.",
  [
    B("Openen en contact maken", "Regulerend", "Open het gesprek.", [
        O("goed", "Welkom, Robin. Ik leid het facilitaire team. Het gesprek duurt tien minuten: eerst jouw beeld van de functie, dan vragen over je ervaring, en aan het eind jouw vragen. Ik maak aantekeningen, is dat goed?",
          "Volledige opening in zes stappen. Bij een kandidaat die graag praat, geeft het noemen van de tijd en de opbouw je straks het recht om bij te sturen.",
          "Prima, helemaal goed. Aantekeningen mag, hoor. Ik heb genoeg te vertellen."),
        O("matig", "Welkom, Robin, en dank voor je komst. We hebben een half uur voor dit gesprek, dus dat is ruim genoeg. Begin maar met wat over jezelf te vertellen, dan haak ik daar wel op in.",
          "Duur genoemd, maar geen opbouw, geen toestemming voor aantekeningen, en 'vertel over jezelf' is bij een prater een open uitnodiging om het gesprek over te nemen.",
          "Nou, waar zal ik beginnen. Ik werk acht jaar in de schoonmaak, de laatste vier als teamleider. En bij mijn huidige werk heb ik het hele kwaliteitssysteem opgezet."),
        O("zwak", "Welkom! Ik vertel eerst even uitgebreid over ons bedrijf en het team, dan weet je meteen hoe leuk het hier is.",
          "Een verkooppraatje vooraf. Volgens de workshop informeer je later, en vraag je eerst wat de kandidaat al weet. Nu kan Robin de antwoorden afstemmen op wat jij wilt horen.",
          "(luistert en knikt) Klinkt goed allemaal. Dat past precies bij mij, want ik heb bij mijn huidige werk het hele kwaliteitssysteem opgezet."),
    ]),
    B("Motivatie en functiebeeld", "Luisteren", "Vraag wat Robin al weet van de functie.", [
        O("goed", "Wat weet je al van deze functie, en wat spreekt je daarin aan?",
          "Open vraag naar het functiebeeld. Zo hoor je of Robin de functie begrijpt, en jij vult straks gericht aan.",
          "Storingen coördineren, plannen, zes mensen aansturen. Dat doe ik nu eigenlijk al, alleen in de schoonmaak. Ik heb bij mijn werk het hele kwaliteitssysteem opgezet."),
        O("matig", "Ik neem aan dat je de vacature goed gelezen hebt?",
          "Gesloten vraag met een aanname erin. Het antwoord is altijd 'ja' en je weet daarna niets.",
          "Ja, natuurlijk. Coördineren en plannen, dat doe ik elke dag. Ik heb bij mijn werk het hele kwaliteitssysteem opgezet."),
        O("zwak", "Met jouw ervaring als teamleider is deze functie eigenlijk een logische stap, toch?",
          "Suggestief: je vult de motivatie al in en laat merken dat je onder de indruk bent. Dat is precies het halo-effect waar je bij een prater voor oppast.",
          "Precies, helemaal. Ik heb het hele kwaliteitssysteem opgezet, dus dit kan ik."),
    ]),
    B("Informatie verzamelen", "Luisteren", "Robin doet een grote bewering. Vraag door naar één concrete situatie.", [
        O("goed", "Je zegt dat je het kwaliteitssysteem hebt opgezet. Neem me mee naar het begin: wat speelde er, en wat was jouw taak daarin?",
          "Goed: je herhaalt de bewering letterlijk en vraagt naar situatie en taak. Zo maak je van een bewering een STARR-verhaal.",
          "De opdrachtgever klaagde over de schoonmaak. Er moest een meetsysteem komen, met VSR-metingen. Dat hebben wij toen helemaal neergezet."),
        O("matig", "Indrukwekkend, dat klinkt als een flink project waar je trots op mag zijn! Hoe lang heeft dat geduurd, van begin tot eind?",
          "Je geeft een oordeel ('indrukwekkend') en vraagt naar een bijzaak. De bewering blijft staan zonder dat je weet wat Robin deed.",
          "Ruim een jaar. Een flink project, maar we staan er nu goed voor. De opdrachtgever wilde VSR-metingen, en dat hebben wij neergezet."),
        O("zwak", "Mooi, kwaliteit vinden wij ook belangrijk. Volgende vraag: hoe ga je om met klachten?",
          "Je accepteert de bewering en gaat door. Bij de volgende vraag krijg je weer een bewering ('ik ben heel klantgericht'). Vraag naar één werkelijk gebeurde situatie.",
          "Klachten los ik altijd meteen op. Ik ben heel klantgericht. Bij ons kwaliteitssysteem hebben wij daar ook VSR-metingen voor neergezet."),
    ]),
    B("STARR: eigen actie", "Luisteren", "Robin zegt steeds 'wij'. Zoek uit wat Robin zelf deed.", [
        O("goed", "Je zegt 'wij'. Wat deed jij daar zelf, en wat deden anderen?",
          "Precies de vraag die de workshop bedoelt met 'feiten onderscheiden'. Zonder beschuldiging maak je het verschil tussen het team en Robin zichtbaar.",
          "(even stil) Nou... de accountmanager maakte het plan. Ik deed elke maand de metingen, besprak de uitkomsten met mijn ploeg en paste de roosters aan op de knelpunten."),
        O("matig", "Dus jij was eigenlijk de projectleider van dat hele systeem?",
          "Je vraagt wel door, maar gesloten en met het antwoord erin. Een kandidaat die zich groter maakt, zegt dan gewoon 'ja'. Vraag open: wat deed jij?",
          "Ja, zo kun je het wel zeggen. Ik was overal bij betrokken."),
        O("zwak", "Klinkt als een sterk team. Hoe groot is dat team?",
          "Je gaat mee in het 'wij' en vraagt naar het team. Robins eigen bijdrage blijft onzichtbaar.",
          "Twaalf man. Een topteam, ik heb ze allemaal zelf ingewerkt."),
    ]),
    B("STARR: resultaat en reflectie", "Luisteren", "Vraag naar het resultaat en de reflectie.", [
        O("goed", "Wat leverde jouw aanpak van de roosters concreet op, en wat zou je achteraf anders doen?",
          "Je koppelt het resultaat aan Robins eigen actie en vraagt naar reflectie. Zo toets je ook of Robin kritisch naar het eigen handelen kan kijken.",
          "De klachten over de toiletten halveerden binnen drie maanden. Achteraf had ik mijn ploeg eerder moeten betrekken; ze voelden die metingen eerst als controle."),
        O("matig", "En de klant was na dat jaar ook echt tevreden over de schoonmaak, neem ik aan?",
          "Aanname plus gesloten vraag. Je krijgt een resultaat van het hele team, niet van Robin, en geen reflectie.",
          "Ja, heel tevreden. Ze hebben het contract verlengd."),
        O("zwak", "Super. Jij bent duidelijk iemand die resultaten boekt.",
          "Je geeft een oordeel tijdens het gesprek. Dat stuurt de kandidaat en verraadt je indruk. Je oordeelt pas na het gesprek, op basis van gedrag.",
          "Dank je! Ja, dat hoor ik vaker."),
    ]),
    B("Samenvatten en afsluiten", "Regulerend", "Rond het gesprek af.", [
        O("goed", "Samengevat: de accountmanager maakte het plan, jij deed de metingen en paste de roosters aan, en de klachten halveerden. Wil je nog iets aanvullen of vragen? Je hoort volgende week dinsdag van ons.",
          "De samenvatting maakt Robins eigen rol precies, je geeft ruimte voor aanvulling en noemt een concrete termijn.",
          "Klopt helemaal. Nee, geen vragen meer. Dank je, ik kijk uit naar dinsdag."),
        O("matig", "Dank je wel, Robin. Ik zeg het eerlijk: ik denk dat je een heel sterke kandidaat bent, en ik heb er een goed gevoel over. We nemen zo snel mogelijk contact met je op.",
          "Je laat je oordeel al merken en noemt geen termijn. Krijgt Robin straks een afwijzing, dan voelt dat als een gebroken belofte.",
          "Dat hoor ik graag! Dan reken ik er maar op."),
        O("zwak", "Goed, ik moet door naar de volgende kandidaat. Bedankt en succes.",
          "Geen samenvatting, geen ruimte voor vragen, geen vervolgprocedure. Ook een kandidaat die je niet aanneemt, verdient een professioneel einde.",
          "O, oké. Eh, hoe gaat het nu verder?"),
    ]),
  ],
  "Workshop 2, sollicitatiegesprekken: de kandidaat bij wie je feiten onderscheidt van beweringen.",
  prep=[("Welke bewering uit het cv wil je toetsen?", "'Kwaliteitssysteem opgezet, klanttevredenheid van 6 naar 8.' Je wilt weten welk deel Robin zelf deed."),
        ("Welke vraag stel je als Robin 'wij' zegt?", "Wat deed jij daar zelf, en wat deden anderen?"),
        ("Hoe voorkom je het halo-effect?", "Geen oordeel of compliment tijdens het gesprek, per criterium bewijs verzamelen in gedrag, en pas na het gesprek beoordelen.")])


G("sol-prater", "sollicitatie", "De kandidaat met lange antwoorden",
  "Lou vertelt graag en dwaalt af, ook naar privézaken. Bewaak de structuur en blijf functiegericht.",
  ("Lou de Graaf", "kandidaat, 52 jaar, nu beheerder van een gemeentelijke sporthal"),
  "Jij bent leidinggevende van het facilitaire team en voert het eerste gesprek. Je hebt tien minuten.",
  [VACATURE,
   "Lou beheert al twaalf jaar een sporthal van de gemeente, in z'n eentje. Lou heeft veel praktijkervaring met storingen en installateurs, "
   "maar nog geen team aangestuurd. De recruiter schreef: 'Hartelijk, praat veel. Plan ruim tijd.' Die ruimte heb jij niet."],
  ["Lou heeft veel ervaring met storingen", "Lou heeft nog geen team aangestuurd", "Het servicepunt is van 7.30 tot 18.00 uur bemand en werkt met een rooster"],
  ["Houd het gesprek binnen de tijd zonder Lou af te kappen", "Toets met STARR het criterium prioriteiten stellen", "Blijf objectief en functiegericht: geen vragen over privé of leeftijd"],
  "Lou dwaalt af naar oude verhalen en naar de zorg voor een ouder. Breng het terug met een samenvatting, en vraag niet naar privézaken.",
  "(Lou komt binnen met een brede glimlach.) Goedemorgen! Wat een mooi servicepunt hebben jullie beneden, zeg. Daar heb ik al even rondgekeken.",
  "Je bent Lou de Graaf, 52 jaar, twaalf jaar beheerder van een gemeentelijke sporthal, alleen werkend. Je solliciteert op Coördinator Facilitair Servicepunt. "
  "Je bent hartelijk en praat veel: je antwoorden duren lang en je dwaalt af naar de geschiedenis van de sporthal, een verbouwing in 2015 en oud-collega's. "
  "Je laat je vriendelijk terugbrengen als de gespreksvoerder kort samenvat en een nieuwe vraag stelt; bij een harde onderbreking ben je even van slag. "
  "Concrete situatie die je kunt vertellen bij een goede STARR-vraag: op een zaterdag tijdens een toernooi viel de verwarming uit en was er tegelijk een lekkage in een kleedkamer. "
  "Je haalde eerst de stroom van de kleedkamer (water bij elektra is veiligheid), belde de installateur, stuurde de teams naar een andere kleedkamer; de verwarming kon een uur wachten. "
  "Je zorgt voor je moeder in een verpleeghuis en wilt graag op dinsdagmiddag vrij. Je begint daar zelf over. "
  "Als de gespreksvoerder doorvraagt naar je moeder of je zorgtaken, vertel je uitgebreid, en daarna vraag je ongemakkelijk of dat een probleem is. "
  "Als de gespreksvoerder iets zegt over je leeftijd, word je stil en zeg je dat je dat niet eerlijk vindt.",
  [
    B("Openen en contact maken", "Regulerend", "Open het gesprek.", [
        O("goed", "Welkom, Lou. We hebben tien minuten: eerst je motivatie, dan een voorbeeld uit je werk, dan jouw vragen. Ik bewaak de tijd, dus soms onderbreek ik je. Mag ik aantekeningen maken?",
          "Sterk: naast de zes stappen kondig je aan dat je de tijd bewaakt. Bij een prater maakt dat een onderbreking straks normaal in plaats van onbeleefd.",
          "Prima, onderbreek me gerust. Ik weet dat ik soms doorpraat. (lacht)"),
        O("matig", "Welkom, Lou, fijn dat je er bent. Ik ben leidinggevende van het facilitaire team. Mag ik tijdens het gesprek aantekeningen maken? Fijn. Vertel eerst maar eens wie je bent.",
          "Je vraagt toestemming voor aantekeningen, maar noemt geen doel, duur en opbouw. Bij een kandidaat die lang praat, verlies je zo de regie.",
          "Goed hoor. Nou, mijn verhaal begint eigenlijk in 1996, toen ik bij de gemeente begon..."),
        O("zwak", "Vertel maar, ik luister.",
          "Geen opening en geen kader. Je geeft een prater het hele gesprek, en tien minuten zijn zo om.",
          "O, dan ga ik even lekker van start. In 1996 begon ik bij de gemeente, en..."),
    ]),
    B("Motivatie en functiebeeld", "Regulerend", "Breng het gesprek terug naar de motivatie, zonder Lou af te kappen.", [
        O("goed", "Ik hoor dat je veel hebt meegemaakt in die sporthal. Ik wil even terug naar deze functie: wat trekt je in het coördineren van een servicepunt?",
          "Goed: een korte samenvatting erkent het verhaal en daarna stuur je terug. Dat is structuur bewaken met respect.",
          "Ja, goed punt. Wat me trekt: ik werk nu alleen en ik mis een team. Bij storingen regel ik alles zelf, maar ik wil mensen aansturen."),
        O("matig", "Sorry, Lou, dat ik je even onderbreek, maar de tijd loopt en we moeten echt verder. Ik ga door naar mijn volgende vraag.",
          "Je bewaakt de tijd, maar zonder erkenning of samenvatting. Dat voelt als afkappen, en de kandidaat raakt de draad kwijt.",
          "O. Ja, sorry. Wat was de vraag ook alweer? Ik wil graag weer in een team werken, denk ik."),
        O("zwak", "(knikt) Mm-hm, en toen?",
          "Je moedigt het afdwalen aan. Luisteren is goed, maar je verzamelt geen informatie over de functie en de tijd loopt weg.",
          "Nou, en toen kwam de nieuwe wethouder, en die wilde de hele sporthal anders... Maar goed, ik zoek eigenlijk een team."),
    ], acteur="(Lou vertelt al een paar minuten over de verbouwing van de sporthal in 2015 en een collega die met pensioen ging.) ...en toen dacht ik: nou, dat is ook weer zo'n verhaal."),
    B("Informatie verzamelen", "Luisteren", "Vraag naar een situatie waarin Lou prioriteiten moest stellen.", [
        O("goed", "Vertel over één keer dat er tegelijk meerdere storingen of verzoeken waren. Wat deed je eerst, en waarom?",
          "Eén echt gebeurde situatie, gekoppeld aan het criterium prioriteiten stellen. 'Waarom' vraagt naar de afweging, precies wat je wilt toetsen.",
          "Zaterdag, toernooi, de verwarming valt uit en tegelijk een lekkage in de kleedkamer. Nou, dat was een dag! Ik weet nog dat mijn moeder toen net naar het verpleeghuis ging, dus ik had sowieso..."),
        O("matig", "Hoe stel je normaal gesproken prioriteiten als er veel tegelijk binnenkomt bij de sporthal?",
          "Een algemene vraag levert een algemeen antwoord op, een bewering. Vraag naar één situatie die echt gebeurde.",
          "Nou, gewoon, het belangrijkste eerst. Dat zie je met ervaring wel. Laatst nog, op een toernooidag, verwarming kapot en een lekkage tegelijk. En mijn moeder ging toen net naar het verpleeghuis..."),
        O("zwak", "Met al die ervaring ben je vast goed in prioriteiten stellen.",
          "Je vult in en toetst niets. Dat ervaring vanzelf tot vaardigheid leidt, is een aanname.",
          "Dat mag je wel zeggen, ja! Er was eens een zaterdag met een lekkage en de verwarming tegelijk. Mijn moeder ging toen net naar het verpleeghuis..."),
    ]),
    B("STARR: actie", "Regulerend", "Lou dwaalt af naar privé. Breng het terug naar wat Lou deed.", [
        O("goed", "Ik onderbreek je even, want ik wil precies weten hoe je het aanpakte. Verwarming en lekkage tegelijk: wat deed je eerst?",
          "Je benoemt dat je onderbreekt en waarom, en stuurt terug naar de A van STARR. Over de moeder vraag je niets: dat is privé en zegt niets over geschiktheid.",
          "Eerst de lekkage: water bij elektra, dat is veiligheid. Ik heb de stroom in die kleedkamer eraf gehaald, de installateur gebeld en de teams naar een andere kleedkamer gestuurd. De verwarming kon een uur wachten."),
        O("matig", "Wat vervelend om te horen van je moeder, dat is vast zwaar naast je werk. Hoe gaat het nu met haar?",
          "Empathisch, maar je volgt het afdwalen. Het gaat over privé en niet over de functie, en je verliest tijd. Erken het kort en stuur terug.",
          "Gaat wel, dank je. Ze woont nu in een verpleeghuis, en ik ga er elke dinsdag heen... (Lou vertelt verder over het verpleeghuis.)"),
        O("zwak", "Zorg je voor je moeder? Hoeveel uur per week kost dat je?",
          "Je vraagt door naar zorgtaken. Dat is niet relevant voor de geschiktheid en kan leiden tot onderscheid in de selectie. Gaat het om beschikbaarheid, vraag dan naar de werktijden die de functie vraagt.",
          "(verrast) Eh... een paar uur per week. Is dat een probleem voor de functie?"),
    ]),
    B("Informeren en vragen beantwoorden", "Zenden", "Beantwoord de vraag eerlijk en functiegericht.", [
        O("goed", "Goede vraag. Het servicepunt is open van 7.30 tot 18.00 uur en we werken met een rooster. Een vaste vrije middag is bespreekbaar, maar ik kan het nu niet toezeggen. Ik neem het mee naar de tweede ronde.",
          "Eerlijk en realistisch: je geeft informatie over de functie, belooft niets wat je niet kunt waarmaken en vraagt niet naar het waarom.",
          "Dat is eerlijk. Fijn dat je het meeneemt."),
        O("matig", "Ja hoor, dat regelen we wel, geen probleem. We zijn hier heel flexibel met roosters, en als je het op tijd aangeeft, is een vaste vrije middag eigenlijk nooit een probleem geweest.",
          "Een toezegging die je niet kunt waarmaken. Je geeft geen realistisch beeld van het rooster, en als het straks niet lukt, is het vertrouwen weg.",
          "O, fijn! Dan reken ik daarop."),
        O("zwak", "Waarom eigenlijk? Heeft dat met je moeder te maken?",
          "Je vraagt opnieuw naar privéomstandigheden. De reden doet er voor de beschikbaarheid niet toe; de vraag zet de kandidaat in een lastige positie.",
          "(aarzelt) Ja... Moet ik dat vertellen?"),
    ], acteur="Mag ik ook iets vragen? Ik zou graag op dinsdagmiddag vrij zijn. Kan dat?"),
    B("Samenvatten en afsluiten", "Regulerend", "Rond het gesprek af.", [
        O("goed", "Ik vat samen: je zoekt weer een team, en bij de lekkage koos je eerst voor veiligheid. Wil je nog iets aanvullen? Je hoort uiterlijk donderdag of je door bent, en dan bespreken we ook het rooster.",
          "Korte samenvatting met het bewijs, ruimte voor aanvulling, concrete termijn en een eerlijke verwijzing naar het roosterpunt.",
          "Nee, het is helder zo. Dank je wel, dit was een prettig gesprek."),
        O("matig", "Dank je wel, Lou, het was een fijn gesprek. Je hebt veel verteld, en ik moet het allemaal even op een rij zetten met mijn collega's. We laten zo snel mogelijk wat van ons horen.",
          "Vriendelijk, maar zonder samenvatting en zonder termijn. 'We laten wat horen' laat de kandidaat in onzekerheid.",
          "Oké... Wanneer ongeveer, denk je?"),
        O("zwak", "Ik vraag me eerlijk gezegd af of je in ons jonge team past, gezien je leeftijd. Maar we laten het weten.",
          "Leeftijd als selectiecriterium is verboden onderscheid (Wet gelijke behandeling op grond van leeftijd bij de arbeid). Daarnaast geef je een oordeel en geen termijn.",
          "(stil) Dat vind ik niet eerlijk. Mijn leeftijd zegt toch niets over wat ik kan?"),
    ]),
  ],
  "Workshop 2, sollicitatiegesprekken: de kandidaat bij wie je de structuur bewaakt bij lange antwoorden.",
  prep=[("Hoe stuur je terug zonder af te kappen?", "Kort samenvatten wat je hoorde en dan een nieuwe vraag: 'Ik hoor dat je veel hebt meegemaakt. Ik wil even terug naar deze functie: ...'"),
        ("Welke vragen stel je niet, ook als Lou er zelf over begint?", "Vragen over zorgtaken, gezondheid, gezinsplannen, leeftijd of afkomst. Gaat het om beschikbaarheid, vraag dan naar de werktijden die de functie vraagt."),
        ("Welke wet speelt mee als je leeftijd laat meewegen?", "De Wet gelijke behandeling op grond van leeftijd bij de arbeid (Wgbl).")])
