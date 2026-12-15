"""Oefengesprekken HRM: per gesprekssoort uit de workshops gespreksvaardigheden drie gesprekken.

Elk gesprek begint met een casus en gaat daarna over in een gescripte chat (build_gesprekken.py): per beurt typ je eerst
zelf wat je zegt, daarna kies je welke van drie aanpakken (goed, matig, zwak) het dichtst bij jouw zin komt. Je krijgt feedback,
de acteur reageert op die aanpak, en na een matige of zwakke keuze mag je de beurt opnieuw doen. Geen AI, geen kosten.
`achter` is de rolinstructie van de acteur: wat de ander weet en hoe die reageert. Die zie je pas na afloop.

De gesprekken staan per soort in hrm_<soort>.py en worden hier met exec ingelezen (zelfde patroon als de vraagbanken).
Afspraken: namen zijn verzonnen, geen hij/zij voor verzonnen personen, nooit de naam van een docent, alles gebaseerd op
de samenvattingen van de workshops (pdf's zonder sprekersnotities). Bij de drie aanpakken is "goed" niet steeds de langste zin.
"""
import os

SOORTEN = [
    dict(key="sollicitatie", naam="Sollicitatiegesprek", week=2,
         kern="Zes fasen, een opening in zes stappen, met STARR doorvragen van bewering naar gedrag, en afsluiten met een concrete reactietermijn.",
         let=["Opening: welkom, voorstellen, doel en duur, opbouw, toestemming voor aantekeningen, beginnen met een open vraag",
              "Open vragen en LSD: luisteren, samenvatten, doorvragen",
              "STARR op één echt gebeurde situatie: situatie, taak, actie, resultaat, reflectie",
              "Structuur bewaken: terugbrengen naar de functie als het gesprek afdwaalt",
              "Objectief en functiegericht blijven: geen aannames, niets vragen over privé, gezondheid, leeftijd of afkomst",
              "Afsluiten: samenvatten, ruimte voor aanvulling en vragen, vervolgprocedure met een concrete termijn"]),
    dict(key="diversiteit", naam="Diversiteit en inclusie", week=3,
         kern="Eerst begrijpen, dan begrenzen of bijsturen: gedrag zonder oordeel benoemen, het perspectief onderzoeken en in zeven stappen naar een werkbare afspraak.",
         let=["Feitelijk gedrag benoemen, zonder oordeel en zonder etiket",
              "Perspectief onderzoeken met OEN en ANNA: open, eerlijk, nieuwsgierig; altijd navragen, nooit aannemen",
              "Samenvatten en controleren of je het goed begrijpt",
              "Gedrag niet aan afkomst, leeftijd of een groep koppelen",
              "Organisatiebelang en individuele behoefte verbinden",
              "Samen mogelijkheden verkennen, een concrete afspraak maken en een evaluatiemoment plannen"]),
    dict(key="ontwikkel", naam="Ontwikkelgesprek", week=4,
         kern="Huidige situatie, ontwikkelmogelijkheden, toekomstperspectief en acties, en eindigen met een SMART-afspraak en een datum om terug te kijken.",
         let=["Openen met doel en opbouw; het is een tweerichtingsgesprek, geen beoordeling",
              "Huidige situatie: sterke punten en ontwikkelpunten concreet maken",
              "Ontwikkelmogelijkheden binnen de functie en op langere termijn",
              "Toekomstperspectief: ambities ontdekken door door te vragen, zonder in te vullen",
              "Realistisch blijven: geen beloftes die je niet kunt waarmaken",
              "Acties SMART vastleggen en een evaluatiemoment plannen"]),
    dict(key="slechtnieuws", naam="Slechtnieuwsgesprek", week=5,
         kern="De boodschap staat vast, de manier waarop je het gesprek voert niet: nieuws direct brengen, de reactie opvangen en pas daarna vervolgstappen.",
         let=["Kernboodschap in de eerste twee of drie zinnen, zonder aanloop",
              "Wat vaststaat en wat nog onzeker is duidelijk scheiden, geen valse hoop",
              "Stilte toelaten, luisteren zonder te verdedigen",
              "Inhoud parafraseren en gevoel reflecteren als hypothese",
              "Kernboodschap vasthouden, niet onderhandelen; zo nodig een grens stellen",
              "Vervolgstappen pas als de ander eraan toe is, concrete afspraak en vervolgcontact"]),
    dict(key="verzuim", naam="Verzuimgesprek", week=6,
         kern="Het gesprek gaat over werk, contact en inzetbaarheid, niet over de ziekte: feitelijk openen, de medische grens bewaken en eindigen met afspraken en een evaluatiemoment.",
         let=["Feitelijk openen met doel en kader, van oordeel naar waarneming",
              "Medische grens bewaken: niet naar diagnose, behandeling of medicatie vragen, niets medisch vastleggen",
              "Perspectief en werkgerelateerde factoren onderzoeken met open vragen",
              "Het advies van de bedrijfsarts als basis nemen, de rol van de bedrijfsarts respecteren",
              "Wederzijdse verantwoordelijkheid en realistische ondersteuning",
              "Concrete afspraken over werk en contact, plus een evaluatiemoment"]),
]

GESPREKKEN = []


def O(oordeel, zin, feedback, reactie):
    """Eén aanpak bij een beurt. oordeel: 'goed', 'matig' of 'zwak'. reactie: wat de ander daarop zegt."""
    assert oordeel in ("goed", "matig", "zwak"), oordeel
    return dict(o=oordeel, zin=zin, fb=feedback, re=reactie)


def B(fase, vaardigheid, opdracht, opties, acteur=None):
    """Eén beurt van jou. acteur: wat de ander zegt vóór jouw beurt (na de reactie op je vorige beurt), mag leeg zijn."""
    assert vaardigheid in ("Luisteren", "Regulerend", "Zenden"), vaardigheid
    assert len(opties) == 3 and sorted(o["o"] for o in opties) == ["goed", "matig", "zwak"], fase
    return dict(fase=fase, vh=vaardigheid, opdracht=opdracht, opties=opties, acteur=acteur)


def G(id, soort, titel, kort, ander, rol, situatie, vast, doel, valkuil, binnenkomst, achter, beurten, bron, prep=()):
    """Eén oefengesprek. ander: (naam, wie). achter: rolinstructie van de acteur, pas zichtbaar na het gesprek.
    prep: voorbereidingsvragen (vraag, voorbeeldantwoord) die je vóór het gesprek zelf invult."""
    GESPREKKEN.append(dict(id=id, soort=soort, titel=titel, kort=kort, naam=ander[0], wie=ander[1], rol=rol,
                           situatie=situatie, vast=vast, doel=doel, valkuil=valkuil, binnenkomst=binnenkomst,
                           achter=achter, beurten=beurten, bron=bron,
                           prep=[dict(v=v, a=a) for v, a in prep]))


HIER = os.path.dirname(os.path.abspath(__file__))
for _s in SOORTEN:
    _f = os.path.join(HIER, f"hrm_{_s['key']}.py")
    exec(compile(open(_f, encoding="utf-8").read(), _f, "exec"))


def check():
    keys = {s["key"] for s in SOORTEN}
    ids = set()
    for g in GESPREKKEN:
        assert g["id"] not in ids, f"dubbel gesprek-id {g['id']}"
        ids.add(g["id"])
        assert g["soort"] in keys, g["id"]
        assert 4 <= len(g["beurten"]) <= 7, g["id"]
        for k in ("titel", "kort", "naam", "wie", "rol", "valkuil", "binnenkomst", "achter", "bron"):
            assert g[k], f"{g['id']}: {k} leeg"
        for w in (" hij ", " zij ", " hem ", " Hij ", " Zij "):
            for b in g["beurten"]:
                for o in b["opties"]:
                    assert w not in f" {o['fb']} ", f"{g['id']}: '{w.strip()}' in feedback ({o['zin'][:40]})"
    for s in SOORTEN:
        n = sum(1 for g in GESPREKKEN if g["soort"] == s["key"])
        assert n >= 2, f"te weinig gesprekken voor {s['key']}"
    return True
