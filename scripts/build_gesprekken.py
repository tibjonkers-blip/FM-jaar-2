"""Bouwt de oefengesprekken per vak: /gesprekken/<vak>/ (nu alleen HRM).

Data: scripts/gesprekken/<module>.py met SOORTEN (gesprekssoorten uit de workshops) en GESPREKKEN (via G, B en O).
Elk gesprek begint met een casus en voorbereiding, en gaat dan over in een gescripte chat: per beurt typ je eerst zelf wat je zegt,
daarna kies je welke van drie aanpakken (goed, matig, zwak) daar het meest op lijkt. Je krijgt feedback, de ander reageert op die
aanpak, en na een matige of zwakke keuze kun je de beurt opnieuw doen. Aan het eind volgt een nabespreking. Geen AI, geen server.

Opslag in localStorage "fm-gesprekken-<vak>": { r: { <id>: { b, m, n, d } }, p: { <id>: [voorbereiding] }, h: hints aan/uit }.
"""
import html, importlib.util, json, os
import sitenav

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "scripts", "gesprekken")
OUT = os.path.join(ROOT, "site", "gesprekken")

VAKKEN = {
    "hrm": dict(module="hrm", code="HRM", naam="HRM", accent=("#9a2d6c", "#f6e4ef", "#f095c9", "#3a1a3a")),
}


def load(name):
    spec = importlib.util.spec_from_file_location(f"gesprekken_{name}", os.path.join(SRC, f"{name}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.check()
    return mod


def esc(s):
    return html.escape(s, quote=True)


def card(g, soort):
    return (f'<a class="gcard" href="#g-{g["id"]}" data-id="{g["id"]}">'
            f'<span class="gc-top"><span class="avatar" aria-hidden="true">{esc(g["naam"][0])}</span>'
            f'<span class="gc-who"><b>{esc(g["naam"])}</b><small>{esc(g["wie"])}</small></span></span>'
            f'<span class="gc-title">{esc(g["titel"])}</span>'
            f'<span class="gc-kort">{esc(g["kort"])}</span>'
            f'<span class="gc-status" data-status="{g["id"]}">Nog niet geoefend</span></a>')


def section(s, items):
    crit = "".join(f"<li>{esc(c)}</li>" for c in s["let"])
    return (f'<section class="soort" id="soort-{s["key"]}" data-s="{s["key"]}" aria-labelledby="h-{s["key"]}">'
            f'<div class="soort-head"><h2 id="h-{s["key"]}">{esc(s["naam"])}</h2>'
            f'<a class="soort-wk" href="../../samenvattingen/hrm/#week-{s["week"]}">Workshop {s["week"]} in de samenvatting</a></div>'
            f'<p class="soort-kern">{esc(s["kern"])}</p>'
            f'<div class="cards">{"".join(card(g, s) for g in items)}</div>'
            f'<details class="crit"><summary>Waar de beoordelaar op let</summary><ul>{crit}</ul></details></section>')


PAGE = r"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Oefengesprekken · __NAAM__</title>
<link rel="icon" href="../../favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,62..125,100..900;1,62..125,100..900&display=swap">
<style>
:root {
  --paper: #f3f5f8; --sheet: #ffffff; --sunk: #e4e9f1; --ink: #16202f; --ink-soft: #5a6577; --rule: #d9dfe8;
  --accent: __A1__; --accent-soft: __A2__; --on-accent: #ffffff;
  --good: #1b7a46; --good-soft: #def2e6; --mid: #8f5d00; --mid-soft: #f9eed6; --bad: #b3261e; --bad-soft: #fbe3e1;
  --bubble: #ffffff; --mine: __A2__;
  --font: "Archivo", "Segoe UI", system-ui, sans-serif;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --paper: #121b2b; --sheet: #1a2539; --sunk: #0e1624; --ink: #e8edf5; --ink-soft: #9eabbf; --rule: #2a3850;
    --accent: __A3__; --accent-soft: __A4__; --on-accent: #111a2a;
    --good: #6fd6a0; --good-soft: #17352a; --mid: #f0c060; --mid-soft: #342a12; --bad: #ff9b93; --bad-soft: #3d1c1c;
    --bubble: #1a2539; --mine: __A4__; color-scheme: dark;
  }
}
:root[data-theme="dark"] {
  --paper: #121b2b; --sheet: #1a2539; --sunk: #0e1624; --ink: #e8edf5; --ink-soft: #9eabbf; --rule: #2a3850;
  --accent: __A3__; --accent-soft: __A4__; --on-accent: #111a2a;
  --good: #6fd6a0; --good-soft: #17352a; --mid: #f0c060; --mid-soft: #342a12; --bad: #ff9b93; --bad-soft: #3d1c1c;
  --bubble: #1a2539; --mine: __A4__; color-scheme: dark;
}
* { box-sizing: border-box; }
[hidden] { display: none !important; }
html { -webkit-text-size-adjust: 100%; scroll-padding-top: calc(env(safe-area-inset-top, 0px) + var(--sb-h, 0px) + 16px); }
body { margin: 0; background: var(--paper); color: var(--ink); font-family: var(--font); font-size: 16px; line-height: 1.55; }
h1, h2, h3 { margin: 0; line-height: 1.15; text-wrap: balance; overflow-wrap: break-word; }
h1 { font-size: clamp(1.9rem, 5vw, 2.6rem); font-weight: 750; letter-spacing: -0.02em; line-height: 1.08; }
@media (max-width: 400px) { h1 { font-size: 1.65rem; } }
p { margin: 0; }
a { color: var(--accent); text-underline-offset: 2px; }
button { font: inherit; }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.band-in { max-width: 860px; }
__TABS_CSS__
__BAR_CSS__
.wrap { max-width: 860px; margin: 0 auto; padding: 22px max(16px, env(safe-area-inset-right, 0px)) 40px max(16px, env(safe-area-inset-left, 0px)); }
main { display: flex; flex-direction: column; gap: 22px; min-width: 0; }
#gesprek { display: flex; flex-direction: column; gap: 14px; min-width: 0; }

/* ---------- overzicht ---------- */
.howto { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; list-style: none; margin: 0; padding: 0; counter-reset: st; }
.howto li { background: var(--sheet); border: 1px solid var(--rule); border-radius: 12px; padding: 12px 14px; font-size: 0.92rem; color: var(--ink-soft); counter-increment: st; }
.howto li::before { content: counter(st); display: grid; place-items: center; width: 26px; height: 26px; border-radius: 50%; background: var(--accent-soft); color: var(--accent); font-weight: 800; margin-bottom: 6px; }
.howto b { color: var(--ink); display: block; }
@media (max-width: 720px) { .howto { grid-template-columns: 1fr 1fr; } }
.filters { display: flex; flex-wrap: wrap; gap: 6px; }
.filters button { min-height: 38px; padding: 6px 14px; border-radius: 999px; border: 1px solid var(--rule); background: var(--sheet); color: var(--ink-soft); font-weight: 600; font-size: 0.92rem; cursor: pointer; }
.filters button:hover { color: var(--ink); border-color: var(--accent); }
.filters button[aria-pressed="true"] { background: var(--accent); border-color: var(--accent); color: var(--on-accent); }
.soort { display: flex; flex-direction: column; gap: 10px; }
.soort-head { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 4px 14px; padding-top: 6px; }
.soort h2 { font-size: 1.35rem; font-weight: 800; }
.soort-wk { font-size: 0.88rem; font-weight: 600; }
.soort-kern { color: var(--ink-soft); max-width: 72ch; }
.cards { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }
@media (max-width: 760px) { .cards { grid-template-columns: 1fr; } }
.gcard { display: flex; flex-direction: column; gap: 8px; background: var(--sheet); border: 1px solid var(--rule); border-radius: 14px; padding: 14px; color: var(--ink); text-decoration: none; min-width: 0; }
.gcard:hover { border-color: var(--accent); box-shadow: 0 6px 18px rgba(16, 24, 40, 0.08); }
.gc-top { display: flex; gap: 10px; align-items: center; min-width: 0; }
.avatar { flex: none; width: 38px; height: 38px; border-radius: 50%; display: grid; place-items: center; background: var(--accent-soft); color: var(--accent); font-weight: 800; }
.gc-who { display: flex; flex-direction: column; min-width: 0; line-height: 1.25; }
.gc-who small { color: var(--ink-soft); font-size: 0.8rem; }
.gc-title { font-weight: 750; font-size: 1.05rem; line-height: 1.25; }
.gc-kort { color: var(--ink-soft); font-size: 0.9rem; flex: 1; }
.gc-status { align-self: flex-start; font-size: 0.8rem; font-weight: 700; padding: 3px 10px; border-radius: 999px; background: var(--sunk); color: var(--ink-soft); }
.gc-status.ok { background: var(--good-soft); color: var(--good); }
.gc-status.mid { background: var(--mid-soft); color: var(--mid); }
.crit { background: var(--sheet); border: 1px solid var(--rule); border-radius: 12px; padding: 10px 14px; }
.crit summary { cursor: pointer; font-weight: 700; }
.crit ul { margin: 8px 0 2px; padding-left: 1.2em; display: flex; flex-direction: column; gap: 3px; color: var(--ink-soft); }
.note { font-size: 0.9rem; color: var(--ink-soft); max-width: 75ch; }

/* ---------- één gesprek ---------- */
.back { align-self: flex-start; font-weight: 700; text-decoration: none; display: inline-flex; gap: 6px; align-items: center; min-height: 40px; }
.back:hover { text-decoration: underline; }
.ghead { display: flex; gap: 14px; align-items: center; }
.ghead .avatar { width: 52px; height: 52px; font-size: 1.3rem; }
.ghead h2 { font-size: 1.6rem; font-weight: 800; }
.ghead small { display: block; color: var(--ink-soft); font-size: 0.92rem; }
.chip { display: inline-block; font-size: 0.8rem; font-weight: 700; color: var(--accent); background: var(--accent-soft); padding: 2px 10px; border-radius: 999px; margin-bottom: 4px; }
.steps { display: flex; gap: 4px; list-style: none; margin: 0; padding: 0; counter-reset: s; }
.steps li { flex: 1; text-align: center; padding: 8px 6px; border-bottom: 3px solid var(--rule); font-weight: 600; font-size: 0.9rem; color: var(--ink-soft); counter-increment: s; }
.steps li::before { content: counter(s) ". "; }
.steps li[aria-current="step"] { color: var(--accent); border-bottom-color: var(--accent); }
.steps li.done { color: var(--ink); border-bottom-color: color-mix(in srgb, var(--accent) 45%, var(--rule)); }
.panel { background: var(--sheet); border: 1px solid var(--rule); border-radius: 14px; padding: 16px 18px; display: flex; flex-direction: column; gap: 10px; }
.panel h3 { font-size: 1.05rem; font-weight: 800; }
.panel ul { margin: 0; padding-left: 1.2em; display: flex; flex-direction: column; gap: 3px; }
.casus-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
@media (max-width: 680px) { .casus-grid { grid-template-columns: 1fr; } }
.valkuil { background: var(--mid-soft); border-radius: 12px; padding: 12px 14px; }
.valkuil b { color: var(--mid); }
.prep { display: flex; flex-direction: column; gap: 14px; }
.prep label { font-weight: 700; display: block; margin-bottom: 6px; }
.prep textarea, .composer textarea { width: 100%; font: inherit; color: var(--ink); background: var(--paper); border: 1px solid var(--rule); border-radius: 10px; padding: 10px 12px; resize: vertical; }
.prep textarea:focus, .composer textarea:focus { outline: none; border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-soft); }
.prep details { margin-top: 6px; font-size: 0.92rem; }
.prep details summary { cursor: pointer; color: var(--accent); font-weight: 600; }
.prep details p { margin-top: 6px; padding: 8px 12px; border-left: 3px solid var(--accent); background: var(--paper); border-radius: 0 8px 8px 0; }
.row { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }
.btn { min-height: 44px; padding: 10px 18px; border-radius: 10px; border: 1px solid var(--accent); background: var(--accent); color: var(--on-accent); font-weight: 700; cursor: pointer; text-decoration: none; display: inline-flex; align-items: center; justify-content: center; }
.btn:hover { filter: brightness(1.08); }
.btn.ghost { background: transparent; color: var(--accent); }
.btn:disabled { opacity: 0.5; cursor: not-allowed; }
.linkbtn { background: none; border: 0; padding: 6px 2px; color: var(--ink-soft); text-decoration: underline; text-underline-offset: 3px; cursor: pointer; font-size: 0.92rem; }
.linkbtn:hover { color: var(--ink); }
.toggle { display: inline-flex; gap: 8px; align-items: center; font-size: 0.92rem; color: var(--ink-soft); cursor: pointer; }
.toggle input { width: 18px; height: 18px; accent-color: var(--accent); }

/* chat */
.chat { background: var(--sunk); border: 1px solid var(--rule); border-radius: 16px; display: flex; flex-direction: column; }
.chat-top { border-radius: 16px 16px 0 0; display: flex; align-items: center; gap: 10px; padding: 10px 14px; background: var(--sheet); border-bottom: 1px solid var(--rule); position: sticky; top: calc(env(safe-area-inset-top, 0px) + var(--sb-h, 0px)); z-index: 5; }
.chat-top .avatar { width: 34px; height: 34px; }
.chat-top .who { flex: 1; min-width: 0; line-height: 1.25; }
.chat-top .who b { display: block; }
.chat-top .who small { color: var(--ink-soft); font-size: 0.82rem; }
.clock { font-variant-numeric: tabular-nums; font-weight: 700; font-size: 0.9rem; color: var(--ink-soft); padding: 4px 10px; border-radius: 999px; background: var(--paper); }
.clock.over { color: var(--bad); }
.log { list-style: none; margin: 0; padding: 16px 12px; display: flex; flex-direction: column; gap: 10px; min-height: 200px; }
.msg { display: flex; flex-direction: column; max-width: min(78%, 560px); }
.msg .who { font-size: 0.76rem; color: var(--ink-soft); margin: 0 6px 2px; }
.msg .txt { padding: 10px 14px; border-radius: 16px; background: var(--bubble); border: 1px solid var(--rule); white-space: pre-wrap; overflow-wrap: anywhere; }
.msg.ander { align-self: flex-start; }
.msg.ander .txt { border-top-left-radius: 4px; }
.msg.ik { align-self: flex-end; align-items: flex-end; }
.msg.ik .txt { background: var(--mine); border-color: color-mix(in srgb, var(--accent) 30%, var(--rule)); border-top-right-radius: 4px; }
.msg.ik.leeg .txt { font-style: italic; color: var(--ink-soft); }
.msg.regie .txt { font-style: italic; }
.typing .txt { display: inline-flex; gap: 4px; padding: 14px 16px; }
.typing i { width: 7px; height: 7px; border-radius: 50%; background: var(--ink-soft); opacity: 0.4; animation: blink 1s infinite; }
.typing i:nth-child(2) { animation-delay: 0.2s; } .typing i:nth-child(3) { animation-delay: 0.4s; }
@keyframes blink { 50% { opacity: 1; } }
@media (prefers-reduced-motion: reduce) { .typing i { animation: none; opacity: 0.8; } }
.fase { align-self: center; font-size: 0.78rem; font-weight: 700; color: var(--ink-soft); background: var(--paper); border: 1px solid var(--rule); border-radius: 999px; padding: 3px 12px; text-align: center; }
.pick { align-self: stretch; background: var(--sheet); border: 1px solid var(--accent); border-radius: 14px; padding: 12px; display: flex; flex-direction: column; gap: 8px; }
.pick > p { font-weight: 700; font-size: 0.95rem; }
.pick > p small { display: block; font-weight: 500; color: var(--ink-soft); }
.opt { text-align: left; padding: 11px 14px; border-radius: 10px; border: 1px solid var(--rule); background: var(--paper); color: var(--ink); cursor: pointer; line-height: 1.45; }
.opt:hover { border-color: var(--accent); }
.fbk { align-self: stretch; border-radius: 14px; padding: 12px 14px; display: flex; flex-direction: column; gap: 8px; border: 1px solid var(--rule); background: var(--sheet); }
.fbk .lbl { align-self: flex-start; font-size: 0.8rem; font-weight: 800; padding: 2px 10px; border-radius: 999px; }
.fbk.goed .lbl { background: var(--good-soft); color: var(--good); } .fbk.goed { border-left: 4px solid var(--good); }
.fbk.matig .lbl { background: var(--mid-soft); color: var(--mid); } .fbk.matig { border-left: 4px solid var(--mid); }
.fbk.zwak .lbl { background: var(--bad-soft); color: var(--bad); } .fbk.zwak { border-left: 4px solid var(--bad); }
.fbk q { font-style: italic; color: var(--ink-soft); }
.fbk .beter { font-size: 0.93rem; padding: 8px 12px; border-radius: 8px; background: var(--good-soft); }
.fbk .beter b { color: var(--good); }
.fbk .row { gap: 8px; }
.composer { border-radius: 0 0 16px 16px; background: var(--sheet); border-top: 1px solid var(--rule); padding: 12px; display: flex; flex-direction: column; gap: 8px;
  position: sticky; bottom: var(--nl-badge, 0px); z-index: 4; padding-bottom: 12px; box-shadow: 0 -6px 18px rgba(16, 24, 40, 0.08); }
/* sticky boven de Netlify-badge (--nl-badge in sitenav.py), zodat de knop Zeg het nooit onder de badge valt */
.hint { font-size: 0.9rem; padding: 8px 12px; border-radius: 10px; background: var(--accent-soft); color: var(--ink); }
.hint b { color: var(--accent); }
.composer .row { justify-content: space-between; }
.composer textarea { min-height: 64px; max-height: 40vh; }
.einde { align-self: center; display: flex; flex-direction: column; align-items: center; gap: 8px; padding: 8px; }

/* nabespreking */
.score { display: flex; gap: 18px; align-items: center; flex-wrap: wrap; }
.score .big { font-size: 2.4rem; font-weight: 800; line-height: 1; color: var(--accent); font-variant-numeric: tabular-nums; }
.score .big small { font-size: 1rem; color: var(--ink-soft); font-weight: 600; }
.score .oord { font-weight: 700; }
.bars { display: flex; flex-direction: column; gap: 8px; }
.bar { display: grid; grid-template-columns: 110px minmax(0, 1fr) 54px; gap: 10px; align-items: center; font-size: 0.92rem; }
.bar .tr { height: 10px; border-radius: 999px; background: var(--sunk); overflow: hidden; }
.bar .tr i { display: block; height: 100%; background: var(--accent); border-radius: 999px; }
.bar span:last-child { text-align: right; font-variant-numeric: tabular-nums; color: var(--ink-soft); }
.turns { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 10px; }
.turn { border: 1px solid var(--rule); border-radius: 12px; padding: 12px 14px; display: flex; flex-direction: column; gap: 6px; background: var(--paper); }
.turn h4 { margin: 0; font-size: 0.95rem; display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
.turn .lbl { font-size: 0.76rem; font-weight: 800; padding: 1px 9px; border-radius: 999px; }
.turn .lbl.goed { background: var(--good-soft); color: var(--good); } .turn .lbl.matig { background: var(--mid-soft); color: var(--mid); } .turn .lbl.zwak { background: var(--bad-soft); color: var(--bad); }
.turn .k { font-size: 0.8rem; font-weight: 700; color: var(--ink-soft); display: block; }
.turn p { font-size: 0.93rem; }
.turn .fbt { color: var(--ink-soft); }
.checks { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 6px; }
.checks label { display: flex; gap: 10px; align-items: flex-start; cursor: pointer; }
.checks input { width: 18px; height: 18px; margin-top: 3px; accent-color: var(--accent); flex: none; }
.achter summary { cursor: pointer; font-weight: 700; }
.achter p { margin-top: 8px; color: var(--ink-soft); white-space: pre-wrap; }
</style>
</head>
<body>
__SITEBAR__<header class="band" id="top">
<div class="band-in">
  __CRUMBS__
  <div class="title-row"><span class="plate" aria-hidden="true">__CODE__</span><div><span class="kind">Oefengesprekken</span><h1>Gesprekken oefenen</h1></div></div>
  <p class="lead">Het tentamen begint met tien minuten gesprek met een acteur. Oefen hier per soort gesprek uit de workshops: eerst de casus en je voorbereiding, daarna een chat waarin jij het gesprek voert en direct feedback krijgt.</p>
  <p class="meta"><span><strong>__N__</strong> gesprekken</span><span><strong>__NS__</strong> soorten</span><span><strong>__NB__</strong> beurten</span></p>
  __TABS__
</div>
</header>
<div class="wrap">
<main id="main">
<section id="lijst" aria-label="Alle oefengesprekken">
  <div style="display:flex;flex-direction:column;gap:22px">
  <ol class="howto">
    <li><b>Lees de casus</b>Wie is de ander, wat staat vast en wat moet je bereiken.</li>
    <li><b>Bereid je voor</b>Beantwoord de voorbereidingsvragen en vergelijk met het voorbeeld.</li>
    <li><b>Voer het gesprek</b>Typ per beurt wat jij zegt, zoals je het hardop zou zeggen. Kies daarna welke aanpak erop lijkt.</li>
    <li><b>Bespreek na</b>Je score per vaardigheid, je eigen zinnen naast de sterkste aanpak, en wat de acteur wist.</li>
  </ol>
  <div class="filters" role="group" aria-label="Kies een soort gesprek">__FILTERS__</div>
  __SECTIONS__
  <p class="note">Gebaseerd op de workshops gespreksvaardigheden 1 tot en met 6 (pdf's, zonder sprekersnotities) en de samenvattingen op deze site. De casussen zijn uitgewerkt naar de oefencasussen uit de workshops; namen zijn verzonnen. De sterkste aanpak is vaak ook de volledigste zin. Kies daarom eerlijk welke aanpak het meest lijkt op wat jij typte: alleen dan zegt je score iets.</p>
  </div>
</section>
<section id="gesprek" hidden aria-live="off"></section>
</main>
</div>
__SITEFOOT__
<script type="application/json" id="data">__DATA__</script>
<script>
(function () {
  "use strict";
  var DATA = JSON.parse(document.getElementById("data").textContent);
  var KEY = "fm-gesprekken-" + DATA.vak, PUNT = { goed: 2, matig: 1, zwak: 0 }, LABEL = { goed: "Goed", matig: "Matig", zwak: "Zwak" };
  var SOORT = {}; DATA.soorten.forEach(function (s) { SOORT[s.key] = s; });
  var G = {}; DATA.gesprekken.forEach(function (g) { G[g.id] = g; });
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- opslag (zelfde patroon als lsGet in de oefenpagina: type controleren, anders de standaardwaarde) ---------- */
  function lsGet(k, d) {
    try {
      var raw = localStorage.getItem(k); if (!raw) return d;
      var v = JSON.parse(raw);
      if (v == null || typeof v !== typeof d || Array.isArray(v) !== Array.isArray(d)) return d;
      return v;
    } catch (e) { return d; }
  }
  var store = lsGet(KEY, {});
  if (!store.r || typeof store.r !== "object" || Array.isArray(store.r)) store.r = {};
  if (!store.p || typeof store.p !== "object" || Array.isArray(store.p)) store.p = {};
  if (typeof store.h !== "boolean") store.h = true;
  function save() { try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) {} }

  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function max(g) { return g.beurten.length * 2; }

  /* ---------- overzicht ---------- */
  function status() {
    Array.prototype.forEach.call(document.querySelectorAll("[data-status]"), function (s) {
      var id = s.getAttribute("data-status"), r = store.r[id], g = G[id];
      s.className = "gc-status";
      if (!r || typeof r.b !== "number") { s.textContent = "Nog niet geoefend"; return; }
      var pct = r.b / max(g);
      s.textContent = "Beste: " + r.b + " van " + max(g) + " punten" + (r.n > 1 ? " · " + r.n + " keer" : "");
      s.classList.add(pct >= 0.8 ? "ok" : "mid");
    });
  }
  var filt = Array.prototype.slice.call(document.querySelectorAll(".filters button"));
  filt.forEach(function (b) {
    b.addEventListener("click", function () {
      var k = b.getAttribute("data-s");
      filt.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      Array.prototype.forEach.call(document.querySelectorAll(".soort"), function (s) { s.hidden = !!k && s.getAttribute("data-s") !== k; });
    });
  });

  /* ---------- één gesprek ---------- */
  var view = document.getElementById("gesprek"), lijst = document.getElementById("lijst");
  var S = null;  // lopend gesprek

  function header(g, step) {
    var wrap = el("div"); wrap.style.cssText = "display:flex;flex-direction:column;gap:14px";
    var back = el("a", "back", "← Alle gesprekken"); back.href = "#lijst"; wrap.appendChild(back);
    var h = el("div", "ghead"); h.appendChild(el("span", "avatar", g.naam.charAt(0)));
    var t = el("div"); t.appendChild(el("span", "chip", SOORT[g.soort].naam)); t.appendChild(el("h2", null, g.titel)); t.appendChild(el("small", null, "Met " + g.naam + ", " + g.wie));
    h.appendChild(t); wrap.appendChild(h);
    var st = el("ol", "steps"); ["Casus", "Gesprek", "Nabespreking"].forEach(function (n, i) {
      var li = el("li", i < step ? "done" : "", n); if (i === step) li.setAttribute("aria-current", "step"); st.appendChild(li);
    });
    wrap.appendChild(st);
    return wrap;
  }
  function list(items) { var ul = el("ul"); items.forEach(function (x) { ul.appendChild(el("li", null, x)); }); return ul; }
  function panel(title) { var p = el("div", "panel"); if (title) p.appendChild(el("h3", null, title)); return p; }

  function casus(g) {
    view.textContent = ""; view.appendChild(header(g, 0));
    var p1 = panel("Jouw rol"); p1.appendChild(el("p", null, g.rol)); view.appendChild(p1);
    var p2 = panel("De situatie"); g.situatie.forEach(function (t) { p2.appendChild(el("p", null, t)); }); view.appendChild(p2);
    var grid = el("div", "casus-grid");
    var p3 = panel("Wat je weet"); p3.appendChild(list(g.vast)); grid.appendChild(p3);
    var p4 = panel("Wat je moet bereiken"); p4.appendChild(list(g.doel)); grid.appendChild(p4);
    view.appendChild(grid);
    var v = el("div", "valkuil"); v.appendChild(el("b", null, "Let op: ")); v.appendChild(document.createTextNode(g.valkuil)); view.appendChild(v);
    if (g.prep.length) {
      var pp = panel("Voorbereiding"); pp.appendChild(el("p", "note", "Zoals in de workshop: bereid je kort voor. Wat je typt, blijft in deze browser staan."));
      var box = el("div", "prep"), saved = Array.isArray(store.p[g.id]) ? store.p[g.id] : [];
      g.prep.forEach(function (q, i) {
        var d = el("div"), id = "prep-" + g.id + "-" + i, lab = el("label", null, q.v); lab.htmlFor = id; d.appendChild(lab);
        var ta = el("textarea"); ta.id = id; ta.rows = 2; ta.value = typeof saved[i] === "string" ? saved[i] : "";
        ta.addEventListener("input", function () { var a = Array.isArray(store.p[g.id]) ? store.p[g.id] : []; a[i] = ta.value; store.p[g.id] = a; save(); });
        d.appendChild(ta);
        var det = el("details"); det.appendChild(el("summary", null, "Vergelijk met een voorbeeld")); det.appendChild(el("p", null, q.a)); d.appendChild(det);
        box.appendChild(d);
      });
      pp.appendChild(box); view.appendChild(pp);
    }
    var row = el("div", "row");
    var start = el("button", "btn", "Start het gesprek"); start.type = "button"; start.addEventListener("click", function () { gesprek(g); });
    row.appendChild(start);
    var tg = el("label", "toggle"), cb = el("input"); cb.type = "checkbox"; cb.checked = store.h;
    cb.addEventListener("change", function () { store.h = cb.checked; save(); });
    tg.appendChild(cb); tg.appendChild(document.createTextNode("Toon per beurt de fase en een hint"));
    row.appendChild(tg); view.appendChild(row);
    show(); window.scrollTo(0, 0);
  }

  function gesprek(g) {
    S = { g: g, i: 0, ant: [], t0: Date.now(), busy: false, nodes: [] };
    view.textContent = ""; view.appendChild(header(g, 1));
    var chat = el("div", "chat");
    var top = el("div", "chat-top"); top.appendChild(el("span", "avatar", g.naam.charAt(0)));
    var who = el("div", "who"); who.appendChild(el("b", null, g.naam)); S.faseTxt = el("small", null, ""); who.appendChild(S.faseTxt); top.appendChild(who);
    S.clock = el("span", "clock", "0:00"); S.clock.title = "Tijd sinds de start. Op het tentamen heb je tien minuten."; top.appendChild(S.clock);
    chat.appendChild(top);
    S.log = el("ol", "log"); S.log.setAttribute("aria-live", "polite"); chat.appendChild(S.log);
    var comp = el("div", "composer");
    S.hint = el("p", "hint"); comp.appendChild(S.hint);
    S.ta = el("textarea"); S.ta.rows = 2; S.ta.placeholder = "Typ wat jij zegt, zoals je het hardop zou zeggen…"; S.ta.setAttribute("aria-label", "Wat zeg jij?");
    S.ta.addEventListener("keydown", function (e) { if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); send(false); } });
    comp.appendChild(S.ta);
    var row = el("div", "row");
    var skip = el("button", "linkbtn", "Ik weet het niet, laat de aanpakken zien"); skip.type = "button"; skip.addEventListener("click", function () { send(true); });
    S.btn = el("button", "btn", "Zeg het"); S.btn.type = "button"; S.btn.addEventListener("click", function () { send(false); });
    row.appendChild(skip); row.appendChild(S.btn); comp.appendChild(row);
    S.comp = comp; chat.appendChild(comp);
    view.appendChild(chat);
    clearInterval(S.timer);
    S.timer = setInterval(tick, 1000);
    window.scrollTo(0, 0);
    say(g.binnenkomst, function () { prompt(); });
  }
  function tick() {
    if (!S || !S.clock.isConnected) return;
    var s = Math.floor((Date.now() - S.t0) / 1000);
    S.clock.textContent = Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2);
    S.clock.classList.toggle("over", s >= 600);
  }
  function add(node) { S.log.appendChild(node); node.scrollIntoView({ block: "nearest", behavior: reduce ? "auto" : "smooth" }); return node; }
  function bubble(kind, text, who) {
    var li = el("li", "msg " + kind); li.appendChild(el("span", "who", who)); li.appendChild(el("span", "txt", text));
    if (kind === "ander" && /^\(/.test(text) && /\)$/.test(text)) li.classList.add("regie");
    return li;
  }
  // de ander zegt iets, met een kort "typt…" ervoor
  function say(text, then, mark) {
    if (!text) { if (then) then(); return; }
    var g = S.g, ty = el("li", "msg ander typing"); ty.appendChild(el("span", "who", g.naam)); var t = el("span", "txt"); t.appendChild(el("i")); t.appendChild(el("i")); t.appendChild(el("i")); ty.appendChild(t);
    var token = S.token = {}; add(ty); if (mark) mark.push(ty);
    setTimeout(function () {
      if (!S || S.token !== token) return;
      var b = bubble("ander", text, g.naam); ty.replaceWith(b); if (mark) mark[mark.indexOf(ty)] = b;
      b.scrollIntoView({ block: "nearest", behavior: reduce ? "auto" : "smooth" });
      if (then) then();
    }, reduce ? 150 : Math.min(1600, 500 + text.length * 6));
  }
  function prompt() {
    var g = S.g, b = g.beurten[S.i];
    S.faseTxt.textContent = "Fase " + (S.i + 1) + " van " + g.beurten.length + ": " + b.fase;
    S.hint.textContent = "";
    if (store.h) { S.hint.appendChild(el("b", null, b.fase + " · " + b.vh + ". ")); S.hint.appendChild(document.createTextNode(b.opdracht)); }
    S.hint.hidden = !store.h;
    S.comp.hidden = false; S.ta.disabled = false; S.btn.disabled = false; S.ta.value = "";
    if (window.matchMedia("(min-width: 700px)").matches) S.ta.focus({ preventScroll: true });
  }
  function send(skip) {
    if (!S || S.busy) return;
    var text = S.ta.value.trim();
    if (!skip && !text) { S.ta.focus(); S.ta.placeholder = "Typ eerst wat jij zegt, of kies 'Ik weet het niet'."; return; }
    S.busy = true; S.comp.hidden = true;
    var g = S.g, b = g.beurten[S.i], mark = [];
    // de knop 'opnieuw' bij de vorige beurt verdwijnt zodra je verder praat
    Array.prototype.forEach.call(S.log.querySelectorAll(".retry"), function (r) { r.remove(); });
    if (store.h) mark.push(add(el("li", "fase", "Fase " + (S.i + 1) + ": " + b.fase)));
    var me = bubble("ik" + (skip ? " leeg" : ""), skip ? "(je wist het niet en bekijkt de aanpakken)" : text, "Jij");
    mark.push(add(me));
    var pk = el("li", "pick"), q = el("p", null, skip ? "Welke aanpak zou jij kiezen?" : "Welke aanpak lijkt het meest op wat jij zei?");
    q.appendChild(el("small", null, "Kies eerlijk: het gaat om de bedoeling en het effect van je zin, niet om de precieze woorden."));
    pk.appendChild(q);
    shuffle(b.opties).forEach(function (o) {
      var bt = el("button", "opt", o.zin); bt.type = "button";
      bt.addEventListener("click", function () { choose(o, text, skip, pk, mark); });
      pk.appendChild(bt);
    });
    mark.push(add(pk));
    S.busy = false;
    var first = pk.querySelector(".opt"); if (first && window.matchMedia("(min-width: 700px)").matches) first.focus({ preventScroll: true });
  }
  function choose(o, text, skip, pk, mark) {
    if (!S || S.busy) return; S.busy = true;
    var g = S.g, i = S.i, b = g.beurten[i];
    var a = S.ant[i] || (S.ant[i] = { first: o.o, tries: 0 });
    a.tries++; a.last = o.o; a.zin = text; a.skip = skip; a.keuze = o.zin; a.fb = o.fb;
    var fb = el("li", "fbk " + o.o);
    fb.appendChild(el("span", "lbl", LABEL[o.o] + (a.tries > 1 ? " · poging " + a.tries : "")));
    var qz = el("p"); qz.appendChild(el("q", null, o.zin)); fb.appendChild(qz);
    fb.appendChild(el("p", null, o.fb));
    if (o.o !== "goed") {
      var best = b.opties.filter(function (x) { return x.o === "goed"; })[0];
      var det = el("details", "beter"); det.appendChild(el("summary", null, "Laat de sterkste aanpak zien"));
      var bp = el("p"); bp.appendChild(el("b", null, "Sterker: ")); bp.appendChild(document.createTextNode(best.zin)); det.appendChild(bp);
      fb.appendChild(det);
    }
    pk.replaceWith(fb); mark[mark.indexOf(pk)] = fb;
    var next = function () {
      S.i++;
      if (S.i < g.beurten.length) {
        if (o.o !== "goed") retryBtn(fb, mark, i);
        say(g.beurten[S.i].acteur, function () { S.busy = false; prompt(); }, mark);
      } else {
        if (o.o !== "goed") retryBtn(fb, mark, i);
        S.busy = false; einde();
      }
    };
    say(o.re, next, mark);
  }
  function retryBtn(fb, mark, i) {
    var row = el("div", "row retry"), r = el("button", "btn ghost", "Probeer deze beurt opnieuw"); r.type = "button";
    r.addEventListener("click", function () {
      if (!S || S.busy) return;
      S.token = {};  // lopende "typt…" stoppen
      mark.forEach(function (n) { if (n && n.parentNode) n.remove(); });
      Array.prototype.forEach.call(S.log.querySelectorAll(".einde"), function (n) { n.remove(); });
      S.i = i; S.busy = false; prompt();
    });
    row.appendChild(r); fb.appendChild(row);
  }
  function einde() {
    S.comp.hidden = true; S.faseTxt.textContent = "Gesprek afgerond";
    var e = el("li", "einde"); e.appendChild(el("p", "note", "Het gesprek is afgelopen."));
    var bt = el("button", "btn", "Naar de nabespreking"); bt.type = "button"; bt.addEventListener("click", nabespreking);
    e.appendChild(bt); add(e);
  }

  function nabespreking() {
    var g = S.g; clearInterval(S.timer);
    var secs = Math.floor((Date.now() - S.t0) / 1000);
    var pts = 0, per = {};
    g.beurten.forEach(function (b, i) {
      var a = S.ant[i], p = a ? PUNT[a.first] : 0; pts += p;
      per[b.vh] = per[b.vh] || [0, 0]; per[b.vh][0] += p; per[b.vh][1] += 2;
    });
    var r = store.r[g.id] && typeof store.r[g.id] === "object" ? store.r[g.id] : { b: 0, n: 0 };
    r.b = Math.max(typeof r.b === "number" ? r.b : 0, pts); r.n = (typeof r.n === "number" ? r.n : 0) + 1; r.m = max(g); r.d = new Date().toISOString().slice(0, 10);
    store.r[g.id] = r; save(); status();

    view.textContent = ""; view.appendChild(header(g, 2));
    var ps = panel(), sc = el("div", "score"), big = el("div", "big", pts + ""); big.appendChild(el("small", null, " van " + max(g)));
    var pct = pts / max(g), oord = pct >= 0.85 ? "Sterk gesprek. Let nu vooral op hoe je het hardop zegt." : pct >= 0.6 ? "Voldoende, maar met duidelijke verbeterpunten." : "Nog onvoldoende. Lees de feedback en doe het gesprek opnieuw.";
    var txt = el("div"); txt.appendChild(el("p", "oord", oord));
    txt.appendChild(el("p", "note", "Telt je eerste keuze per beurt (goed 2, matig 1, zwak 0). Tijd: " + Math.floor(secs / 60) + ":" + ("0" + (secs % 60)).slice(-2) + " (op het tentamen tien minuten)."));
    sc.appendChild(big); sc.appendChild(txt); ps.appendChild(sc);
    var bars = el("div", "bars"), zwakst = null;
    ["Luisteren", "Regulerend", "Zenden"].forEach(function (k) {
      if (!per[k]) return;
      var row = el("div", "bar"), tr = el("span", "tr"), fill = el("i"); fill.style.width = Math.round(per[k][0] / per[k][1] * 100) + "%"; tr.appendChild(fill);
      row.appendChild(el("span", null, k === "Regulerend" ? "Regulerend" : k)); row.appendChild(tr); row.appendChild(el("span", null, per[k][0] + "/" + per[k][1]));
      bars.appendChild(row);
      if (per[k][0] < per[k][1] && (!zwakst || per[k][0] / per[k][1] < per[zwakst][0] / per[zwakst][1])) zwakst = k;
    });
    ps.appendChild(el("h3", null, "Per soort gespreksvaardigheid")); ps.appendChild(bars);
    if (zwakst) ps.appendChild(el("p", "note", "Je zwakste kant in dit gesprek: " + zwakst.toLowerCase() + (zwakst === "Luisteren" ? " (doorvragen, samenvatten, gevoel reflecteren)." : zwakst === "Regulerend" ? " (openen, structuur bewaken, begrenzen, afronden)." : " (duidelijk informeren, je boodschap brengen, feedback geven).")));
    view.appendChild(ps);

    var pt = panel("Beurt voor beurt"), ul = el("ol", "turns");
    g.beurten.forEach(function (b, i) {
      var a = S.ant[i] || {}, li = el("li", "turn"), h = el("h4", null, (i + 1) + ". " + b.fase + " ");
      if (a.first) h.appendChild(el("span", "lbl " + a.first, LABEL[a.first] + (a.last && a.last !== a.first ? ", daarna " + LABEL[a.last].toLowerCase() : "")));
      li.appendChild(h);
      var p1 = el("p"); p1.appendChild(el("span", "k", "Jij zei")); p1.appendChild(document.createTextNode(a.skip || !a.zin ? "(niets getypt)" : a.zin)); li.appendChild(p1);
      var best = b.opties.filter(function (x) { return x.o === "goed"; })[0], firstO = b.opties.filter(function (x) { return x.o === a.first; })[0];
      if (firstO && a.first !== "goed") {
        var p2 = el("p"); p2.appendChild(el("span", "k", "Jouw eerste keuze")); p2.appendChild(document.createTextNode(firstO.zin)); li.appendChild(p2);
        li.appendChild(el("p", "fbt", firstO.fb));
      }
      var p3 = el("p"); p3.appendChild(el("span", "k", a.first === "goed" ? "Sterkste aanpak (jouw keuze)" : "Sterkste aanpak")); p3.appendChild(document.createTextNode(best.zin)); li.appendChild(p3);
      if (a.first === "goed") li.appendChild(el("p", "fbt", best.fb));
      ul.appendChild(li);
    });
    pt.appendChild(ul); view.appendChild(pt);

    var pc = panel("Kijk kritisch naar je eigen zinnen"), soort = SOORT[g.soort];
    pc.appendChild(el("p", "note", "Waar de beoordelaar bij een " + soort.naam.toLowerCase() + " op let. Vink alleen aan wat je echt terugziet in wat jij typte, niet in de aanpak die je koos."));
    var ch = el("ul", "checks");
    soort.let.forEach(function (c) { var li = el("li"), lab = el("label"), cb = el("input"); cb.type = "checkbox"; lab.appendChild(cb); lab.appendChild(el("span", null, c)); li.appendChild(lab); ch.appendChild(li); });
    pc.appendChild(ch); view.appendChild(pc);

    var pa = panel(), det = el("details", "achter"); det.appendChild(el("summary", null, "Achter de schermen: zo speelde de acteur " + g.naam));
    det.appendChild(el("p", null, g.achter)); pa.appendChild(det); pa.appendChild(el("p", "note", "Bron: " + g.bron)); view.appendChild(pa);

    var row = el("div", "row"), again = el("button", "btn", "Doe dit gesprek opnieuw"); again.type = "button"; again.addEventListener("click", function () { gesprek(g); });
    row.appendChild(again);
    var idx = DATA.gesprekken.indexOf(g), nxt = DATA.gesprekken[(idx + 1) % DATA.gesprekken.length];
    var nb = el("a", "btn ghost", "Volgende: " + nxt.titel); nb.href = "#g-" + nxt.id; row.appendChild(nb);
    var al = el("a", "btn ghost", "Alle gesprekken"); al.href = "#lijst"; row.appendChild(al);
    view.appendChild(row);
    window.scrollTo(0, 0);
  }

  function show() { lijst.hidden = true; view.hidden = false; }
  function route() {
    var m = /^#g-([a-z0-9-]+)$/.exec(location.hash);
    if (S) { S.token = {}; clearInterval(S.timer); S = null; }
    if (m && G[m[1]]) { casus(G[m[1]]); return; }
    view.hidden = true; view.textContent = ""; lijst.hidden = false; status();
    var s = /^#soort-([a-z]+)$/.exec(location.hash);
    if (s) { var b = document.querySelector('.filters button[data-s="' + s[1] + '"]'); if (b) b.click(); }
  }
  window.addEventListener("hashchange", route);
  route();
})();
</script>
__BAR_JS__
</body>
</html>
"""


def build():
    totaal = {}
    for vak, c in VAKKEN.items():
        mod = load(c["module"])
        per = {s["key"]: [g for g in mod.GESPREKKEN if g["soort"] == s["key"]] for s in mod.SOORTEN}
        filters = ['<button type="button" data-s="" aria-pressed="true">Alle</button>'] + \
                  [f'<button type="button" data-s="{s["key"]}" aria-pressed="false">{esc(s["naam"])}</button>' for s in mod.SOORTEN]
        sections = "\n".join(section(s, per[s["key"]]) for s in mod.SOORTEN)
        data = dict(vak=vak, soorten=mod.SOORTEN, gesprekken=mod.GESPREKKEN)
        blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        a1, a2, a3, a4 = c["accent"]
        nb = sum(len(g["beurten"]) for g in mod.GESPREKKEN)
        page = PAGE
        for k, v in dict(NAAM=esc(c["naam"]), CODE=c["code"], N=str(len(mod.GESPREKKEN)), NS=str(len(mod.SOORTEN)), NB=str(nb),
                         FILTERS="".join(filters), SECTIONS=sections,
                         SITEBAR=sitenav.bar("../../", vak, "casus"), TABS=sitenav.tabs("../../", vak, "gesprek"),
                         CRUMBS=sitenav.crumbs("../../", vak, "Oefengesprekken"), SITEFOOT=sitenav.footer("../../"),
                         TABS_CSS=sitenav.TABS_CSS, BAR_CSS=sitenav.bar_css(), BAR_JS=sitenav.BAR_JS,
                         A1=a1, A2=a2, A3=a3, A4=a4, DATA=blob).items():
            page = page.replace(f"__{k}__", v)
        assert "__" not in page.replace(blob, ""), vak
        os.makedirs(os.path.join(OUT, vak), exist_ok=True)
        open(os.path.join(OUT, vak, "index.html"), "w", encoding="utf-8").write(page)
        totaal[vak] = dict(gesprekken=len(mod.GESPREKKEN), soorten=len(mod.SOORTEN), beurten=nb)
        print("gesprekken", vak, len(mod.GESPREKKEN), "gesprekken,", nb, "beurten,", len(page) // 1024, "KB")
    return totaal


if __name__ == "__main__":
    build()
