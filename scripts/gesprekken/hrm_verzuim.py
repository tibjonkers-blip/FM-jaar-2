# Verzuimgesprekken (workshop 6). Het gesprek gaat over werk, contact en inzetbaarheid, niet over de ziekte.
# Zes fasen: openen, doel en kader, feiten en werkcontext, perspectief en mogelijkheden, belangen en ondersteuning, afspraken en afsluiten.
# Gebaseerd op de drie oefencasussen uit de workshop: frequent kortdurend verzuim, langdurig verzuim met re-integratie, en verzuim na een arbeidsconflict.

MEDISCH = "Dank dat je dat deelt. Ik leg medische details niet vast; voor de medische kant is de bedrijfsarts de juiste gesprekspartner."

G("vz-frequent", "verzuim", "Vaak kort ziek",
  "Dani meldde zich vijf keer ziek in zes maanden. Maak het patroon bespreekbaar zonder over de ziekte te praten.",
  ("Dani Vermeulen", "medewerker facilitaire servicedesk, 36 jaar, vier jaar in dienst"),
  "Jij bent teamleider van de servicedesk van acht mensen bij een ziekenhuis. Je hebt Dani uitgenodigd voor een verzuimgesprek.",
  ["Dani meldde zich de afgelopen zes maanden vijf keer kortdurend ziek, steeds een of twee dagen. Dani functioneert goed en klanten zijn tevreden. "
   "Collega's nemen de diensten over en de werkdruk loopt op; er wordt gemopperd.",
   "Een half jaar geleden is het rooster veranderd: er zijn meer vroege diensten (7.00 uur) en de pauzes zijn korter geworden."],
  ["Vijf ziekmeldingen in zes maanden, steeds een of twee dagen", "Dani functioneert goed", "Collega's vangen de diensten op", "Het rooster is een half jaar geleden veranderd"],
  ["Maak het patroon feitelijk bespreekbaar", "Onderzoek werkgerelateerde factoren zonder de medische grens over te gaan", "Maak afspraken over eigen verantwoordelijkheid, ondersteuning en een evaluatie"],
  "Dani begint over migraine. Vraag niet door op klachten of behandeling en leg niets medisch vast; breng het terug naar werk.",
  "(Dani komt binnen.) Hoi. Is dit omdat ik vorige week weer ziek was? Ik kan het echt niet helpen, hoor.",
  "Je bent Dani Vermeulen, 36 jaar, vier jaar medewerker op de facilitaire servicedesk van een ziekenhuis. Je meldde je vijf keer kort ziek in zes maanden. "
  "Je voelt je schuldig en een beetje aangevallen, en zegt meteen: 'Ik kan het echt niet helpen.' Halverwege begin je over migraine en de medicijnen die je probeert. "
  "Wat je vertelt als de gespreksvoerder vraagt naar het werk: sinds het nieuwe rooster heb je vaak drie vroege diensten achter elkaar, en door de kortere pauzes zit je lang achter het scherm. "
  "Na zo'n reeks ben je vaak een dag later ziek. Je zou graag maximaal twee vroege diensten achter elkaar hebben en elke twee uur een kort schermvrij moment. "
  "Je wilt wel zelf je best doen: je wilt het rooster eerder controleren en op tijd aangeven als het te zwaar wordt. "
  "Als de gespreksvoerder zegt 'je bent wel erg vaak ziek' of vraagt wat je precies hebt, word je defensief. "
  "Als de gespreksvoerder doorvraagt over je migraine of medicijnen, vertel je wel, maar voel je je achteraf ongemakkelijk.",
  [
    B("Openen en contact maken", "Regulerend", "Dani voelt zich al aangevallen. Open het gesprek.", [
        O("goed", "Fijn dat je er bent. Het is geen verwijt, ik wil samen kijken wat er speelt en wat helpt. Ik wil met je praten over je ziekmeldingen van de laatste maanden.",
          "Je haalt de spanning weg, noemt het onderwerp en zet het neer als samen zoeken. Dat is fase 1 en het begin van fase 2.",
          "Oké. Ja. Ik weet ook wel dat het vaak is."),
        O("matig", "Niemand zegt dat je het kunt helpen, Dani, dat bedoel ik er ook niet mee. Maar het gebeurt wel erg vaak, dus we moeten het er wel over hebben.",
          "Je reageert op Dani's verdediging, maar 'erg vaak' is een oordeel en 'we moeten het erover hebben' klinkt als een verplichting zonder doel. Leg uit waarom je het gesprek voert.",
          "Ja, oké. Wat wil je dan weten?"),
        O("zwak", "Nou, je bent de laatste tijd wel erg vaak ziek, hè?",
          "Een oordeel in plaats van een waarneming. De workshop geeft precies deze zin als voorbeeld van hoe het niet moet.",
          "(defensief) Ja, en? Ik ben gewoon ziek. Ik kan er niks aan doen."),
    ]),
    B("Doel, kader en feiten", "Zenden", "Benoem de feiten en het doel van het gesprek.", [
        O("goed", "In de afgelopen zes maanden heb je je vijf keer kort ziek gemeld. Ik wil dat patroon met je bespreken en kijken wat er nodig is rond werk, inzetbaarheid en ondersteuning.",
          "Feitelijk, zonder oordeel, en met het doel van het gesprek. Dit is vrijwel letterlijk de 'wel'-zin uit de workshop.",
          "Ja, dat klopt. Ik heb migraine, en ik probeer nu andere medicijnen, maar die werken nog niet goed."),
        O("matig", "Ik heb het even nagekeken: je hebt je in zes maanden vijf keer ziek gemeld. Dat is gewoon te veel, en dat zie je zelf ook wel, toch?",
          "De feiten kloppen, maar 'te veel' is een oordeel en de vraag stuurt aan op schuld. Het doel van het gesprek noem je niet.",
          "Ja, maar ik heb migraine. Ik probeer nu andere medicijnen, maar die werken nog niet goed."),
        O("zwak", "Je collega's moeten steeds jouw diensten opvangen, en ze beginnen te mopperen.",
          "De teamimpact is relevant, maar je opent ermee als verwijt en noemt collega's die mopperen. De workshop vraagt teamimpact zorgvuldig te benoemen, niet als druk.",
          "(geraakt) Dat vind ik heel vervelend. Maar ik héb migraine. Ik probeer nu andere medicijnen."),
    ]),
    B("Medische grens bewaken", "Regulerend", "Dani vertelt over migraine en medicijnen. Wat zeg je?", [
        O("goed", MEDISCH + " Laten we kijken wat dit betekent voor je werk. Merk je in het werk iets wat meespeelt?",
          "Precies de zin uit de workshop: je bedankt, legt niets vast, verwijst naar de bedrijfsarts en brengt het gesprek terug naar werk met een open vraag.",
          "Eigenlijk wel. Sinds het nieuwe rooster heb ik vaak drie vroege diensten achter elkaar. En de pauzes zijn korter, dus ik zit veel langer achter het scherm."),
        O("matig", "Wat vervelend, migraine is echt heel naar, dat weet ik van dichtbij. Hoe lang heb je daar al last van, en helpen die nieuwe medicijnen al een beetje? Dan snap ik het beter.",
          "Empathisch, maar je vraagt door op de klacht. Dat is medische informatie die je niet uitvraagt. Breng het terug naar werk.",
          "Al jaren eigenlijk, maar het is erger sinds het nieuwe rooster. Ik heb nu vaak drie vroege diensten achter elkaar."),
        O("zwak", "Welke medicijnen zijn dat? Dan zet ik het even in je dossier.",
          "Twee fouten: je vraagt naar medicatie en je wilt het vastleggen. Medische gegevens horen niet in het dossier van de leidinggevende (AVG); dat is aan de bedrijfsarts.",
          "(aarzelt) Moet dat echt in mijn dossier? ... Het is trouwens erger sinds het nieuwe rooster. Drie vroege diensten achter elkaar."),
    ]),
    B("Werkfactoren onderzoeken", "Luisteren", "Dani noemt het rooster en de pauzes. Onderzoek verder.", [
        O("goed", "Als ik het goed begrijp, merk je het vooral na een reeks vroege diensten met weinig pauze. Wat zou in het rooster helpen?",
          "Samenvatten en controleren, gevolgd door een open vraag naar mogelijkheden. Je blijft bij werkgerelateerde factoren, die je als leidinggevende wél kunt beïnvloeden.",
          "Niet meer dan twee vroege diensten achter elkaar. En af en toe even weg van het scherm, elke twee uur vijf minuten of zo."),
        O("matig", "Tja, iedereen in het team heeft dat nieuwe rooster, en de anderen melden zich er niet vaker door ziek.",
          "Je vergelijkt met collega's in plaats van te onderzoeken. Dat werkt beschuldigend, en je mist de werkfactor die je kunt aanpakken.",
          "Dat weet ik. Maar het werkt voor mij niet. Niet meer dan twee vroege diensten achter elkaar zou al veel helpen."),
        O("zwak", "Het rooster kan ik niet zomaar aanpassen voor één persoon.",
          "Je sluit een mogelijkheid af voordat je hebt verkend wat nodig en haalbaar is. Zo komt het gesprek niet bij een oplossing.",
          "(zucht) Dan weet ik het ook niet. Twee vroege diensten achter elkaar zou al helpen, maar goed."),
    ]),
    B("Belangen en eigen verantwoordelijkheid", "Zenden", "Verbind de belangen en vraag wat Dani zelf kan doen.", [
        O("goed", "Ik wil kijken wat ik in het rooster kan doen, want ik wil dat jij gezond kunt werken en het team ook. Wat kun jij zelf bijdragen?",
          "Je verbindt het belang van Dani en het team, toont dat je wilt helpen, en vraagt naar eigen verantwoordelijkheid. Verzuim is een gedeelde verantwoordelijkheid.",
          "Ik kan zelf het rooster eerder bekijken en op tijd aangeven als een week te zwaar wordt. En als het toch misgaat, meld ik me op tijd."),
        O("matig", "Ik zal kijken wat ik met het rooster kan doen, want ik snap dat drie vroege diensten achter elkaar zwaar zijn.",
          "Een goede bedoeling, maar eenzijdig. Dani krijgt geen eigen rol, terwijl de workshop vraagt naar wederzijdse verantwoordelijkheid.",
          "Fijn. Ik kan zelf ook het rooster eerder bekijken en op tijd aangeven als het te zwaar wordt."),
        O("zwak", "Ik verwacht wel dat het verzuim nu omlaag gaat, anders moeten we een volgende stap zetten.",
          "Je dreigt voordat je samen afspraken hebt gemaakt. Dat zet druk op iets wat Dani niet alleen in de hand heeft, en vergroot de kans op ziek doorwerken of juist meer verzuim.",
          "(stil) Ik doe echt mijn best. Ik kan het rooster wel eerder bekijken, denk ik."),
    ]),
    B("Afspraken en afsluiten", "Regulerend", "Maak concrete afspraken en plan een evaluatie.", [
        O("goed", "Afspraak: vanaf volgende maand maximaal twee vroege diensten achter elkaar, en elke twee uur vijf minuten schermvrij. Jij geeft het op tijd aan als het te zwaar wordt. Over zes weken evalueren we.",
          "Concrete afspraken van twee kanten, en een evaluatiemoment. Geen medische details in de afspraken, alleen werk.",
          "Ja, dat is goed. Fijn dat het niet alleen over mij ging, maar ook over het rooster."),
        O("matig", "Goed, dan kijken we de komende tijd gewoon hoe het gaat met het rooster en met je ziekmeldingen. Als er iets is, hoor ik het wel van je.",
          "Zonder concrete afspraken en evaluatiemoment verdwijnt alles wat je besprak. Over zes weken weet niemand meer wat de bedoeling was.",
          "Oké. Dus het rooster verandert wel? Of niet?"),
        O("zwak", "Mooi. Ik noteer: migraine, vijf keer ziek, rooster bekijken.",
          "Je legt de diagnose vast in je verslag. Dat mag niet: alleen feitelijk verzuim en functionele informatie. En er staat geen evaluatiemoment in.",
          "(ongemakkelijk) Hoeft migraine er echt bij? Dat wil ik eigenlijk niet."),
    ]),
  ],
  "Workshop 6, verzuimgesprek: oefencasus 1, frequent kortdurend verzuim.",
  prep=[("Formuleer de opening als waarneming in plaats van oordeel.", "In de afgelopen zes maanden heb je je vijf keer kort ziek gemeld. Ik wil dat patroon met je bespreken en kijken wat er nodig is rond werk, inzetbaarheid en ondersteuning."),
        ("Wat mag je níet vragen of vastleggen?", "Diagnose, klachten, behandeling, medicatie en medische geschiedenis. Ook niet als Dani het zelf vertelt."),
        ("Welke werkfactoren wil je onderzoeken?", "Het nieuwe rooster (vroege diensten achter elkaar), kortere pauzes, schermwerk en de werkdruk.")])


G("vz-langdurig", "verzuim", "Terugkeer na vier maanden",
  "Senna is bijna vier maanden afwezig. De bedrijfsarts adviseert een geleidelijke opbouw. Organiseer de re-integratie praktisch.",
  ("Senna de Boer", "facilitair coördinator (gebouwbeheer, leveranciers, werkplekondersteuning), 42 jaar"),
  "Jij bent manager facilitaire dienst van een gemeente. Je voert het gesprek over de werkhervatting van Senna.",
  ["Senna is bijna vier maanden afwezig. De bedrijfsarts adviseert een geleidelijke hervatting met aangepast werk: de eerste drie weken twee ochtenden van drie uur, "
   "zonder leveranciersoverleggen en zonder storingsdiensten. Daarna opbouwen in overleg.",
   "Tijdens de afwezigheid nam een collega een deel van het werk over. Er staat een volle mailbox, en het contract met de schoonmaakleverancier moet over twee maanden worden verlengd. "
   "Er is een plan van aanpak opgesteld."],
  ["Advies bedrijfsarts: eerste drie weken twee ochtenden van drie uur, zonder leveranciersoverleggen en storingsdiensten", "Een collega nam een deel van het werk over",
   "Er is een plan van aanpak", "Volle mailbox; contractverlenging schoonmaak over twee maanden"],
  ["Bespreek de opbouw op basis van het advies van de bedrijfsarts", "Maak taken, uren en prioriteiten concreet", "Plan ondersteuning en een evaluatiedatum"],
  "Senna wil te veel tegelijk ('ik pak die contractverlenging gewoon op'). Houd het advies van de bedrijfsarts aan en vraag niet naar de ziekte.",
  "(Senna komt binnen.) Hoi. Fijn om er weer te zijn, al is het een beetje gek. Ik heb er zin in, hoor.",
  "Je bent Senna de Boer, 42 jaar, facilitair coördinator bij een gemeente, bijna vier maanden afwezig geweest. Je bent blij om terug te zijn, maar ook onzeker. "
  "Je wilt bewijzen dat je het weer kunt en stelt voor meteen de contractverlenging met de schoonmaakleverancier op te pakken en je mailbox in één keer weg te werken. "
  "Wat je vertelt als de gespreksvoerder vraagt hoe je de terugkeer ervaart: je bent bang dat collega's denken dat je je aanstelt, en de volle mailbox maakt je zenuwachtig. "
  "Als de gespreksvoerder vraagt wat je precies had of hoe het nu met je klachten gaat, zeg je dat je dat liever bij de bedrijfsarts houdt. "
  "Als de gespreksvoerder je laat beginnen met overzichtelijke taken (de werkplekverzoeken afhandelen, je inlezen in de stand van zaken), voel je je opgelucht. "
  "Je wilt graag dat de collega die je werk overnam je mailbox eerst schift, en een korte wekelijkse check-in. "
  "Als de gespreksvoerder meegaat in je voorstel om alles meteen op te pakken, zeg je ja, maar je wordt er onrustig van.",
  [
    B("Openen en contact maken", "Regulerend", "Senna is terug. Open het gesprek.", [
        O("goed", "Welkom terug, Senna, fijn dat je er bent. In dit gesprek maken we samen een plan voor de eerste weken, op basis van het advies van de bedrijfsarts. Hoe is het om er weer te zijn?",
          "Warm welkom, doel en kader (het advies van de bedrijfsarts als basis) en een open vraag over de beleving, niet over de ziekte.",
          "Gek, eerlijk gezegd. Ik ben blij, maar ook wat zenuwachtig. Die mailbox... en ik ben bang dat collega's denken dat ik me aanstel."),
        O("matig", "Welkom terug, Senna, wat fijn dat je er weer bent! We hebben je echt gemist hier. Vertel eens, hoe gaat het nu met je gezondheid?",
          "Een vriendelijke opening, maar je vraagt naar de gezondheid. Dat is medisch terrein. Vraag liever hoe het is om terug te zijn.",
          "Dat bespreek ik liever met de bedrijfsarts, als dat goed is. Ik ben wel wat zenuwachtig over die mailbox."),
        O("zwak", "Welkom terug. Er ligt een hoop op je te wachten, dus fijn dat je er weer bent.",
          "Je begint met de werkvoorraad. Dat zet meteen druk op iemand die geleidelijk moet opbouwen, en je noemt het doel van het gesprek niet.",
          "(slikt) Ja, dat dacht ik al. Ik ben ook bang dat collega's denken dat ik me aanstel."),
    ]),
    B("Feiten en kader: het advies", "Zenden", "Bespreek het advies van de bedrijfsarts.", [
        O("goed", "De bedrijfsarts adviseert de eerste drie weken twee ochtenden van drie uur, zonder leveranciersoverleggen en storingsdiensten. Ik wil met je bespreken hoe we dat praktisch organiseren.",
          "Het advies feitelijk benoemen en direct naar de praktische uitwerking gaan. Dit is de 'wel'-formulering uit de workshop.",
          "Oké. Maar die contractverlenging met de schoonmaakleverancier moet over twee maanden rond. Die pak ik gewoon alvast op, dat kan ik best."),
        O("matig", "Ik heb het advies van de bedrijfsarts gelezen. Je mag de eerste weken nog niet zoveel, toch? Dat is ook wel even wennen voor het team, denk ik.",
          "Vaag en een beetje negatief: je benoemt het advies niet concreet en het klinkt als een beperking in plaats van een opbouwplan.",
          "Nou, twee ochtenden. Maar die contractverlenging moet over twee maanden rond. Die pak ik gewoon alvast op."),
        O("zwak", "Volgens mij kun je best meer dan twee ochtenden, je ziet er goed uit.",
          "Je gaat tegen het advies van de bedrijfsarts in en oordeelt op het uiterlijk. De workshop noemt 'volgens mij kun je best...' als voorbeeld van hoe het niet moet.",
          "Ja, misschien wel. Dan pak ik die contractverlenging gewoon meteen op."),
    ]),
    B("Grens van het advies bewaken", "Regulerend", "Senna wil meteen de contractverlenging oppakken. Reageer.", [
        O("goed", "Ik waardeer dat je dat wilt. Maar leveranciersoverleggen zitten de eerste drie weken niet in het advies. Wat lijkt je een goede start binnen die twee ochtenden?",
          "Je erkent de motivatie, houdt het advies van de bedrijfsarts vast en laat Senna zelf meedenken over passende taken.",
          "Misschien de werkplekverzoeken. Dat is overzichtelijk. En me inlezen in wat er de afgelopen maanden is gebeurd."),
        O("matig", "Dat moet je eigenlijk zelf weten, Senna, jij kent jezelf het best. Als je je er goed genoeg voor voelt, vind ik het prima.",
          "Je laat de verantwoordelijkheid voor het advies bij Senna. Als werkgever bewaak je de opbouw; anders loop je risico op terugval.",
          "Ja... al word ik er ook wel onrustig van. Misschien eerst de werkplekverzoeken?"),
        O("zwak", "Prima, dan hoeft je collega dat niet te doen. Fijn!",
          "Je gaat mee in een voorstel dat tegen het advies van de bedrijfsarts ingaat, omdat het jou uitkomt. Dat is geen zorgvuldige re-integratie.",
          "Oké... (aarzelt) Eigenlijk word ik daar wel onrustig van."),
    ]),
    B("Perspectief en mogelijkheden", "Luisteren", "Onderzoek wat Senna nodig heeft om goed te starten.", [
        O("goed", "Je noemde de volle mailbox en je zorg over hoe collega's naar je kijken. Wat zou je daarbij helpen?",
          "Je komt terug op wat Senna eerder zei (luisteren en samenvatten) en vraagt open naar wat nodig is. Zo hoort ondersteuning bij de werkelijke behoefte.",
          "Als mijn collega de mailbox eerst schift, zodat ik alleen zie wat nog loopt. En misschien een korte check-in met jou, elke week."),
        O("matig", "Over je collega's hoef je je echt geen zorgen te maken. Die snappen het heus wel.",
          "Geruststellend bedoeld, maar je wuift de zorg weg in plaats van te onderzoeken wat helpt. Teamimpact benoem je zorgvuldig, niet weg.",
          "Hm, dat weet ik niet. Misschien helpt het als mijn collega de mailbox eerst schift."),
        O("zwak", "Wat had je eigenlijk precies? Dan kan ik het aan het team uitleggen.",
          "Een medische vraag, en je zou het ook nog delen met het team. Dat mag niet. Wat je aan het team vertelt, spreek je af zonder medische details.",
          "Dat houd ik liever voor mezelf. Ik wil niet dat het team dat weet."),
    ]),
    B("Belangen en ondersteuning", "Zenden", "Leg de ondersteuning en de rolverdeling vast, ook richting het team.", [
        O("goed", "Dan vraag ik je collega om deze week je mailbox te schiften en de contractverlenging nog vier weken te trekken. Wat wil je dat ik het team vertel over je terugkeer?",
          "Concrete ondersteuning, een duidelijke rolverdeling, en je laat Senna bepalen wat er met het team wordt gedeeld. Teamimpact zorgvuldig benoemd.",
          "Gewoon dat ik geleidelijk opbouw en dat ik blij ben dat ik terug ben. Meer niet."),
        O("matig", "Je collega die je werk heeft overgenomen, kan je wel helpen als je ergens vragen over hebt, dat komt vast goed.",
          "Vaag: wie doet wat, en wanneer? Bovendien moet de collega dit ook weten. Maak ondersteuning concreet.",
          "Oké. Kan mijn collega dan ook de mailbox eerst schiften?"),
        O("zwak", "Je collega heeft het al zwaar gehad de afgelopen maanden, dus probeer zoveel mogelijk zelf op te lossen.",
          "Je legt de last bij Senna en wekt schuldgevoel. Dat ondermijnt de opbouw en past niet bij de gedeelde verantwoordelijkheid.",
          "(stil) Ja. Dat begrijp ik. Ik zal het proberen."),
    ]),
    B("Afspraken en afsluiten", "Regulerend", "Leg de afspraken vast en plan een evaluatie.", [
        O("goed", "Afspraak: drie weken lang dinsdag- en donderdagochtend van negen tot twaalf, werkplekverzoeken en inlezen, elke vrijdag een check-in van een kwartier. Over drie weken evalueren we met het nieuwe advies van de bedrijfsarts.",
          "Taken, uren, ondersteuning en een evaluatiemoment gekoppeld aan het volgende advies van de bedrijfsarts. Dit hoort ook in het plan van aanpak.",
          "Dat is overzichtelijk. Daar kan ik mee beginnen. Dank je."),
        O("matig", "Goed, dan begin je gewoon rustig met de werkplekverzoeken, en zien we vanzelf wel hoe het gaat. Je laat het maar weten als het te veel wordt, of juist te weinig.",
          "Zonder concrete uren, taken en evaluatiedatum. Voor een re-integratie volgens de Wet verbetering poortwachter moet je de afspraken vastleggen en evalueren.",
          "Oké. Hoeveel uur dan precies? En wanneer praten we weer?"),
        O("zwak", "Prima. En laat maar weten wanneer je weer volledig kunt.",
          "Je legt de regie bij Senna en maakt geen afspraken of evaluatie. De opbouw hoort in overleg en op basis van het advies te gaan.",
          "Eh... oké. Ik weet niet zo goed wanneer dat is."),
    ]),
  ],
  "Workshop 6, verzuimgesprek: oefencasus 2, langdurig verzuim en geleidelijke hervatting.",
  prep=[("Welk doel heeft dit gesprek volgens de tabel uit de workshop?", "Werkhervatting: belastbaarheid, opbouw, taken en evaluatie, op basis van het advies van de bedrijfsarts."),
        ("Welke Wvp-stappen spelen op de achtergrond?", "De probleemanalyse (week 6) en het plan van aanpak (uiterlijk week 8) zijn er al; de voortgang evalueer je elke zes tot acht weken."),
        ("Welke taken passen binnen het advies?", "Overzichtelijk werk zonder leveranciersoverleggen of storingsdiensten, zoals werkplekverzoeken en inlezen.")])


G("vz-conflict", "verzuim", "Ziek na een conflict",
  "Indy is drie weken ziek na een confrontatie met een senior collega. Houd contact en voorkom dat het een conflictgesprek wordt.",
  ("Indy Koster", "medewerker servicedesk van een mbo-school, 27 jaar, twee jaar in dienst"),
  "Jij bent teamleider facilitaire zaken. Je voert een verzuimgesprek met Indy, thuis via een videoverbinding.",
  ["Indy is drie weken ziek gemeld, kort na een stevige confrontatie met een senior collega, Frank, over de verdeling van de avonddiensten. "
   "Frank verhief de stem waar anderen bij waren. Er is sindsdien niet over de werksituatie gesproken.",
   "Indy heeft de bedrijfsarts vorige week gesproken. Het advies: contact houden en de werksituatie bespreekbaar maken, met een passende vervolginterventie."],
  ["Drie weken ziek gemeld", "De ziekmelding volgde op een confrontatie met een senior collega", "De bedrijfsarts adviseert contact en een passende vervolginterventie"],
  ["Houd contact en bespreek de werksituatie", "Voorkom dat het een volledig conflictgesprek wordt", "Spreek een aparte vervolgactie af, bijvoorbeeld bemiddeling, en concrete afspraken"],
  "Indy wil het hele conflict met je uitpraten en wil weten of jij Frank gelijk geeft. Kies geen partij en maak er geen onderzoek naar schuld van.",
  "(Indy verschijnt in beeld.) Hoi. Ik heb wel even getwijfeld of ik dit gesprek aan wilde gaan, eerlijk gezegd.",
  "Je bent Indy Koster, 27 jaar, twee jaar medewerker op de servicedesk van een mbo-school. Je bent drie weken ziek, sinds senior collega Frank tegen je uitviel over de avonddiensten, waar anderen bij waren. "
  "Je voelt je niet veilig om terug te gaan en bent bang dat de leidinggevende Frank gelijk geeft, omdat Frank er al twintig jaar werkt. "
  "Je begint het hele conflict te vertellen en vraagt: 'Vind jij ook dat Frank te ver ging?' Als de gespreksvoerder partij kiest (voor of tegen Frank), "
  "word je ofwel boos, ofwel ga je helemaal op in het conflict. Als de gespreksvoerder erkent dat het moeilijk was en uitlegt dat het conflict apart wordt opgepakt, word je rustiger. "
  "Je staat open voor een gesprek met Frank onder begeleiding van een onafhankelijke bemiddelaar. "
  "Je zou eventueel eerst een paar dagdiensten willen doen op momenten dat Frank er niet is. Je wilt eens per week contact. "
  "Als de gespreksvoerder vraagt naar je klachten, zeg je dat je dat met de bedrijfsarts hebt besproken.",
  [
    B("Openen en contact maken", "Regulerend", "Indy twijfelde over het gesprek. Open het.", [
        O("goed", "Fijn dat je het toch doet, dat waardeer ik. Ik wil vooral contact houden en kijken wat je nodig hebt rond je werk. Hoe gaat het met je?",
          "Je erkent de twijfel, noemt het doel (contact en werk) en stelt een open vraag. Je maakt het geen verhoor.",
          "Het gaat wel. Maar ik zit er nog steeds mee, met wat Frank deed. Frank schreeuwde gewoon tegen me waar iedereen bij was."),
        O("matig", "Het is wel belangrijk dat we contact houden, Indy. Dat is ook gewoon je verplichting als je ziek bent.",
          "Klopt juridisch, maar je opent met een verplichting. Dat zet Indy meteen op afstand, terwijl het gesprek vertrouwen moet opbouwen.",
          "Ja, dat weet ik. Ik zit er gewoon nog mee, met wat Frank deed. Frank schreeuwde waar iedereen bij was."),
        O("zwak", "Ik heb Franks kant van het verhaal al gehoord, dus ik ben benieuwd naar de jouwe.",
          "Je maakt er een conflictgesprek van met twee kanten, en suggereert dat je al een beeld hebt. Dat is precies wat je in een verzuimgesprek wilt voorkomen.",
          "(scherp) Wat heeft Frank dan gezegd? Dat het mijn schuld was zeker?"),
    ]),
    B("Doel en kader", "Regulerend", "Indy begint over het conflict. Benoem het kader van dit gesprek.", [
        O("goed", "Ik hoor dat het je nog steeds raakt, en dat neem ik serieus. Het conflict zelf wil ik apart en zorgvuldig oppakken. Vandaag wil ik het vooral hebben over contact en je werk. Is dat goed?",
          "Je erkent de emotie, kadert het gesprek en maakt duidelijk dat het conflict niet wordt weggestopt, maar apart wordt opgepakt. Precies het doel uit de workshop.",
          "Oké. Ja. Al wil ik wel weten wat jij ervan vindt. Ging Frank niet te ver?"),
        O("matig", "Laten we het vandaag even niet over Frank hebben, dat brengt ons nu niet verder. Dit gesprek gaat over jouw verzuim en over wanneer je terugkomt.",
          "Het kader klopt, maar je kapt af zonder erkenning. Indy voelt zich niet gehoord en blijft over het conflict beginnen.",
          "Maar dát is toch de reden dat ik ziek ben? Ging Frank niet gewoon te ver?"),
        O("zwak", "Vertel maar precies wat er gebeurd is, dan kan ik bepalen wie er gelijk heeft.",
          "Je maakt jezelf scheidsrechter en het gesprek een conflictonderzoek. De workshop zegt: voorkom een volledig conflictgesprek en kies een aparte vervolginterventie.",
          "Nou, het begon met die avonddiensten... (Indy vertelt tien minuten over het conflict.) Dus: vind jij ook niet dat Frank te ver ging?"),
    ]),
    B("Geen partij kiezen", "Regulerend", "Indy vraagt of Frank te ver ging. Wat zeg je?", [
        O("goed", "Ik snap dat je dat wilt weten. Ik ga nu niet oordelen over wie gelijk heeft, want ik wil dat het zorgvuldig gebeurt. Wel vind ik het belangrijk dat jij je veilig voelt op je werk.",
          "Je kiest geen partij, legt uit waarom, en benoemt wel wat je belangrijk vindt (veiligheid). Zo bewaak je je rol zonder kil te zijn.",
          "Oké. Dat is eerlijk. Ik voel me nu inderdaad niet veilig om terug te gaan."),
        O("matig", "Ach, Frank is soms wat kort door de bocht, zo is Frank nou eenmaal, al twintig jaar. Dat moet je echt niet te persoonlijk nemen.",
          "Je bagatelliseert het gedrag en kiest daarmee impliciet partij voor de senior. Indy voelt zich niet serieus genomen.",
          "Dus het is normaal dat Frank zo doet? Dan voel ik me daar dus ook niet veilig."),
        O("zwak", "Ja, eerlijk gezegd vind ik dat Frank te ver ging.",
          "Je kiest partij op basis van één kant van het verhaal. Dat maakt bemiddeling straks lastig en is niet jouw rol in dit gesprek.",
          "Precies! Dus Frank krijgt een waarschuwing? Want anders kom ik niet terug."),
    ], acteur="Maar vind jij ook dat Frank te ver ging? Ik wil gewoon weten waar ik sta."),
    B("Perspectief en mogelijkheden", "Luisteren", "Onderzoek wat Indy nodig heeft om terug te keren.", [
        O("goed", "Je zegt dat je je niet veilig voelt. Wat zou ervoor zorgen dat je weer met een goed gevoel aan het werk kunt?",
          "Je pakt Indy's woorden op en vraagt open naar mogelijkheden. Zo komt Indy zelf met werkgerelateerde oplossingen.",
          "Als ik eerst een paar dagdiensten kan doen als Frank er niet is. En ooit moet ik wel met Frank praten, maar niet alleen."),
        O("matig", "Wat zijn je klachten op dit moment?",
          "Je vraagt naar klachten. Dat is medisch en hoort bij de bedrijfsarts. Vraag naar werk en mogelijkheden.",
          "Dat heb ik met de bedrijfsarts besproken. Wat wel zou helpen: eerst een paar dagdiensten als Frank er niet is."),
        O("zwak", "Je moet uiteindelijk toch weer met Frank samenwerken, dus hoe eerder je terugkomt, hoe beter.",
          "Druk en een conclusie in plaats van een vraag. Je negeert het gevoel van onveiligheid en de rol van de bedrijfsarts.",
          "(stil) Dat weet ik. Maar ik kan het nu gewoon niet."),
    ]),
    B("Aparte vervolginterventie", "Zenden", "Stel een aparte vervolgactie voor het conflict voor.", [
        O("goed", "Voor het conflict stel ik een gesprek met Frank voor, onder begeleiding van een onafhankelijke bemiddelaar, als jullie dat allebei willen. Wat vind je daarvan?",
          "Een aparte, passende vervolginterventie (bemiddeling), vrijwillig en onafhankelijk. Precies het doel uit de workshop voor deze casus.",
          "Ja, met een bemiddelaar erbij durf ik dat wel. Niet met jou erbij, sorry, gewoon iemand neutraals."),
        O("matig", "Ik zal Frank deze week zelf eens aanspreken op wat er gebeurd is, dan is dat in elk geval besproken en kunnen we verder.",
          "Je pakt het conflict zelf op, terwijl je net zei geen partij te kiezen. Dat kan het vertrouwen van beide kanten schaden.",
          "Oké... Maar dan hoort Frank weer alleen jouw versie. Kan er niet iemand neutraals bij?"),
        O("zwak", "Zet het maar van je af, het is drie weken geleden. Iedereen heeft wel eens ruzie.",
          "Je bagatelliseert het conflict en biedt geen vervolg. Het probleem blijft bestaan, en de kans op langer verzuim wordt groter.",
          "(zacht) Zo voelt het niet voor mij."),
    ]),
    B("Afspraken en afsluiten", "Regulerend", "Maak concrete afspraken over contact, werk en vervolg, en sluit af.", [
        O("goed", "Afgesproken: ik regel deze week de bemiddeling, we bellen elke maandag om tien uur, en ik leg de dagdiensten zonder Frank voor aan de bedrijfsarts. Over twee weken bespreken we de opbouw.",
          "Concrete afspraken over contact, vervolginterventie en werk, met het advies van de bedrijfsarts als toets, en een evaluatiemoment.",
          "Oké. Dat is fijn. Ik ben blij dat ik dit gesprek toch heb gedaan."),
        O("matig", "Goed, ik ga met alles wat je hebt verteld aan de slag, en ik denk er goed over na. Ik laat je wel wat weten als ik meer weet.",
          "Geen contactmoment, geen datum, geen duidelijke actie. Indy blijft in onzekerheid, en dat verlengt het verzuim.",
          "Oké. Wanneer ongeveer?"),
        O("zwak", "Prima. Laat het me maar weten als je weer beter bent.",
          "Je verbreekt het contact precies waar de bedrijfsarts adviseerde het te houden, en maakt geen afspraken. Verzuim is ook de verantwoordelijkheid van de werkgever.",
          "(stil) Oké. Ik hoor het wel."),
    ]),
  ],
  "Workshop 6, verzuimgesprek: oefencasus 3, verzuim na een arbeidsconflict.",
  prep=[("Wat is het doel van dit gesprek volgens de workshop?", "Contact houden, voorkomen dat het een volledig conflictgesprek wordt, een aparte vervolgactie bepalen (zoals bemiddeling) en concrete afspraken maken."),
        ("Hoe reageer je als Indy vraagt wie gelijk heeft?", "Geen partij kiezen, uitleggen dat het conflict zorgvuldig en apart wordt opgepakt, en benoemen dat veiligheid belangrijk is."),
        ("Welke afspraken wil je aan het eind hebben?", "Een vast contactmoment, de bemiddeling regelen, mogelijke werkaanpassingen (in overleg met de bedrijfsarts) en een evaluatiemoment.")])
