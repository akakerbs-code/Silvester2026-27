# -*- coding: utf-8 -*-
import subprocess
import data, art, content as T
from common import *
import photos as PH

def badge(status):
    t, c = STATUS[status]
    return f'<span class="st {c}">{t}</span>'

def pic(x, km):
    km = km if isinstance(km, str) else f"{km} km"
    p = PH.photo(x["id"])
    if p:
        k, cap = p
        return f'<div class="pic ph"><img src="file://{PH.IMG}/{k}.jpg" alt=""><span class="km">{km}</span><span class="cap">{esc(cap)} · {esc(PH.credit_short(k))}</span></div>'
    return f'<div class="pic">{art.ILL[x["img"]]()}<span class="km">{km}</span></div>'

def card(x, show_price=True):
    km, mins = data.dist(x["lat"], x["lon"])
    w = web_url(x.get("web", ""))
    rows = [f'<div class="row"><b>Adresse</b><span>{esc(x["addr"])}</span></div>']
    if x.get("ferry") and x["lat"] > 58:
        rows.append(f'<div class="row"><b>Anfahrt</b><span>Fähre ab Hirtshals · {esc(x["ferry"])}</span></div>')
        km = "Norwegen"
    else:
        rows.append(f'<div class="row"><b>Anfahrt</b><span>ca. {km} km · ca. {mins} Min. mit dem Auto ab Jerup</span></div>')
    rows.append(f'<div class="row"><b>Zeiten</b><span>{esc(x["hours"])} {badge(x["status"])}</span></div>')
    if show_price and x.get("price"):
        rows.append(f'<div class="row"><b>Preise</b><span>{esc(x["price"])}</span></div>')
    if x.get("rating") and x["rating"] != "—":
        rows.append(f'<div class="row"><b>Bewertung</b><span>{esc(x["rating"])}</span></div>')
    if x.get("g12") and x["g12"] != "—":
        rows.append(f'<div class="row"><b>Gruppen</b><span>{esc(x["g12"])}</span></div>')
    contact = []
    if x.get("phone"):
        contact.append(f'<a href="tel:{x["phone"].replace(" ","")}">{esc(x["phone"])}</a>')
    if w:
        contact.append(f'<a href="{esc(w)}">{esc(x["web"].split("/")[0])}</a>')
    if contact:
        rows.append(f'<div class="row"><b>Kontakt</b><span>{" · ".join(contact)}</span></div>')
    tags = "".join(f'<i>{esc(t)}</i>' for t in x.get("tags", []))
    return f'''<article class="card {('closed' if x['status']=='closed' else '')}">
 {pic(x, km)}
 <div class="body"><div class="tags">{tags}<em>{esc(x["town"])}</em></div><h3>{esc(x["name"])}</h3>
 {''.join(rows)}
 <div class="tipqr"><p class="tip">{esc(x["tip"])}</p><a class="qrw" href="{esc(maps_url(x))}">{qr_svg(maps_url(x))}<small>Google Maps</small></a></div></div></article>'''

def page(inner, cls="", title="", num=None, kicker=""):
    head = f'<header class="ph"><span class="kick">{kicker}</span><h2>{title}</h2></header>' if title else ""
    foot = f'<footer class="pf"><span>Jerup · Silvester 2026/27</span><span>{num}</span></footer>' if num else ""
    return f'<section class="page {cls}">{head}{inner}{foot}</section>'

def grid(items, per=4, filler=""):
    for i in range(0, len(items), per):
        part = items[i:i+per]
        extra = ""
        if filler and len(part) < per and i + per >= len(items):
            span = per - len(part)
            extra = f'<div class="box" style="grid-column:span {min(span,2)}">{filler}</div>'
        yield '<div class="grid">' + "".join(card(x) for x in part) + extra + '</div>'

pages = []
FILL_REST = """<h3>Essen gehen als große Gruppe</h3><div class="bx2"><ul>
<li><b>Früh reservieren:</b> zwischen den Jahren sind viele Lokale voll oder nur an einzelnen Tagen offen.</li>
<li><b>Gruppenmenü anfragen:</b> ein festes Menü oder Buffet spart Zeit und Geld.</li>
<li><b>Kinder:</b> Empire, Bone’s und Frida haben kindgerechte Karten bzw. Buffets.</li></ul><ul>
<li><b>Bezahlen:</b> Karte wird fast überall akzeptiert; Bedienung ist in Dänemark im Preis enthalten – Trinkgeld ist freiwillig.</li>
<li><b>Mittag statt Abend:</b> ‚Frokost‘ (Mittagessen) ist oft günstiger – und es ist ab 15:40 Uhr dunkel.</li>
<li><b>Silvesterabend:</b> die meisten Restaurants sind am 31.12. zu oder ausgebucht – das große Essen am besten in der Unterkunft planen.</li></ul></div>"""
FILL_BREAK = """<h3>Frühstück in der Unterkunft</h3><ul>
<li><b>Rundstykker & Wienerbrød</b> am Vortag beim Bäcker vorbestellen – pro Person etwa 2–3 Brötchen.</li>
<li>Supermärkte mit Bäckerei-Theke (z. B. føtex) öffnen früh; SPAR Ålbæk regulär ab 7 Uhr.</li>
<li>An 25./26.12. und am 1.1. sind die meisten Läden geschlossen – Brot einfrieren!</li>
<li>Dänische Klassiker: Rugbrød, Spegepølse, Leverpostej, Hindbærsnitte.</li></ul>"""
FILL_SIGHTS = """<h3>Gratis oder mit Eintritt?</h3><div class="bx2"><div><p class="lbl">Kostenlos</p><p>Råbjerg Mile · Grenen (Parkgebühr) · Den Tilsandede Kirke · Strände Jerup & Ålbæk · Palmestranden · Bangsbo Dyrehave</p>
<p class="lbl">Mit Eintritt</p><p>Skagens Museum · Kystmuseet Skagen · Schwimmbäder · Bowling · Kino</p></div>
<div><p class="lbl">Kleine Kinder</p><p>Hirschgehege, Schwimmbad (33 °C-Becken), Kinderbahnen bei SkawBowling</p><p class="lbl">Jugendliche</p><p>Terminalen1, Kino, Düne erklimmen</p><p class="lbl">Erwachsene</p><p>Skagens Museum, Møllehuset, Sonnenuntergang an der Kirche</p></div></div>"""
n = [1]
def nxt():
    n[0] += 1
    return n[0]

# --- Cover
_ck = PH.first("cover", "grenen")
_bursts = art.fireworks().replace('<rect width="400" height="240" fill="#10283a"/>', '')
COVERART = (f'<div class="cvph"><img src="file://{PH.IMG}/{_ck}.jpg" alt=""><div class="cvov"></div><div class="cvfw">{_bursts}</div><span class="cvcap">{esc(PH.credit_short(_ck))}</span></div>') if _ck else art.fireworks()
pages.append(f'''<section class="page cover"><div class="cvart">{COVERART}</div>
<div class="cvtext"><p class="kick">Nordjütland · Dänemark · Umkreis 30 km</p>
<h1>Jerup<br><span>Silvester 2026/27</span></h1>
<p class="lead">Urlaubsführer für Nordjütland – Restaurants, Einkaufen, Feuerwerk, Ausflüge und Wetter im Umkreis von 30 km – dazu ein Fährausflug nach Norwegen.</p>
<ol class="toc"><li><b>Auf einen Blick</b><span>2</span></li><li><b>Restaurants & Frühstück</b><span>3</span></li><li><b>Einkaufen & Feiertage</b><span>8</span></li><li><b>Silvester & Feuerwerk</b><span>10</span></li><li><b>Sehenswertes & Aktivitäten</b><span>12</span></li><li><b>Wetter & Tagesausflüge</b><span>16</span></li><li><b>Ausflug nach Norwegen</b><span>18</span></li><li><b>Quellen & Bildnachweise</b><span>22</span></li></ol>
<p class="stand">Recherchestand: 12. Dezember 2026, Norwegen-Kapitel: 19. Dezember 2026 · Preise: 1 € ≈ 7,46 DKK · 1 € ≈ 10,7 NOK</p></div></section>''')

# --- Overview
pts = []
for L, col in ((data.RESTAURANTS + data.BREAKFAST, "#b8432f"), (data.SHOPS, "#2f6f7a"), (data.SIGHTS, "#3f7f4f")):
    for x in L:
        pts.append(dict(id=x["id"], lat=x["lat"], lon=x["lon"], col=col, name=x["name"]))
hol = "".join(f'<li class="h-{s}"><b>{d}</b><span>{e or "&nbsp;"}</span><em>{t}</em></li>' for d, e, s, t in T.HOLIDAYS)
pages.append(page(f'''<div class="ov"><div class="ovmap">{mapsvg(pts)}<p class="legend"><span style="--c:#b8432f">Essen</span><span style="--c:#2f6f7a">Einkaufen</span><span style="--c:#3f7f4f">Ausflüge</span><span style="--c:#f0b429">Jerup</span></p><p class="fine">Kartenskizze nicht maßstabsgetreu für die Küstenlinie; Kreise zeigen Luftlinie ab Jerup.</p></div>
<div class="ovside"><h4>Die Tage rund um Silvester</h4><ul class="hol">{hol}</ul>
<h4>So liest du diesen Führer</h4><p class="lg"><span class="st st-ok">bestätigt</span> Zeit stammt aus aktueller Quelle<br><span class="st st-uc">Zeiten unbestätigt</span> bitte vorher anrufen<br><span class="st st-cl">saisonal geschlossen</span> im Winter zu</p>
<p class="small">Entfernungen und Fahrzeiten sind berechnete Näherungswerte ab Jerup. Jeder QR-Code öffnet den Ort in Google Maps – im PDF auf dem Handy auch einfach antippen.</p>
<div class="gm"><b>Alle Orte als Google-Karte</b><span>Datei „Jerup Silvester Orte.kml“ in Google My Maps (google.com/maps/d) importieren: Neue Karte → Importieren. Danach in der Google-Maps-App unter „Gespeichert → Karten“.</span></div>
<div class="sos"><b>112</b><span>Notruf (Polizei, Feuerwehr, Rettung)</span></div>
<div class="sos2"><b>09:01–15:40</b><span>Tageslicht am 31.12. – Ausflüge früh starten</span></div></div></div>''', "", "Auf einen Blick", nxt(), "Übersicht"))

# --- Restaurants
order = ["skagenfisk", "ruths", "mimis", "aalbaek", "pennas", "fiskebaren", "pakhuset", "nerd", "empire", "bones", "frida", "mollehuset", "saeson", "holger"]
rs = [next(r for r in data.RESTAURANTS if r["id"] == i) for i in order]
intro = '''<p class="intro">Viele Lokale haben über die Feiertage verkürzt oder geschlossen. Für Gruppen gilt immer: <b>einige Tage vorher reservieren</b> und nach Feiertagszeiten fragen. Buffets (Empire, Frida, Mimis) sind mit gemischten Altersgruppen am entspanntesten.</p>'''
chunks = list(grid(rs, filler=FILL_REST))
for i, ch in enumerate(chunks):
    pages.append(page((intro if i == 0 else "") + ch, "", "Restaurants & Gastronomie" + (" (Forts.)" if i else ""), nxt(), "Fisch · Steak · Regional · Meerblick"))
pages.append(page('<p class="intro">Frühstück und Brunch bieten in der Gegend vor allem Bäckereien. Eine richtige Brunch-Karte haben wir für die Feiertage nicht bestätigt gefunden – Tipp: Brötchen am Vortag vorbestellen und in der Unterkunft brunchen.</p>' + "".join(grid(data.BREAKFAST, filler=FILL_BREAK)), "", "Frühstück & Brunch", nxt(), "Bäckereien · Cafés"))

# --- Shopping
rules = "".join(f"<li>{esc(r)}</li>" for r in T.SHOP_RULES)
cal = "".join(f'<div class="day h-{s}"><b>{d}</b><span>{t}</span></div>' for d, e, s, t in T.HOLIDAYS)
pages.append(page(f'<div class="cal">{cal}</div><ul class="rules">{rules}</ul>' + "".join(grid(data.SHOPS[:2], 2)), "", "Einkaufen über die Feiertage", nxt(), "Supermärkte · Discounter · Regionales"))
pages.append(page("".join(grid(data.SHOPS[2:], 4)), "", "Einkaufen (Forts.)", nxt(), "Großeinkauf · Fisch"))

# --- Fireworks
key = "".join(f'<div class="fk"><span>{a}</span><b>{b}</b><p>{c}</p></div>' for a, b, c in T.FW_KEY)
dist_rows = "".join(f'<tr><td class="d1">{a}</td><td class="d2">{b}</td><td>{c}</td></tr>' for a, b, c in T.FW_DIST)
rings = '''<svg class="rings" viewBox="0 0 300 300"><circle cx="150" cy="150" r="140" fill="#fbe9d0"/><circle cx="150" cy="150" r="70" fill="#f7d7a6"/><circle cx="150" cy="150" r="7" fill="#f6e4b0"/>
<g transform="translate(150 150)"><path d="M-14 0 l14 -16 l14 16 v16 h-28z" fill="#b8432f"/><rect x="-14" y="0" width="28" height="16" fill="#fff" stroke="#17323a"/></g>
<text x="150" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#17323a">100 m – alle Feuerwerke</text><text x="150" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#17323a">200 m – Raketen</text>
<text x="150" y="196" text-anchor="middle" font-size="11" fill="#17323a">Reetdach / Kiefern / Heide</text><text x="150" y="268" text-anchor="middle" font-size="11" fill="#17323a">in Windrichtung verdoppeln</text></svg>'''
TRAD = """<div class="box trad"><h3>Silvester auf Dänisch</h3><ul><li><b>18:00 Uhr</b> – Neujahrsansprache des Königs im Fernsehen (DR1)</li><li><b>Kransekage</b> (Marzipan-Ringturm) und Sekt um Mitternacht</li><li><b>Mitternacht:</b> Man springt vom Stuhl ‚ins neue Jahr‘</li><li><b>Rathausuhr</b> aus Kopenhagen zählt im TV die letzten Sekunden</li></ul></div>"""
hol_fw = "".join(f"<li>{esc(r)}</li>" for r in T.FW_HOLIDAY)
pages.append(page(f'<div class="fwtop"><div class="fwart">{art.fireworks()}</div><div class="fkeys">{key}</div></div><div class="fwmid">{rings}<div><table class="dist"><thead><tr><th>Abstand</th><th>in Windrichtung</th><th>wozu</th></tr></thead><tbody>{dist_rows}</tbody></table><p class="small">Quelle: borger.dk. Laut Gemeinde Kopenhagen gelten Windstärken über 5 m/s als „Wind“ – an der Küste fast immer der Fall.</p>{TRAD}</div></div>', "fw", "Silvester & Feuerwerk", nxt(), "Regeln in Dänemark"))
shops_fw = "".join(f'<div class="fws"><div><h3>{esc(s["name"])}</h3><p>{esc(s["addr"])} · ca. {data.dist(s["lat"],s["lon"])[0]} km</p><p class="small">{esc(s["note"])}</p><p class="small"><span class="st st-uc">Öffnungszeiten unbestätigt</span> Verkauf gesetzlich nur 15.–31.12.</p></div><a class="qrw" href="{esc(maps_url(dict(s, id=s["id"])))}">{qr_svg(maps_url(dict(s, id=s["id"])))}<small>Maps</small></a></div>' for s in data.FIREWORKS_SHOPS)
safety = "".join(f"<li>{esc(r)}</li>" for r in T.FW_SAFETY)
pages.append(page(f'<h4>Ferienhausgebiete & Strände</h4><ul class="rules">{hol_fw}</ul><h4>Legale Verkaufsstellen</h4><div class="fwsgrid">{shops_fw}</div><h4>Sicher ins neue Jahr</h4><ul class="safe">{safety}</ul>', "", "Feuerwerk: vor Ort", nxt(), "Ferienhaus · Strand · Kaufen"))

# --- Sights
sorder = ["palme", "raabjerg", "grenen", "kirke", "jerupstrand", "dyrehave", "skagensmuseum", "kystskagen", "svommehal", "skagensvom", "terminalen", "skawbowling", "palads", "kystbangsbo", "odde"]
ss = [next(s for s in data.SIGHTS if s["id"] == i) for i in sorder]
winter = '<p class="intro"><b>Winter-Tipp:</b> Natur-Highlights (Råbjerg Mile, Grenen, Strände) sind gratis und rund um die Uhr offen – am schönsten zwischen 10 und 15 Uhr. Für Regentage: Schwimmbad, Bowling, Kino und Skagens Museum (27.–30.12.).</p>'
for i, ch in enumerate(grid(ss, filler=FILL_SIGHTS)):
    pages.append(page((winter if i == 0 else "") + ch, "", "Sehenswürdigkeiten & Aktivitäten" + (" (Forts.)" if i else ""), nxt(), "Natur · Kultur · Indoor · Kinder"))

# --- Weather
_wk = PH.first("storm", "grenen2")
WART = (f'<div class="pic ph" style="height:100%"><img src="file://{PH.IMG}/{_wk}.jpg" alt=""><span class="cap">{"Herbststurm in Skagen" if _wk=="storm" else "Graues Winterwetter am Kattegat"} · {esc(PH.credit_short(_wk))}</span></div>') if _wk else art.weather()
WCHART = """<h4>Klimanormalwerte Dänemark (DMI 1991–2020)</h4><div class="wch">""" + "".join(f'<div class="wcr"><span>{l}</span><div class="bars"><div class="bar b1" style="width:{d/m*100:.0f}%"><em>Dez {str(d).replace(".",",")}{u}</em></div><div class="bar b2" style="width:{j/m*100:.0f}%"><em>Jan {str(j).replace(".",",")}{u}</em></div></div></div>' for l,d,j,m,u in [("Mitteltemperatur",2.8,1.6,4," °C"),("Niederschlag",70.9,65.3,80," mm"),("Sonnenstunden",42.9,52.0,60," h")]) + "</div>"
WDEC = """<h4>Welcher Tag für welches Ziel?</h4><div class="wdec"><div><b>Klar & kalt</b><span>Grenen, Råbjerg Mile, Kirche zum Sonnenuntergang</span></div><div><b>Grau & trocken</b><span>Strandspaziergang, Hirschgehege, Skagen-Hafen</span></div><div><b>Regen</b><span>Schwimmbad, Skagens Museum, Kino</span></div><div><b>Sturm</b><span>Bowling, Kino, Brettspiele in der Unterkunft – keine Dünen!</span></div></div>"""
wt = "".join(f'<div class="wt"><b>{a}</b><span>{b}</span><em>{c}</em></div>' for a, b, c in T.WEATHER)
wtx = "".join(f"<p>{esc(p)}</p>" for p in T.WEATHER_TEXT)
day = '<div class="daybar"><div class="dark" style="width:37.5%"></div><div class="light" style="width:27.8%"><span>09:01 – 15:40</span></div><div class="dark" style="width:34.7%"></div></div><div class="dayax"><span>0 Uhr</span><span>6</span><span>12</span><span>18</span><span>24</span></div>'
pages.append(page(f'<div class="wtop"><div class="wart">{WART}</div><div class="wtgrid">{wt}</div></div><h4>Tageslicht am 31. Dezember</h4>{day}<div class="wtx">{wtx}</div>{WCHART}{WDEC}', "", "Wetter zum Jahreswechsel", nxt(), "Temperatur · Wind · Niederschlag"))
import maps_extra as MX, web as _W
def _rq(t):
    ids = MX.trip_ids(t, _W.STOPMAP)
    if len(ids) < 2: return ''
    u = MX.route_url(ids)
    return f'<a class="rqr" href="{esc(u)}">{qr_svg(u)}<small>Ganze Tour in Google Maps</small></a>'
trips = "".join(f'<div class="trip"><div class="trh"><div><h3>{esc(t["title"])}</h3><p class="when">{esc(t["when"])}</p></div>{_rq(t)}</div><ol>' + "".join(f'<li><b>{a}</b><span><strong>{esc(b)}</strong> – {esc(c)}</span></li>' for a, b, c in t["stops"]) + '</ol></div>' for t in data.DAYTRIPS)
pages.append(page(f'<div class="trips">{trips}</div><p class="small">Alle Uhrzeiten sind Vorschläge. Öffnungszeiten vor Ort prüfen, siehe Kennzeichnung bei den einzelnen Zielen.</p>', "", "Abwechslungsreiche Tagesausflüge", nxt(), "Fünf Pläne für die Gruppe"))


# --- Norwegen
import norway as NO
_fer = "".join(f"""<div class="fer" style="--c:{f['col']}"><div class="fhd"><b>{esc(f['op'])}</b><span>{esc(f['route'])}</span></div>
<div class="fbd"><p class="fship">{esc(f['ship'])} · {esc(f['dur'])} {badge(f['status'])}</p>
<table class="ftt"><tr><th>ab Hirtshals</th><th>zurück ab {esc(f['route'].split('⇄ ')[1])}</th></tr><tr><td>{'<br>'.join(f'{a} → {b}' for a, b in f['out'])}</td><td>{'<br>'.join(f'{a} → {b}' for a, b in f['back'])}</td></tr></table>
<p>{esc(f['valid'])}</p><p><b>Preis:</b> {esc(f['price'])} <b>Check-in:</b> {esc(f['checkin'])}</p></div>
<a class="qrw" href="{esc(maps_url(dict(id=f['id'], name=f['op']+' Terminal', addr=f['terminal'])))}">{qr_svg(maps_url(dict(id=f['id'], name=f['op']+' Terminal', addr=f['terminal'])))}<small>Terminal</small></a></div>""" for f in NO.FERRIES)
_gone = "".join(f'<li><b>{esc(a)}:</b> {esc(b)}</li>' for a, b in NO.GONE)
_nf = "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in (("40 Min.", "Jerup → Fährhafen Hirtshals"), ("3¼ Std.", "schnellste Fähre nach Kristiansand"), ("ca. 2 Std.", "in Kristiansand beim Tagesausflug"), (f"{NO.NOK_PER_EUR:.1f} NOK".replace(".", ","), "≈ 1 Euro (Mitte Dez. 2026)")))
pages.append(page(f"""<div class="ntop"><div class="nmap">{NO.nor_map(False)}<p class="small">Eigene Kartenskizze, nicht maßstabsgetreu.</p></div><div><div class="nfacts">{_nf}</div><div class="box nkurz"><h3>Kurz gesagt</h3><p>Von Hirtshals, rund 40 Minuten von Jerup, fahren Fähren nach Kristiansand und Larvik. Sie kommen im Winter erst mittags oder nachmittags in Norwegen an.</p><p>Bis zum 29.12. geht ein echter Tagesausflug: <b>Fjord Line hin um 09:30</b> (an 13:25) und <b>Color Line zurück um 16:30</b> (an 19:45). Dann bleiben rund 2 Stunden in Kristiansand. Schöner ist eine Übernachtung. Nicht an 24.–26.12., 31.12. und 1.1. planen.</p></div></div></div>
<h4>Fährverbindungen ab Hirtshals</h4>{_fer}
<div class="gone"><h4>Gibt es nicht (mehr)</h4><ul>{_gone}</ul></div>""", "", "Ausflug nach Norwegen", nxt(), "Mit der Fähre über das Skagerrak"))
_pl = "".join(f"""<div class="trip"><div class="trh"><div><p class="ptag">{esc(p['tag'])}</p><h3>{esc(p['title'])}</h3><p class="when">{esc(p['when'])}</p></div></div><p class="pnote">{esc(p['note'])}</p><ol>""" + "".join(f'<li><b>{a}</b><span><strong>{esc(b)}</strong> – {esc(c)}</span></li>' for a, b, c, _ in p["stops"]) + "</ol></div>" for p in NO.PLANS)
_tips = "".join(f'<div class="box"><h3>{esc(h)}</h3><ul>{"".join(f"<li>{esc(t)}</li>" for t in l)}</ul></div>' for h, l in NO.TIPS)
pages.append(page(f'<div class="trips ntrips">{_pl}</div><h4>Gut zu wissen</h4><div class="ntips">{_tips}</div>', "", "So klappt der Norwegen-Ausflug", nxt(), "Drei Varianten"))
_nitems = [x for x in NO.ITEMS if x["id"] != "larvik"]
for i, ch in enumerate(grid(_nitems, 4)):
    pages.append(page(ch, "", "Was ihr in Norwegen machen könnt" + (" (Forts.)" if i else ""), nxt(), "Kristiansand · Larvik · Hirtshals"))

# --- Sources
_all_ids = [x["id"] for x in data.RESTAURANTS + data.BREAKFAST + data.SHOPS + data.SIGHTS + NO.ITEMS + NO.FERRIES]
CRED = "".join(f'<li><b>{esc(PH.credit(k)["title"])}</b><span>{esc(PH.credit(k)["artist"][:60])} · {esc(PH.credit(k)["lic"])} · <a href="{esc(PH.credit(k)["url"])}">Commons-Seite</a></span></li>' for k in PH.used_keys(_all_ids))
src = "".join(f'<li><b>{esc(a)}</b><span>{esc(b)}</span></li>' for a, b in T.SOURCES + NO.SOURCES)
pages.append(page(f'''<ul class="src">{src}</ul><div class="note"><h4>Wichtige Hinweise</h4><p>Alle Angaben wurden am 12.12.2026 anhand von Internetquellen geprüft, das Norwegen-Kapitel am 19.12.2026. Öffnungszeiten über Weihnachten und Neujahr veröffentlichen viele Betriebe erst kurzfristig – alles, was nicht ausdrücklich bestätigt ist, ist als <span class="st st-uc">Zeiten unbestätigt</span> gekennzeichnet. Bewertungen stammen aus Drittportalen und können sich ändern. Entfernungen sind berechnet (Luftlinie × Straßenfaktor). Fotos stammen von Wikimedia Commons (freie Lizenzen, siehe Bildnachweise) und zeigen teils Sommeraufnahmen oder die Umgebung eines Ortes; wo kein passendes Foto existiert, ist eine eigene Illustration abgebildet.</p><p>Dieser Führer ersetzt keine Rechtsberatung – maßgeblich sind die Regeln von borger.dk und der Frederikshavn Kommune.</p></div>''', "", "Quellen & Hinweise", nxt(), "Stand 19.12.2026"))
pages.append(page(f'<p class="intro">Alle Fotos stammen von Wikimedia Commons und stehen unter freien Lizenzen (CC0, Public Domain, CC BY, CC BY-SA). Bearbeitung: verkleinert und zugeschnitten. Lizenztexte: creativecommons.org/licenses.</p><ul class="src cred">{CRED}</ul>', "", "Bildnachweise", nxt(), "Fotos"))

CSS = open("pdf.css").read()
doc = f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>Jerup Silvester 2026/27 – Urlaubsführer</title><style>{font_face()}{CSS}</style></head><body>{"".join(pages)}</body></html>'''
open("print.html", "w").write(doc)
print("pages", len(pages))
