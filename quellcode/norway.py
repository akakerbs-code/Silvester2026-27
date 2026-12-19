# -*- coding: utf-8 -*-
"""Norwegen-Kapitel: Fähren ab Nordjütland, Ausflugsvarianten, Ziele (Stand 19.12.2026)."""

NOK_PER_EUR = 10.7   # Kurs Mitte Dezember 2026 (ca.)
ANFAHRT = "ca. 35–40 km · ca. 40 Min. mit dem Auto von Jerup zum Fährhafen Hirtshals"

# Fährverbindungen. status: ok = Zeiten aus Reederei-Quelle, uc = unbestätigt (Sekundärquelle / Feiertage)
FERRIES = [
 dict(id="cl-krs", op="Color Line", col="#c8102e", route="Hirtshals ⇄ Kristiansand", ship="SuperSpeed 1 (Schnellfähre)", dur="3 Std. 15 Min.",
      out=[("12:15", "15:30"), ("20:45", "ca. 0:00")], back=[("08:00", "11:15"), ("16:30", "19:45")],
      valid="Ganzjährig, 2 × täglich je Richtung. Um Weihnachten und Neujahr ändert sich der Fahrplan, an manchen Tagen gibt es nur eine Abfahrt.",
      status="uc", price="Fußpassagier ab ca. 24 € pro Person und Strecke, Preise schwanken stark. Kinder 4–15 Jahre meist 50 % günstiger, unter 4 Jahren gratis.",
      checkin="Spätestens 60 Min. vor Abfahrt am Terminal sein.", web="colorline.de", terminal="Norgeskajen 2, 9850 Hirtshals",
      lat=57.5945, lon=9.9660),
 dict(id="fl-krs", op="Fjord Line", col="#00315c", route="Hirtshals ⇄ Kristiansand", ship="MS Bergensfjord / Stavangerfjord (Kreuzfahrtfähre)", dur="ca. 3 Std. 55 Min.",
      out=[("09:30", "13:25"), ("19:15", "ca. 23:00")], back=[("14:30", "ca. 18:25")],
      valid="Laut Fjord Line gültig vom 21.09. bis 29.12.2026 – für die Tage danach Fahrplan auf fjordline.com prüfen. Die Schnellfähre Fjord FSTR fährt nur März–September.",
      status="ok", price="Ab ca. 31 € pro Person und Strecke (dynamisch).",
      checkin="60 Min. vor Abfahrt einchecken, spätestens 30 Min. vorher an Bord.", web="fjordline.com/de", terminal="Containerkajen 4, 9850 Hirtshals",
      lat=57.5965, lon=9.9585),
 dict(id="cl-lar", op="Color Line", col="#c8102e", route="Hirtshals ⇄ Larvik", ship="SuperSpeed 2 (Schnellfähre)", dur="3 Std. 45 Min. – 4 Std.",
      out=[("12:45", "16:45"), ("22:30", "02:55")], back=[("08:00", "11:55"), ("17:35", "21:40")],
      valid="Ganzjährig. Zeiten stammen aus einem Vergleichsportal – über die Feiertage unbedingt bei Color Line prüfen.",
      status="uc", price="Ohne Fahrzeug ab ca. 41 € pro Person und Strecke.",
      checkin="Spätestens 60 Min. vor Abfahrt.", web="colorline.de", terminal="Norgeskajen 2, 9850 Hirtshals",
      lat=57.5945, lon=9.9660),
]

GONE = [
 ("Frederikshavn → Oslo", "Gibt es nicht mehr: Stena Line hat die Linie nach über 40 Jahren eingestellt, und DFDS hält laut eigener Website seit April 2025 nicht mehr in Frederikshavn."),
 ("Frederikshavn → Göteborg", "Von Frederikshavn fährt nur noch Stena Line nach Göteborg (Schweden), nicht nach Norwegen. Hin und zurück am selben Tag lohnt laut Fährportalen nicht."),
]

# Ausflugsvarianten (Zeiten = Vorschläge)
PLANS = [
 dict(title="Tagesausflug Kristiansand", when="nur bis 29.12. – z. B. am 28. oder 29.12.", tag="Empfehlung für einen Tag",
      note="Hin mit Fjord Line, zurück mit Color Line – zwei einzelne Tickets buchen. So bleiben rund 2 Stunden in Kristiansand. Beide Terminals liegen mitten in der Stadt, alles ist zu Fuß erreichbar.",
      stops=[("07:45", "Abfahrt in Jerup", "Ca. 40 Min. bis Hirtshals", ""),
             ("08:30", "Check-in Fjord Line", "Spätestens 60 Min. vor Abfahrt", "fl-krs"),
             ("09:30", "Fähre ab Hirtshals", "Frühstück an Bord, Ankunft 13:25", "fl-krs"),
             ("13:30", "Fiskebrygga", "Mittagessen am Fischkai", "fiskebrygga"),
             ("14:30", "Markens gate & Posebyen", "Kurzer Bummel durch die Altstadt", "posebyen"),
             ("15:30", "Check-in Color Line", "Rückfahrt um 16:30, Ankunft 19:45", "cl-krs"),
             ("20:30", "Zurück in Jerup", "Ca. 40 Min. ab Hirtshals", "")]),
 dict(title="Kristiansand mit Übernachtung", when="2 Tage, z. B. 27./28. oder 28./29.12.", tag="Am entspanntesten",
      note="Nicht an 24.–26.12., 31.12. und 1.1. planen: In Norwegen sind dann Feiertage, und die Fähren fahren nach Sonderfahrplan.",
      stops=[("09:30", "Fähre ab Hirtshals", "Fjord Line, Ankunft 13:25 (bis 29.12.); alternativ Color Line 12:15 → 15:30", "fl-krs"),
             ("13:30", "Fiskebrygga", "Fischsuppe oder Krabben am Kai", "fiskebrygga"),
             ("15:00", "Posebyen & Christiansholm", "Holzhäuser und Festung, dunkel ab ca. 15:30", "christiansholm"),
             ("17:00", "Kunstsilo", "Kunst im Kornsilo; Mi–Fr bis 21 Uhr", "kunstsilo"),
             ("Tag 2", "Dyreparken", "Zoo, täglich geöffnet, 12 km östlich", "dyreparken"),
             ("16:30", "Rückfahrt", "Color Line ab Kristiansand, Ankunft 19:45 in Hirtshals", "cl-krs")]),
 dict(title="Larvik & Stavern", when="2 Tage mit Übernachtung", tag="Alternative im Osten",
      note="Larvik liegt näher an Oslo, ist im Winter aber ruhiger als Kristiansand. Die Zeiten sind unbestätigt.",
      stops=[("12:45", "Fähre ab Hirtshals", "Color Line SuperSpeed 2, Ankunft 16:45", "cl-lar"),
             ("17:30", "Larvik am Abend", "Hafen und Innenstadt", "larvik"),
             ("Tag 2", "Bøkeskogen", "Nördlichster Buchenwald, Spaziergang", "bokeskogen"),
             ("12:00", "Stavern", "Weiße Küstenstadt, 8 km südlich", "stavern"),
             ("17:35", "Rückfahrt", "Color Line ab Larvik, Ankunft 21:40 in Hirtshals", "cl-lar")]),
]

# Ziele (Norwegen + Wartezeit in Hirtshals)
ITEMS = [
 dict(id="fiskebrygga", tags=["Essen","Hafen","Gratis"], name="Fiskebrygga", town="Kristiansand",
      addr="Gravane, 4610 Kristiansand, Norwegen", lat=58.1431, lon=7.9930, phone="", web="visitnorway.de",
      hours="Fischkai mit Restaurants und Fischmarkt. Die Restaurants haben eigene, im Winter oft kürzere Öffnungszeiten.", status="uc",
      price="Kai kostenlos; Restaurants mit norwegischem Preisniveau (deutlich teurer als in Dänemark)", rating="—", g12="Für Gruppen vorher reservieren.",
      ferry="5–10 Min. zu Fuß von den Fährterminals",
      tip="Der erste Halt nach der Fähre: Fischsuppe, Krabben und Fischmarkt direkt am Wasser. Von hier startet auch der Stadtspaziergang am Kanal entlang.", img="fish"),
 dict(id="kunstsilo", tags=["Kultur","Indoor"], name="Kunstsilo", town="Kristiansand",
      addr="Sjølystveien 8, 4610 Kristiansand, Norwegen", lat=58.1398, lon=7.9962, phone="+47 38 07 49 00", web="kunstsilo.no",
      hours="Ausstellungen Mo, Di, Sa, So 11–17 Uhr, Mi–Fr 11–21 Uhr. An Feiertagen abweichend.", status="uc",
      price="Eintritt siehe kunstsilo.no (Studierende frei)", rating="Prix Versailles: „schönstes Museum der Welt“", g12="Brasserie im Erdgeschoss – Tisch reservieren.",
      ferry="ca. 15 Min. zu Fuß von den Fährterminals",
      tip="Ehemaliger Getreidesilo von 1935, seit 2024 Kunstmuseum mit über 5.500 Werken nordischer Kunst. Der perfekte Plan für einen dunklen, regnerischen Nachmittag. Gleich daneben steht das Konzerthaus Kilden.", img="museum"),
 dict(id="posebyen", tags=["Kultur","Gratis","Spaziergang"], name="Posebyen & Markens gate", town="Kristiansand",
      addr="Posebyen, 4614 Kristiansand, Norwegen", lat=58.1478, lon=7.9925, phone="", web="visitnorway.de",
      hours="Frei zugänglich. Die Läden in der Fußgängerzone Markens gate haben normale Öffnungszeiten; am 24. und 31.12. schließen sie früh, am 25./26.12. und 1.1. sind sie zu.", status="uc",
      price="Kostenlos", rating="—", g12="Ideal für die ganze Gruppe.",
      ferry="10 Min. zu Fuß von den Fährterminals",
      tip="Eine der größten Sammlungen alter weißer Holzhäuser in Nordeuropa, direkt neben der Fußgängerzone Markens. Im Dezember mit Weihnachtsbeleuchtung besonders schön.", img="church"),
 dict(id="christiansholm", tags=["Kultur","Gratis","Hafen"], name="Christiansholm festning", town="Kristiansand",
      addr="Østre Strandgate 52, 4610 Kristiansand, Norwegen", lat=58.1440, lon=8.0003, phone="", web="visitnorway.de",
      hours="Außenanlage frei zugänglich.", status="uc",
      price="Kostenlos", rating="—", g12="Ideal für die ganze Gruppe.",
      ferry="ca. 15 Min. zu Fuß von den Fährterminals",
      tip="Runde Festung von 1672 an der Strandpromenade. Von hier geht der Blick über den Hafen und den Stadtstrand Bystranda.", img="harbor"),
 dict(id="dyreparken", tags=["Kinder","Natur"], name="Dyreparken (Zoo)", town="Kristiansand",
      addr="Dyreparken, 4609 Kardemomme By, Norwegen", lat=58.1845, lon=8.1330, phone="+47 97 05 97 00", web="dyreparken.no",
      hours="Laut Dyreparken jeden Tag im Jahr geöffnet. Im Winter ist das Programm kleiner; Uhrzeiten siehe Website.", status="uc",
      price="Eintritt siehe dyreparken.no", rating="Norwegens meistbesuchte Familienattraktion", g12="Gruppenpreise auf Anfrage.",
      ferry="ca. 12 km östlich der Stadt – Bus oder Taxi",
      tip="Über 100 Tierarten und Norwegens größte Familienattraktion. Im Winter ist es ruhig, und Tiger und Kamele tragen dickes Winterfell. Eher etwas für den zweiten Tag mit Übernachtung.", img="deer"),
 dict(id="larvik", tags=["Hafen","Gratis"], name="Larvik", town="Larvik",
      addr="Revet 8, 3263 Larvik, Norwegen", lat=59.0505, lon=10.0335, phone="+47 22 94 42 00", web="visitnorway.de",
      hours="Hafenstadt am Larviksfjord, das Color-Line-Terminal liegt ca. 2 km vom Zentrum.", status="uc",
      price="", rating="—", g12="—",
      ferry="Fähre ab Hirtshals ca. 3¾ Std.",
      tip="Ruhige Stadt am Fjord. Lohnt sich als Ausgangspunkt für Bøkeskogen und Stavern, wenn ihr übernachtet.", img="harbor"),
 dict(id="bokeskogen", tags=["Natur","Gratis","Spaziergang"], name="Bøkeskogen", town="Larvik",
      addr="Bøkeskogen, 3264 Larvik, Norwegen", lat=59.0610, lon=10.0280, phone="", web="visitnorway.de",
      hours="Frei zugänglich.", status="uc",
      price="Kostenlos", rating="—", g12="Ideal für die ganze Gruppe.",
      ferry="ca. 2 km vom Fährterminal Larvik",
      tip="Der nördlichste Buchenwald der Welt, direkt am Stadtrand. Im Winter ein ruhiger Spaziergang mit Blick auf den Farrisvatnet-See.", img="forest"),
 dict(id="stavern", tags=["Hafen","Gratis","Spaziergang"], name="Stavern", town="Larvik",
      addr="Stavern, 3290 Larvik, Norwegen", lat=59.0000, lon=10.0350, phone="", web="visitnorway.de",
      hours="Frei zugänglich.", status="uc",
      price="Kostenlos", rating="—", g12="—",
      ferry="ca. 8 km südlich von Larvik",
      tip="Kleiner Küstenort mit weißen Holzhäusern und der alten Marinebasis Fredriksvern. Im Winter sehr ruhig, gut für einen Spaziergang am Wasser.", img="beach"),
 dict(id="oceanarium", tags=["Kinder","Indoor","Wartezeit"], name="Nordsøen Oceanarium", town="Hirtshals (Dänemark)",
      addr="Willemoesvej 2, 9850 Hirtshals", lat=57.5866, lon=9.9800, phone="", web="nordsoenoceanarium.dk",
      hours="Laut Enjoy Nordjylland geschlossen am 19.–23.12., 25.12. und 31.12.; am 24.12. 9:30–13:00 Uhr. An den übrigen Tagen geöffnet, Uhrzeiten siehe Website.", status="uc",
      price="Eintritt siehe Website", rating="Größtes Aquarium Nordeuropas", g12="Gut für Gruppen.",
      ferry="",
      tip="Liegt rund 1 km vom Fährhafen. Gut, wenn ihr vor der Abfahrt Zeit habt, zum Beispiel vor der Mittagsfähre um 12:15: Robbenfütterung und Taucher im riesigen Becken. Auch ohne Norwegen-Fahrt ein guter Regentag-Ausflug.", img="pool"),
]

TIPS = [
 ("Ausweis", ["Jede Person braucht einen gültigen Reisepass oder Personalausweis – auch Kinder (Kinderreisepass).", "Norwegen ist nicht in der EU, aber im Schengen-Raum. Kontrollen gibt es trotzdem."]),
 ("Geld", [f"Währung: Norwegische Krone (NOK). 1 € ≈ {NOK_PER_EUR:.1f} NOK (Mitte Dez. 2026).", "Kartenzahlung funktioniert praktisch überall, Bargeld braucht ihr kaum.", "Norwegen ist spürbar teurer als Dänemark, vor allem Essen gehen und Alkohol."]),
 ("Handy", ["In Norwegen gilt EU-Roaming, ihr telefoniert also wie zu Hause.", "Auf See wählt sich das Handy aber oft ins teure Schiffsnetz ein: an Bord Flugmodus an oder Roaming aus."]),
 ("Zoll zurück nach Dänemark", ["Pro Person ab 17 Jahren: 1 l Spirituosen (oder 3 l Likörwein), 4 l Wein und 16 l Bier.", "Tabak: 200 Zigaretten oder 250 g Tabak.", "Das gilt auch für Einkäufe im Duty-free an Bord."]),
 ("Buchen", ["Online bei Color Line bzw. Fjord Line buchen, als Gruppe früh. Als Fußpassagiere reist ihr am günstigsten.", "Die günstigen „Dagstur“-Angebote von Color Line gibt es nur ab Norwegen, nicht ab Hirtshals.", "Mit dem Auto: Parkplätze am Terminal in Hirtshals."]),
 ("Feiertage in Norwegen", ["Am 25./26.12. und 1.1. sind die Geschäfte zu.", "Am 24. und 31.12. schließen die Läden mittags."]),
]

SOURCES = [
 ("Fjord Line – Fahrplan Hirtshals–Kristiansand", "fjordline.com/de/p/unsere-routen/hirtshals-kristiansand (Stand 24.09.2026)"),
 ("Color Line – Abfahrten, Tagesausflug-Regeln", "danskeposten.no (Color Line Kristiansand–Hirtshals) · hirtshalskristiansand.de"),
 ("Color Line – Larvik-Zeiten, Preise", "hirtshalskristiansand.de · pincamp.de · ferryhopper.com"),
 ("Frederikshavn–Oslo eingestellt", "newsinenglish.no (Stena) · dfds.com (keine Fahrten über Frederikshavn seit April 2025)"),
 ("Zollmengen Norwegen → Dänemark", "fjordline.com/da/p/taxfree-kvoter · borger.dk/Toldregler"),
 ("Kristiansand – Ziele", "kunstsilo.no · dyreparken.no · visitnorway.no · visitsorlandet.com"),
 ("Nordsøen Oceanarium – Feiertage", "enjoynordjylland.com/jul/julens-aabningstider-i-nordjylland"),
 ("Wechselkurs EUR/NOK", "poundsterlinglive.com (10.12.2026: ca. 10,70)"),
]


# ---------- Kartenskizze Skagerrak (eigene Zeichnung, Näherung) ----------
def _p(lon, lat):
    return (lon - 7.3) * 95, (59.45 - lat) * 178

NO_COAST = [(7.0, 58.0), (7.46, 58.03), (7.75, 58.07), (8.0, 58.14), (8.38, 58.25), (8.6, 58.34), (8.77, 58.46), (8.93, 58.62),
            (9.23, 58.72), (9.41, 58.87), (9.75, 59.0), (10.03, 59.03), (10.22, 59.13), (10.4, 59.27), (10.55, 59.45), (10.75, 59.3),
            (10.95, 59.15), (11.27, 59.1), (11.6, 59.6)]
DK_COAST = [(9.45, 57.15), (9.6, 57.3), (9.8, 57.48), (9.96, 57.59), (10.18, 57.6), (10.45, 57.69), (10.64, 57.75), (10.59, 57.72),
            (10.52, 57.66), (10.45, 57.6), (10.44, 57.55), (10.47, 57.5), (10.53, 57.45), (10.55, 57.4), (10.53, 57.3), (10.4, 57.15)]
SE_COAST = [(11.27, 59.1), (11.2, 58.9), (11.25, 58.6), (11.5, 58.3), (11.75, 57.9), (12.5, 57.5), (12.5, 60.0), (11.6, 60.0)]

def nor_map(animated=True):
    P = lambda L: " ".join(f"{x:.0f},{y:.0f}" for x, y in (_p(*q) for q in L))
    hi, krs, lar, jer, fh, osl = _p(9.965, 57.594), _p(7.99, 58.143), _p(10.035, 59.048), _p(10.4185, 57.5215), _p(10.54, 57.44), _p(10.73, 59.9)
    r1 = f"M{hi[0]:.0f},{hi[1]:.0f} C{hi[0]-40:.0f},{hi[1]-50:.0f} {krs[0]+70:.0f},{krs[1]+40:.0f} {krs[0]:.0f},{krs[1]:.0f}"
    r2 = f"M{hi[0]:.0f},{hi[1]:.0f} C{hi[0]+30:.0f},{hi[1]-90:.0f} {lar[0]-30:.0f},{lar[1]+100:.0f} {lar[0]:.0f},{lar[1]:.0f}"
    r3 = f"M{fh[0]:.0f},{fh[1]:.0f} C{fh[0]+40:.0f},{fh[1]-120:.0f} {osl[0]+20:.0f},{osl[1]+180:.0f} {fh[0]+60:.0f},{fh[1]-250:.0f}"
    def ship(path, dur, delay):
        if not animated:
            return ""
        return (f'<g class="nship"><path d="M-9,-3 L9,-3 L6,4 L-6,4 Z" fill="#fff" stroke="#17323a" stroke-width="1.5"/><rect x="-3" y="-8" width="6" height="5" fill="#c8102e"/>'
                f'<animateMotion dur="{dur}s" begin="{delay}s" repeatCount="indefinite" path="{path}" rotate="0" keyPoints="0;1;1;0;0" keyTimes="0;0.42;0.5;0.92;1" calcMode="linear"/></g>')
    def lab(pt, t, dx=8, dy=4, anchor="start", w="700", c="#17323a"):
        return f'<circle cx="{pt[0]:.0f}" cy="{pt[1]:.0f}" r="5" fill="{c}" stroke="#fff" stroke-width="2"/><text x="{pt[0]+dx:.0f}" y="{pt[1]+dy:.0f}" text-anchor="{anchor}" font-size="13" font-weight="{w}" fill="#17323a" stroke="#fff" stroke-width="3" paint-order="stroke">{t}</text>'
    return f'''<svg class="normap" xmlns="http://www.w3.org/2000/svg" viewBox="0 40 420 345" role="img" aria-label="Skizze der Fährrouten von Hirtshals nach Kristiansand und Larvik">
<rect x="0" y="40" width="420" height="345" fill="#cfe3e6"/>
<polygon points="{P(NO_COAST + [(11.2, 60.5), (7.0, 60.5)])}" fill="#e9eee3" stroke="#b7c7b0"/>
<polygon points="{P(SE_COAST)}" fill="#efece2" stroke="#c9c2ad"/>
<polygon points="{P(DK_COAST + [(10.4, 56.9), (9.45, 56.9)])}" fill="#f4ead2" stroke="#d6c69c"/>
<text x="120" y="110" font-size="15" font-weight="700" fill="#6f8a68" letter-spacing="3">NORWEGEN</text>
<text x="416" y="132" font-size="10" font-weight="700" fill="#9a907a" letter-spacing="1" text-anchor="end">SCHWEDEN</text>
<text x="150" y="372" font-size="12" font-weight="700" fill="#a8945e" letter-spacing="2">DÄNEMARK</text>
<text x="40" y="320" font-size="14" font-style="italic" fill="#5b8590">Skagerrak</text>
<path d="{r3}" fill="none" stroke="#b8432f" stroke-width="2" stroke-dasharray="3 5" opacity=".7"/>
<text x="{fh[0]+50:.0f}" y="{fh[1]-200:.0f}" font-size="11" fill="#b8432f" font-weight="700" transform="rotate(-62 {fh[0]+50:.0f} {fh[1]-200:.0f})">nach Oslo: eingestellt</text>
<path d="{r1}" fill="none" stroke="#1d4e5a" stroke-width="3" stroke-dasharray="8 6"/>
<path d="{r2}" fill="none" stroke="#1d4e5a" stroke-width="3" stroke-dasharray="8 6"/>
{ship(r1, 9, 0)}{ship(r2, 11, 2)}
{lab(krs, "Kristiansand", 8, -8)}{lab(lar, "Larvik", 9, 4)}{lab(hi, "Hirtshals", -9, 18, "end", c="#c8102e")}{lab(jer, "Jerup", 9, 5, c="#f0b429")}{lab(fh, "Frederikshavn", 9, 5, w="600")}
<text x="{(hi[0]+krs[0])/2-40:.0f}" y="{(hi[1]+krs[1])/2+16:.0f}" font-size="12" font-weight="700" fill="#1d4e5a" stroke="#cfe3e6" stroke-width="3" paint-order="stroke">3¼–4 Std.</text>
<text x="{(hi[0]+lar[0])/2+22:.0f}" y="{(hi[1]+lar[1])/2:.0f}" font-size="12" font-weight="700" fill="#1d4e5a" stroke="#cfe3e6" stroke-width="3" paint-order="stroke">ca. 4 Std.</text>
</svg>'''
