# Wetsartikelen ondernemingsrecht (Facilitaire Bedrijfskunde), recht les 1 (week 3) en recht les 2 (week 5).
# Alleen artikelen die in de samenvattingen (scripts/samenvattingen/bedrijfskunde/week-3.md en week-5.md) staan.
# De inhoud is een korte weergave in eigen woorden; niets erbij verzonnen.
# let=... is een waarschuwing: het artikelnummer staat niet op de slide of is niet nagelezen in de wettekst.
# WETTEN: (code, volledige naam, korte naam voor de inhoudsopgave).
# Velden: A(wet, nummer, titel, inhoud, weken, let=None). Weken = lesweek (recht les 1 in week 3, les 2 in week 5).

TITEL = "Wetsartikelen ondernemingsrecht"
LEAD = ("Alle wetsartikelen uit de twee rechtslessen van Facilitaire Bedrijfskunde (week 3 en week 5), per wet op volgorde, "
        "met in het kort wat erin staat. Gebaseerd op de samenvattingen en de slides. De wettenbundel blijft leidend.")

WETTEN = [
    ("BW2", "Burgerlijk Wetboek Boek 2: rechtspersonen", "Boek 2 BW"),
    ("Hnw", "Handelsnaamwet (Hnw)", "Handelsnaamwet"),
    ("WOR", "Wet op de ondernemingsraden (WOR)", "WOR"),
]

ARTIKELEN = []
def A(wet, nr, titel, inhoud, weken, let=None):
    ARTIKELEN.append(dict(wet=wet, nr=nr, titel=titel, inhoud=inhoud, weken=weken, let=let))

NIET_NAGELEZEN = "Dit artikelnummer staat niet op de slide en kon niet in de wettekst worden nagelezen. Controleer het in je wettenbundel."

# ---------------------------------------------------------------- Boek 2 BW: algemeen
A("BW2", "2:3", "Privaatrechtelijke rechtspersonen",
  "Somt de privaatrechtelijke rechtspersonen op: vereniging, coöperatie, onderlinge waarborgmaatschappij, nv, bv en stichting. "
  "Bij een rechtspersoon is in beginsel de organisatie zelf aansprakelijk; zonder rechtspersoonlijkheid (eenmanszaak) de eigenaar.", [3, 5])
A("BW2", "2:9", "Onbehoorlijke taakvervulling",
  "Iedere bestuurder is tegenover de rechtspersoon gehouden tot een behoorlijke vervulling van de taak. Geldt voor alle "
  "rechtspersonen; bij wanbeleid kan de rechtspersoon de bestuurder aanspreken.", [5])

# ---------------------------------------------------------------- Vereniging
A("BW2", "2:26", "Vereniging: definitie en oprichting",
  "Een vereniging is een rechtspersoon met leden, gericht op een bepaald doel anders dan winst verdelen onder de leden. "
  "Ontstaat door een meerzijdige rechtshandeling: mondeling, schriftelijk of bij notariële akte.", [5])
A("BW2", "2:27", "Formele vereniging",
  "Een vereniging opgericht bij notariële akte met statuten heeft volledige rechtsbevoegdheid (formele vereniging).", [5])
A("BW2", "2:30", "Informele vereniging",
  "Een vereniging zonder notariële akte heeft beperkte rechtsbevoegdheid. Lid 2: niet ingeschreven in het handelsregister, dan zijn "
  "de bestuurders hoofdelijk aansprakelijk naast de vereniging. Lid 4: wel ingeschreven, dan alleen als de wederpartij aannemelijk "
  "maakt dat de vereniging niet zal betalen.", [5])
A("BW2", "2:38", "Stemrecht in de algemene ledenvergadering",
  "Ieder lid heeft één stem in de algemene ledenvergadering.", [5])
A("BW2", "2:40", "Algemene ledenvergadering",
  "Aan de algemene ledenvergadering komen alle bevoegdheden toe die niet door de wet of de statuten aan het bestuur of anderen "
  "zijn opgedragen, zoals benoeming en ontslag van bestuurders en statutenwijziging.", [5])
A("BW2", "2:44", "Bestuur van de vereniging",
  "Het bestuur is belast met het besturen van de vereniging: de dagelijkse gang van zaken en het nastreven van het doel.", [5])
A("BW2", "2:45", "Vertegenwoordiging vereniging",
  "Het bestuur vertegenwoordigt de vereniging, collectief, tenzij de statuten anders bepalen.", [5])

# ---------------------------------------------------------------- nv en bv
A("BW2", "2:64", "Naamloze vennootschap",
  "Begin van de nv-titel (titel 4). Rechtspersoon met een in aandelen verdeeld kapitaal; opgericht bij notariële akte met statuten. "
  "Aandelen zijn vrij verhandelbaar.", [5])
A("BW2", "2:67", "Minimumkapitaal nv",
  "Een nv heeft een minimumkapitaal van € 45.000. Een bv heeft geen minimumkapitaal.", [5], let=NIET_NAGELEZEN)
A("BW2", "2:69", "Inschrijving nv",
  "Na de oprichting volgt inschrijving in het handelsregister. Zolang die er niet is, zijn de bestuurders hoofdelijk aansprakelijk.",
  [5], let=NIET_NAGELEZEN)
A("BW2", "2:93", "Nv in oprichting",
  "Wie vóór de oprichting namens de nv i.o. handelt, is zelf aansprakelijk, tot de nv de handeling na de oprichting bekrachtigt.",
  [5], let=NIET_NAGELEZEN)
A("BW2", "2:175", "Besloten vennootschap",
  "Begin van de bv-titel (titel 5). Rechtspersoon met een in aandelen verdeeld kapitaal; opgericht bij notariële akte met statuten.", [5])
A("BW2", "2:180", "Inschrijving bv",
  "Zolang de bv niet in het handelsregister is ingeschreven, zijn de bestuurders hoofdelijk aansprakelijk naast de bv. "
  "Niet inschrijven is daarnaast een economisch delict (WED).", [5])
A("BW2", "2:195", "Blokkeringsregeling",
  "Aandelen in een bv zijn vaak minder vrij overdraagbaar: de statuten kunnen een blokkeringsregeling bevatten.", [5], let=NIET_NAGELEZEN)
A("BW2", "2:203", "Bv in oprichting",
  "Wie vóór de oprichting namens de bv i.o. handelt, is hoofdelijk aansprakelijk, tot de bv de handeling na de oprichting bekrachtigt.", [5])
A("BW2", "2:206a", "Claimrecht bv",
  "Aandeelhouders van een bv hebben bij uitgifte van nieuwe aandelen een voorkeursrecht (claimrecht).", [5], let=NIET_NAGELEZEN)
A("BW2", "2:240", "Vertegenwoordiging bv",
  "Het bestuur vertegenwoordigt de bv, en iedere bestuurder afzonderlijk ook, tenzij de statuten anders bepalen (bijvoorbeeld een "
  "tweehandtekeningenclausule). Lid 3: de bevoegdheid is tegenover derden niet te beperken met een grensbedrag (oefenvraag BV Kooistra).", [5])
A("BW2", "2:248", "Bestuurdersaansprakelijkheid bij faillissement bv",
  "Bij faillissement door kennelijk onbehoorlijk bestuur zijn de bestuurders hoofdelijk aansprakelijk voor het tekort.", [5],
  let=NIET_NAGELEZEN)
A("BW2", "2:249", "Balansaansprakelijkheid bv",
  "Bestuurders zijn aansprakelijk als de jaarrekening een misleidende voorstelling van de toestand van de bv geeft.", [5],
  let=NIET_NAGELEZEN)

# ---------------------------------------------------------------- Stichting
A("BW2", "2:285", "Stichting",
  "Een stichting is een rechtspersoon zonder leden, die met een daartoe bestemd vermogen een doel verwezenlijkt. Lid 3 "
  "(uitkeringsverbod): geen uitkeringen aan oprichters of bestuurders, en aan anderen alleen met een ideële of sociale strekking.", [5])
A("BW2", "2:286", "Oprichting stichting",
  "Een stichting wordt opgericht bij notariële akte met de statuten.", [5])
A("BW2", "2:289", "Inschrijving stichting",
  "Zolang de stichting niet in het handelsregister is ingeschreven, zijn de bestuurders hoofdelijk aansprakelijk.", [5],
  let=NIET_NAGELEZEN)
A("BW2", "2:291", "Bestuur stichting",
  "Het bestuur bestuurt de stichting: dagelijkse gang van zaken en strategie, net als bij andere rechtspersonen.", [5])
A("BW2", "2:292", "Vertegenwoordiging stichting",
  "Het bestuur vertegenwoordigt de stichting, gezamenlijk, tenzij de statuten anders bepalen.", [5])
A("BW2", "2:298", "Ontslag bestuurder door de rechtbank",
  "De rechtbank kan een bestuurder ontslaan wegens verwaarlozing van de taak, op verzoek van een belanghebbende of het Openbaar Ministerie.", [5])
A("BW2", "2:300a", "Bestuurdersaansprakelijkheid bij faillissement stichting",
  "Bij faillissement zijn de bestuurders hoofdelijk aansprakelijk; het artikel verwijst naar de regeling van de nv in art. 2:138 BW.", [5])

# ---------------------------------------------------------------- Jaarrekening
A("BW2", "2:360", "Jaarrekening (titel 9)",
  "Begin van titel 9: de speciale administratieplicht van rechtspersonen, met jaarrekening, jaarverslag, accountantsonderzoek en "
  "publicatie. Over de jaarrekening kan een procedure bij de Ondernemingskamer volgen.", [3, 5])

# ---------------------------------------------------------------- Handelsnaamwet
A("Hnw", "2", "Overdracht handelsnaam",
  "Een handelsnaam gaat alleen over samen met de onderneming die de naam gebruikt. Alleen de naam verkopen kan niet "
  "(uitzondering in de praktijk: franchising).", [3])
A("Hnw", "5", "Verwarringsgevaar",
  "Een handelsnaam mag niet zo veel lijken op een eerder gebruikte handelsnaam dat er verwarring te duchten is, gelet op de aard van "
  "de ondernemingen en de plaats van vestiging (oefenvraag Van der Falk).", [3],
  let="Dit artikel staat niet op de slide; het is de gangbare invulling. Lees het na in je wettenbundel.")

# ---------------------------------------------------------------- WOR
A("WOR", "2", "Instellingsplicht ondernemingsraad",
  "Een onderneming waarin ten minste 50 personen werken, moet een ondernemingsraad instellen. Ook tijdelijke en "
  "deeltijdkrachten tellen mee; de WOR geldt ook voor een eenmanszaak.", [3],
  let="Het artikelnummer staat niet op de slide.")
A("WOR", "25", "Adviesrecht",
  "De OR mag advies geven over belangrijke bedrijfsorganisatorische of financieel-economische besluiten. Het advies is niet vrijblijvend.", [3])
A("WOR", "27", "Instemmingsrecht",
  "Voor besluiten over het sociale beleid, zoals regelingen over secundaire arbeidsvoorwaarden, is instemming van de OR nodig.", [3])
