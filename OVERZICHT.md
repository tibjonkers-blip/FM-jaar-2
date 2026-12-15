# Overzicht: hoe de studiesite werkt

Lees dit bestand voordat je iets aanpast. Het legt in het kort uit waar alles staat en hoe het samenhangt,
zodat je niet de hele code hoeft door te lezen. Werk het bij in dezelfde wijziging als je de werking,
de structuur of een afspraak verandert (zie `CLAUDE.md`).

Laatst bijgewerkt: 15-12-2026

## In één alinea

Statische studiesite voor Facility Management jaar 2, periode 2, met vier vakken: Inkoop en recht (IR),
HRM, Praktijkproject Business Management (BM) en Facilitaire Bedrijfskunde (FB, herkansing uit periode 1, met de twee casustoetsen).
Alle inhoud staat als Python-data en Markdown in `scripts/`. Python-bouwscripts maken daar kant-en-klare
HTML- en JSON-bestanden van in `site/`. Die map staat in de repo en Netlify publiceert hem zoals hij is:
er draait geen build op Netlify. Elke push naar `main` gaat automatisch live. Voortgang, cijfers en notities staan
in de browser van de gebruiker (`localStorage`). De enige server-kant is één Netlify Function die de eigen notities
achter een wachtwoord online bewaart, zodat ze op meerdere apparaten hetzelfde zijn (zie "Eigen notities").

## Bouwen en publiceren

```
python3 scripts/build_site.py      # bouwt alles opnieuw in site/
git add -A && git commit -m "..." && git push
```

- Alleen Python 3 uit de standaardbibliotheek, geen pakketten. `package.json` is alleen voor de notitiefunctie
  (`@netlify/blobs`); Netlify installeert dat zelf, `node_modules/` staat niet in de repo.
- Bouw altijd opnieuw na een wijziging in `scripts/` en commit `site/` mee, anders verandert de live site niet.
- `build_site.py --artifact DIR` maakt daarnaast een versie van de oefenpagina's IR en HRM voor de Claude-artifacts (zonder sitebalk).
- `netlify.toml`: `publish = "site"`, een build-commando dat niets doet (alleen `echo`), functies in `netlify/functions/`,
  en de beveiligingsheaders met de CSP.

## Mappen

| Pad | Wat |
|---|---|
| `site/` | Gebouwde site. Niet met de hand aanpassen, alles komt uit `scripts/`. |
| `scripts/build_*.py` | Bouwscripts (zie hieronder). |
| `scripts/sitenav.py` | Gedeelde navigatie en kop: vaste balk bovenaan, kruimelpad, kop en tabbladen per vak, voettekst, CSS en JS daarvan. |
| `scripts/vragen/` | Oefenvragen per vak plus `template.html`, de oefenpagina (vragen én weektoetsen). |
| `scripts/toetsen/` | Weektoetsen en eindtoetsen per vak per week (`ir_w1.py`, `hrm_eind.py`, ...), helpers in `lib.py`. |
| `scripts/toelichting/` | Uitleg "Waarom dit klopt" bij open vragen en casusdeelvragen, één bestand per vak. |
| `scripts/begrippen/` | Begrippenlijsten per vak (`inkoop_recht.py`, `hrm.py`, `praktijkproject.py`, `bedrijfskunde.py`), helper `b()` in `begrip.py`. |
| `scripts/samenvattingen/<vak>/` | Samenvattingen als Markdown (`overzicht.md`, `week-1.md` t/m `week-7.md`), export van de Claude-documenten. |
| `scripts/artikelen/` | Wetsartikelen per vak (`hrm.py`, `inkoop_recht.py`, `bedrijfskunde.py`): per artikel nummer, titel, inhoud, weken en eventueel een "let op". |
| `scripts/figuren/` | Figuren in de samenvattingen: componenten in `lib.py`, per vak een lijst `FIGUREN` (bestand mag ontbreken, zoals bij FB). |
| `scripts/gesprekken/` | Oefengesprekken HRM: `hrm.py` (soorten, helpers `G`/`B`/`O`, `check()`) leest per soort `hrm_<soort>.py` in. |
| `scripts/bedrijfskunde/` | Casustoetsen Waalhop en Heidezoom: gedeelde motor (`app.js`, `markup.html`, `style.css`) en per toets een databestand (`waalhop.js`, `heidezoom.js`). |
| `scripts/samenvattingen/notitie-sleutels.json` | Alle les-ids die ooit een notitieveld hadden (door de bouw bijgehouden, zie "Eigen notities"). |
| `netlify/functions/notities.mjs` | De online opslag van de eigen notities (Netlify Function + Netlify Blobs). |

## Pagina's en URL's

| URL | Gemaakt door | Bron |
|---|---|---|
| `/` | `build_home.py` | aantallen uit de gebouwde `vragen.json`/`toetsen.json`; maakt ook `favicon.svg` |
| `/<vak>/` (`inkoop-recht`, `hrm`, `praktijkproject`, `bedrijfskunde`) | `build_site.py` | `scripts/vragen/template.html` + `vragen.json` + `toetsen.json` |
| `/samenvattingen/<vak>/` | `build_samenvattingen.py` | `scripts/samenvattingen/<vak>/*.md` + `scripts/figuren/<vak>.py` |
| `/begrippen/<vak>/` | `build_begrippen.py` | `scripts/begrippen/<vak>.py` + lessen uit de gebouwde `vragen.json` |
| `/artikelen/<vak>/` (`inkoop-recht`, `hrm`, `bedrijfskunde`) | `build_artikelen.py` | `scripts/artikelen/<vak>.py` |
| `/gesprekken/hrm/` (tabblad Oefengesprekken van HRM) | `build_gesprekken.py` | `scripts/gesprekken/hrm.py` + `hrm_<soort>.py` |
| `/bedrijfskunde/<toets>/` (casustoetsen, tabblad van FB) | `build_bedrijfskunde.py` | `scripts/gesprekken/` | Oefengesprekken HRM: `hrm.py` (soorten, helpers `G`/`B`/`O`, `check()`) leest per soort `hrm_<soort>.py` in. |
| `scripts/bedrijfskunde/` |
| `/api/notities?vak=<vak>` | `netlify/functions/notities.mjs` | Netlify Blobs, store `notities` (GET en PUT, alleen met wachtwoordsleutel) |

Deeplinks: `/<vak>/#oefenen-wN`, `/<vak>/#toetsen-wN`, `/samenvattingen/<vak>/#week-N`, `/begrippen/<vak>/#lijst`, `#kaarten-wN`, `#dictee-wN`,
`/artikelen/<vak>/#wN` (weekfilter), `/gesprekken/hrm/#g-<id>` (één gesprek), `#soort-<soort>` (filter).
BM heet in de code `praktijkproject` (map, slug) en `pp` (toetsen); FB heet `bedrijfskunde` (slug) en `fb` (toetsen, `fb_wN.py`).

## Bouwvolgorde (`build_site.py`)

Per vak (instellingen in `VAKKEN` bovenin `build_site.py`: kleuren, titels, `LS_KEY`, tentamenregel):
1. `template.html` invullen (alle `__NAAM__`-plekken; de bouw stopt als er een overblijft) → `site/<vak>/index.html`.
2. Vraaggenerator draaien (`vragen_inkoop.py`, `vragen_hrm.py`, `vragen_pp.py`, `vragen_fb.py`) → `site/<vak>/vragen.json`.
3. `build_toetsen.py <ir|hrm|pp|fb>` → `site/<vak>/toetsen.json`.
4. `add_toelichting.py` zet de uitleg uit `scripts/toelichting/` in beide JSON-bestanden.

Daarna: `build_bedrijfskunde.py`, `build_begrippen.py`, `build_samenvattingen.py` (leest de gebouwde JSON en de begrippen voor de knoppen
onder elke week), `build_artikelen.py`, `build_gesprekken.py` en als laatste `build_home.py` (telt de gesprekken voor de knop op de startpagina).

## Inhoud toevoegen

**Oefenvragen** (`scripts/vragen/`). Elke generator heeft een lijst `lessen` (id, week, onderdeel, titel) en `V` met vragen
via `mc(id, les, tag, vraag, opties, juist, uitleg)` en `open_(id, les, tag, vraag, model, punten)`. Extra bestanden worden
met `exec` ingelezen en vullen dezelfde lijsten aan: IR `inkoop_w27.py` + `inkoop_extra*.py`, HRM `hrm_w27.py` + `hrm_extra*.py`,
BM `pp_oefen_*.py`, FB `fb_oefen_*.py`. Ids moeten uniek zijn (assert).

**Weektoetsen** (`scripts/toetsen/<vak>_wN.py`). Helpers `mc()`, `op()` (open) en `cs()` (casus met deelvragen) uit `lib.py`.
Per week drie keer de samenstelling uit `CONFIG` in `build_toetsen.py`; het script verdeelt alles over vaste versies A, B en C.
Eindtoetsen staan in `<vak>_eind.py`, `<vak>_eind2.py`, ...: altijd `week=0`, versie E/E2/..., nooit gemengd in weektoetsen.
`check()` controleert dubbele ids, 4 opties per MC en punten bij open vragen.

**Uitleg "Waarom dit klopt"** (`scripts/toelichting/<vak>.py`, dict `T`). Sleutel = vraag-id, of `<casus-id>-s<n>` voor deelvraag n (vanaf 0).
Elke nieuwe open vraag en casusdeelvraag hoort er een te krijgen. Ontbrekende vinden:
`python3 scripts/add_toelichting.py <vak> site/<vak> --missing`.

**Samenvattingen** (`scripts/samenvattingen/<vak>/`). Markdown uit de Claude-documenten. `clean_source()` haalt Claude-specifieke
regels weg, lege "Na de les aangevuld"-blokken verdwijnen. Een `##`-kop is een les, `###`/`####` zijn deelkoppen.
Het BM-tabblad "Logboek portfolio" komt bewust niet op de site (persoonlijk, de site is openbaar).
Een blok tussen `::: antwoord` en `:::` (eigen regels) wordt een knop "Toon antwoord" die de tekst openklapt (`<details class="reveal">`,
geen JavaScript). Gebruikt bij "Oefenvraag vorige les" van arbeidsrecht; staat niet in de Claude-documenten, dus bewaar het bij een nieuwe export.

**Begrippen** (`scripts/begrippen/<vak>.py`, lijst `B`). `b(les, begrip, uitleg, art=None, ook=())`: `les` is een les-id uit `vragen.json`,
`uitleg` zonder het begrip zelf, `art` het wetsartikel zoals in de samenvatting, `ook` andere antwoorden die de dictee goed rekent.
Id = `<les>-<slug van begrip>`; verander een begrip dus liever niet van naam, anders raakt de voortgang ervan weg. Alleen begrippen
uit de samenvattingen; staat iets er als gangbare invulling, dan staat dat in de uitleg (`G` en `E` in `hrm.py`). De bouw stopt bij
een onbekende les of een dubbel begrip.

**Figuren** (`scripts/figuren/<vak>.py`). `F(week, les, kop, fig(...), pos/after)`; de figuur komt onder de kop waarvan de tekst
precies gelijk is aan `kop`. Komt die kop niet precies één keer voor, dan stopt de bouw. Componenten: `flow`, `phases`, `lanes`,
`ladder`, `timeline`, `cycle`, `quad`, `nest`, `tree`, `som`, `poles`, `cards`, `stairs`, `pillars`, `iceberg`, `pgrid`, `chips`,
`legend`, `bars`, `seg`, `svg`.

**Wetsartikelen** (`scripts/artikelen/<vak>.py`). `A(wet, nummer, titel, inhoud, weken, let=None)`; `wet` is een code uit `WETTEN`
(code, volledige naam, korte naam), de volgorde in het bestand is de volgorde op de pagina. Inhoud met twee of meer "Lid N: ..."
wordt vanzelf een lijstje. Alleen artikelen uit de samenvattingen, slides en het oefenmateriaal; `let` voor verschillen tussen slide,
antwoordmodel en wet. Welke vakken een tabblad Wetsartikelen krijgen, staat in `ARTIKELEN` in `sitenav.py`.

**Oefengesprekken** (`scripts/gesprekken/hrm_<soort>.py`, soorten in `SOORTEN` van `hrm.py`). Per gesprek
`G(id, soort, titel, kort, (naam, wie), rol, situatie, vast, doel, valkuil, binnenkomst, achter, beurten, bron, prep=[(vraag, voorbeeld)])`,
per beurt `B(fase, vaardigheid, opdracht, [O("goed"|"matig"|"zwak", zin, feedback, reactie) x3], acteur=None)`. `vaardigheid` is Luisteren,
Regulerend of Zenden; `acteur` is wat de ander zegt vóór jouw beurt; `achter` (de rol van de acteur) zie je pas in de nabespreking.
`check()` eist unieke ids, 4 tot 7 beurten, precies één goed/matig/zwak per beurt, minstens twee gesprekken per soort en geen hij/zij in de feedback.
De goede zin is vaak de volledigste; houd de matige zin daarom ongeveer even lang. Een nieuwe soort: regel in `SOORTEN` plus `hrm_<key>.py`.
Een ander vak: `VAKKEN` in `build_gesprekken.py` en `GESPREKKEN` in `sitenav.py`.

**Casustoetsen bedrijfskunde**: een nieuwe toets = nieuw databestand met `TOPICS`, `CASES`, `QUESTIONS` en een regel in `TOETSEN`
in `build_bedrijfskunde.py` (plus `CASUS` in `sitenav.py`). Ze horen bij het vak in `CASUS_VAK` (`bedrijfskunde`): dat vak krijgt
het tabblad Casustoetsen en de toetsen staan in de menukolom van dat vak. FB heeft geen Claude-document (`CLAUDE_DOC` leeg), dus
geen knop "Claude-document" op de samenvatting.

## Gedrag in de browser

- **Oefenpagina** (`template.html`): tabbladen Oefenen en Weektoetsen, keuze per week en onderdeel, MC-opties worden bij het tonen
  geschud (verwijs in teksten dus nooit naar "optie A" of een positie). Voortgang en toetscijfers in `localStorage`
  (`LS_KEY` per vak, lezen via `lsGet`). Draait de pagina als Claude-artifact, dan gebruikt hij ook `window.claude` (db voor
  voortgang, Claude kijkt open antwoorden na); op de site is dat er niet en kijkt de gebruiker zelf na met het modelantwoord.
- **Begrippen** (`build_begrippen.py`): keuze van weken en onderdelen (zelfde patroon als de oefenpagina), en drie modi: lijst met zoeken,
  flitskaarten (ken ik / nog niet) en dictee (uitleg zien, begrip typen; kleine typfouten tellen goed; of omgekeerd met zelf nakijken).
  Het begrip wordt uit de uitleg weggemaskeerd. Opslag in `localStorage` `fm-begrippen-<vak>`: `{ st: { <id>: { k, t } }, sel: { w, p }, dir, dt }`.
- **Wetsartikelen**: zoeken en het weekfilter werken in de browser; er wordt niets bewaard (geen `localStorage`).
- **Oefengesprekken** (`build_gesprekken.py`, alle data als JSON in de pagina): casus en voorbereiding, dan een gescripte chat. Per beurt typ je
  zelf je zin (of "Ik weet het niet"), kiest welke van de drie aanpakken (geschud) erop lijkt, krijgt feedback en de reactie van de ander.
  Na matig of zwak kun je de beurt opnieuw doen tot je verder typt. Nabespreking: punten (eerste keuze telt: 2/1/0), per vaardigheid, eigen zin
  naast de sterkste aanpak, checklist van de beoordelaar en de rol van de acteur. Geen AI en geen server (bewuste keuze van Tibbe: geen kosten).
  Opslag in `localStorage` `fm-gesprekken-<vak>`: `{ r: { <id>: { b, m, n, d } }, p: { <id>: [voorbereiding] }, h }` (beste score, maximum, aantal keer,
  datum; antwoorden op de voorbereiding; hints aan/uit). De invoerbalk plakt onderin boven `--nl-badge`.
- **Casustoetsen**: `app.js` bewaart antwoorden in `localStorage` (sleutel per toets in `TOETSEN`), zelf nakijken met rubric.
- **Navigatie**: elke pagina krijgt uit `sitenav.py` de balk (`bar`), het kruimelpad (`crumbs`, niet op de startpagina), de tabs (`tabs`)
  en de voettekst met alle onderdelen (`footer`), met `root` als relatief pad naar de startpagina. Een nieuwe pagina gebruikt die vier ook.
  Tabs per vak: Samenvatting, Begrippen, Oefenen, Weektoetsen (IR, HRM en FB ook Wetsartikelen, FB ook Casustoetsen, HRM ook Oefengesprekken via `GESPREKKEN` in `sitenav.py`). Passen ze op een smal scherm niet,
  dan schuift de tabrij zijwaarts en zet `BAR_JS` het huidige tabblad in beeld (de pagina zelf schuift nooit opzij).
  Onder 360 px toont de balk bij Home alleen het huisje, zodat vier vakbordjes en Menu op 320 px passen.
- **`localStorage` lezen**: `lsGet` in `template.html` en de lader in `bedrijfskunde/app.js` controleren het type van een bewaarde
  waarde en vallen terug op de standaardwaarde. Houd dat patroon aan bij nieuwe sleutels.

## Beveiliging

`netlify.toml` stuurt voor elke pagina een Content-Security-Policy mee: alleen eigen bestanden (ook `/api/...`) en Google Fonts,
inline scripts toegestaan, geen iframes, formulieren of andere domeinen. Daarnaast X-Frame-Options, nosniff, Referrer-Policy,
Permissions-Policy en HSTS. Gevolg: **elke nieuwe externe bron (script, lettertype, afbeelding, API op een ander domein) moet
eerst in de CSP**, anders blokkeert de browser hem. De samenvattingen laten alleen http(s)-, mail- en interne links door
(`inline()` in `build_samenvattingen.py`).

## Eigen notities (samenvattingen)

- Onder elke les een notitieveld (`NOTES_CSS`/`NOTES_JS` in `build_samenvattingen.py`, het veld zelf maakt het script).
  Opslag in `localStorage` `fm-notities-<vak>`: `{ notes: { <les-id>: { t, u, l, b } }, pending, exported }`.
  Onderaan elke samenvatting: downloaden als `.md` en terugzetten (voegt samen, overschrijft niets), "Meescrollen" houdt
  het veld onderin beeld, en de zoekbalk zoekt ook in de notities.
- **Opmaak**: notitievelden en het notitieblad zijn `contenteditable`-velden (`rich()` in `NOTES_JS`) met knoppen en
  Ctrl/Cmd+B/I/U (Ctrl/Cmd+Shift+8/7 voor lijsten; Tab/Shift+Tab in een lijst springt in en terug). Bewaard en gesynchroniseerd wordt alleen Markdown-tekst: `**vet**`,
  `*cursief*`, `<u>onderstreept</u>`, `- punt`, `1. punt` (`mdSerialize`/`mdRender`/`mdInline`). Nooit HTML: plakken gaat als
  platte tekst en tonen gebeurt met `textContent`. Oude platte notities blijven gewoon werken; een los `*` wordt `\*`.
- **Notitieblad**: knop rechtsonder opent een los blad (`#notitieblad`, `nb`-code in `NOTES_JS`), op brede schermen rechts
  naast de tekst, smaller onderin beeld. Het kiest vanzelf de les in beeld tot je typt of zelf een les kiest. "Opslaan bij les"
  (of Ctrl/Cmd+Enter) zet de tekst onder de notitie van die les; daarna gaat hij mee in sync en download. Het klad zelf staat
  alleen op dit apparaat in `localStorage` `fm-notitieblad-<vak>` (`{ t, les, open }`) en wordt niet gesynchroniseerd.
- Les-id = `week-N-<titel>`. `notitie-sleutels.json` bewaart alle ids; verdwijnt er een (lestitel veranderd), dan stopt de bouw.
  Zet dan in `NOTITIE_ALIASSEN` het oude id op het nieuwe, dan verhuist de notitie mee. Een notitie zonder les staat onderaan in het paneel.
- **Synchroniseren**: wie een apparaat koppelt, slaat in `localStorage` `fm-notities-sync` een sleutel op
  (sha-256 van `"fm-notities:" + wachtwoord`, nooit het wachtwoord zelf); die geldt voor alle vakken. De browser praat met
  `/api/notities` (`connect-src 'self'` in de CSP). De functie controleert de sleutel tegen de Netlify-omgevingsvariabele
  `NOTITIES_WACHTWOORD` (minstens 12 tekens, anders 503) en bewaart per vak (alleen de vakken in `VAKKEN` van `notities.mjs`; een nieuw vak daar toevoegen) één JSON in Netlify Blobs (strong consistency,
  schrijven alleen met ETag-voorwaarde). Elke notitie krijgt online een versie `v`; een apparaat mag alleen schrijven met de
  versie die het kende (`b`), anders voegt de browser beide teksten samen. Er gaat dus geen tekst verloren. Rate limit:
  90 verzoeken per minuut per IP (in `config` van de functie). Een gewijzigde `NOTITIES_WACHTWOORD` werkt pas na een nieuwe deploy.

## Vormgeving

Rustig en zakelijk. Navy balk bovenaan (op elke pagina even breed: `BREEDTE` in `sitenav.py`), daaronder een lichte kop
met een streep in de vakkleur, kruimelpad, gekleurd codebordje (IR/HRM/BM/FB) en onderstreepte tabbladen. De kop- en tabstijl
staat alleen in `TABS_CSS` van `sitenav.py` en gebruikt de tokens van de pagina (`--accent`, `--ink`, `--sheet`/`--surface`, ...);
pagina's zetten zelf alleen de breedte van `.band-in`. Startpagina: lichte kop met de vier vakkleuren als streep, witte vakkaarten
met een gekleurde bovenrand. Kleuren IR `#0b6f82`/`#63cfe2`, HRM `#9a2d6c`/`#f095c9`, BM `#9a520a`/`#f5b65e`, FB `#3f6b1e`/`#a9d47f`, balk navy `#1d2b4f`,
achtergrond licht `#f3f5f8`, donker `#121b2b`. Eén lettertype: Archivo via Google Fonts, op normale breedte (geen `font-stretch`
behalve in de codebordjes). Geen monospace en geen hoofdletterlabels. Licht en donker thema.
Test elke gewijzigde pagina op 1280, 380 en 320 px breed, licht en donker.

**Netlify-badge.** Op het gratis Netlify-abonnement zet Netlify op de live site rechtsonder een badge "Powered by Netlify"
(ingevoegd script `/.netlify/scripts/hud`, niet in onze code, niet uit te zetten). Alles wat onderin zweeft of plakt, blijft daarom
minstens `--nl-badge` (66px, in `BAR_CSS` van `sitenav.py`) van de onderkant: knop Notitieblad en terug-naar-boven, het notitieblad,
het meescrollende notitieveld, de inleverbalk van de weektoetsen en de voettekst. Gebruik `var(--nl-badge, 0px)` bij een nieuw zwevend
element. Lokaal is de badge er niet: test met een nagebootst blok van 172 x 38 px op 18px van rechts en onder.

## Vaste afspraken voor inhoud

- Alles gebaseerd op de samenvattingen, inclusief de sprekersnotities van de slides. Geen verzonnen bronnen.
- Nooit de naam van een docent; schrijf "de docent". Namen in casussen zijn verzonnen.
- Geen hij/zij voor verzonnen personen.
- Bij MC is het juiste antwoord niet duidelijk het langste, en geen dubbele vragen.
