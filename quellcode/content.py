# -*- coding: utf-8 -*-
"""Textbausteine (Regeln, Wetter, Quellen)."""

HOLIDAYS = [
 ("Do 24.12.", "Heiligabend", "zu", "Läden geschlossen (Lukkeloven)"),
 ("Fr 25.12.", "1. Weihnachtstag", "zu", "Läden geschlossen"),
 ("Sa 26.12.", "2. Weihnachtstag", "zu", "Läden geschlossen"),
 ("So 27.12.", "", "auf", "Normal geöffnet – Großeinkauf!"),
 ("Mo 28.12.", "", "auf", "Normal geöffnet"),
 ("Di 29.12.", "", "auf", "Normal geöffnet"),
 ("Mi 30.12.", "", "auf", "Letzter voller Einkaufstag"),
 ("Do 31.12.", "Silvester", "halb", "Läden nur bis 15:00 Uhr"),
 ("Fr 1.1.", "Neujahr", "zu", "Läden geschlossen*"),
]

SHOP_RULES = [
 "Laut dänischem Ladenschlussgesetz (Lukkeloven) sind Geschäfte an Heiligabend, an beiden Weihnachtstagen und an Neujahr geschlossen; an Silvester ist ab 15:00 Uhr Schluss.",
 "Ausnahmen: kleinere Lebensmittelgeschäfte unter einer Umsatzgrenze, Tankstellen (Kraftstoff), Blumenläden und Apotheken dürfen teils öffnen – welche Läden das vor Ort sind, ist unbestätigt.",
 "*Neu ab 1.1.2027: Läden in den Ortszentren von Städten unter 16.850 Einwohnern dürfen auch an diesen Tagen öffnen. Ob Skagen, Sæby oder Ålbæk auf der amtlichen Liste stehen, ist unbestätigt – also nicht darauf verlassen.",
 "Tipp für 12 Personen: Großeinkauf am 27.12. oder 28.12. bei føtex Frederikshavn; Getränke und Silvester-Menü bis spätestens 30.12. besorgen.",
]

FW_KEY = [
 ("Verkauf", "15.–31. Dezember", "Nur in dieser Zeit wird Silvesterfeuerwerk verkauft. Am 31.12. schließen die Läden um 15 Uhr – am besten bis zum 30.12. kaufen."),
 ("Abbrennen", "nur 31.12. und 1.1.", "Seit dem Jahreswechsel 2024/25 gilt der verkürzte Zeitraum (früher ab 27.12.). Wer außerhalb zündet, riskiert ein Bußgeld von rund 2.000–2.500 DKK."),
 ("Alter", "ab 18 Jahren", "Silvesterfeuerwerk nur ab 18. Kleinfeuerwerk der Kategorie F1 (Knallerbsen, Wunderkerzen, Tischbomben) ab 15 Jahren, ganzjährig."),
 ("Menge", "max. 5 kg NEM", "Ein Haushalt darf höchstens 5 kg Netto-Explosivstoff zu Hause lagern. Nur CE-gekennzeichnetes Feuerwerk mit dänischer Anleitung kaufen."),
]

FW_DIST = [
 ("10 m", "20 m", "Raketen: zu Gebäudeöffnungen (Fenster, Türen)"),
 ("100 m", "200 m", "Alle Feuerwerke: zu Gebäuden mit leicht entzündlichem Dach (z. B. Reet)"),
 ("100 m", "200 m", "Alle Feuerwerke: zu Nadelbäumen, Heide und brennbarer Vegetation"),
 ("100 m", "200 m", "Alle Feuerwerke: zu Höfen mit Nutztieren, Hundepensionen, Tieren im Freien"),
 ("200 m", "400 m", "Raketen: zu Reetdächern und brennbarer Vegetation"),
]

FW_HOLIDAY = [
 "Ferienhausgebiete rund um Jerup liegen oft zwischen Kiefern, Heide, Dünen und Reetdachhäusern. Wegen der 200-m-Regel (in Windrichtung 400 m) sind Raketen dort praktisch kaum erlaubt.",
 "Strände: Wir haben keine eigene Strand-Regel gefunden – die Abstandsregeln gelten auch dort. Am offenen Sandstrand nahe der Wasserlinie ist der Abstand zu Dünen und Häusern am leichtesten einzuhalten. Dünenbewuchs wie Strandhafer oder Heide kann als brennbare Vegetation gelten – also Abstand zu den Dünen halten.",
 "Kommune: Gemeinden dürfen strengere Abstände oder Verbote erlassen (z. B. bei Trockenheit). Für Frederikshavn Kommune haben wir kein Sonderverbot für 2026/27 gefunden – kurz vorher auf frederikshavn.dk prüfen (unbestätigt).",
 "Mietvertrag lesen: Viele Ferienhaus-Vermieter verbieten Feuerwerk auf dem Grundstück. Müll am 1.1. einsammeln.",
]

FW_SAFETY = ["Immer Schutzbrillen tragen – auch die Zuschauer.", "Angezündetes Feuerwerk nie in der Hand halten.",
             "Blindgänger nicht neu anzünden; mit Wasser übergießen.", "Batterien auf festem, ebenem Untergrund aufstellen.",
             "Bei starkem Wind (über 5 m/s ist hier normal!) Abstände großzügig wählen oder verzichten.", "Feuerwerk trocken und für Kinder unerreichbar lagern."]

WEATHER = [
 ("4 °C", "Ø Tageshöchstwert", "um den 31.12. in Skagen"),
 ("0–1 °C", "Ø Tiefstwert", "Frost möglich, Schnee selten"),
 ("≈ 30 km/h", "Ø Wind (≈ 8 m/s)", "Böen deutlich stärker"),
 ("38 %", "Chance auf nassen Tag", "meist Regen, selten Schnee"),
 ("09:01 / 15:40", "Sonnenauf- / -untergang", "≈ 6 h 40 min Tageslicht"),
 ("≈ 5 °C", "Wassertemperatur", "Neujahrsbad nur kurz!"),
]

WEATHER_TEXT = [
 "Der Jahreswechsel an der Spitze Dänemarks ist mild, aber windig und grau: Im Landesschnitt fallen im Dezember rund 71 mm und im Januar 65 mm Niederschlag (DMI-Normalwerte 1991–2020), im Dezember gibt es nur etwa 43 Sonnenstunden.",
 "Skagen gehört zu den windigsten Orten Dänemarks. Nebel, Sprühregen und Sturm wechseln sich mit klaren, kalten Tagen ab – an solchen Tagen ist das berühmte Skagen-Licht am schönsten.",
 "Packliste: winddichte Jacke, Mütze & Handschuhe, Gummistiefel, Stirnlampe (ab 15:45 Uhr ist es dunkel), Thermoskanne, Schutzbrillen für Silvester.",
]

SOURCES = [
 ("Feuerwerk – Regeln, Abstände", "borger.dk/kultur-og-fritid/fyrvaerkeri"),
 ("Feuerwerk – Verkauf 15.–31.12., 5 kg NEM", "erhvervsstyrelsen.dk/vejledning-salg-fjernsalg-og-opbevaring-af-fyrvaerkeri"),
 ("Feuerwerk – nur 31.12./1.1.", "retsinformation.dk (LBK nr. 23 af 08/01/2026)"),
 ("Feuerwerk – Wind über 5 m/s", "kk.dk – Hvor og hvornår må du bruge fyrværkeri"),
 ("Feuerwerk-Händler", "thansen.dk/fyrvaerkeri · afac.dk · royalfireworks.dk"),
 ("Ladenschluss Jul/Neujahr", "danskerhverv.dk (Lukkedage til jul og nytår, 2025) · norden.org"),
 ("Lukkeloven-Änderung 1.1.2027", "danskerhverv.dk (Nov. 2026)"),
 ("Feiertags-Öffnungszeiten Nordjylland", "enjoynordjylland.com/jul/julens-aabningstider-i-nordjylland"),
 ("Restaurants, Ausflugsziele", "visitdenmark.com · enjoynordjylland.com · toppenafdanmark.dk"),
 ("Bewertungen", "Google/Tripadvisor via wanderlog.com, restaurantguru.com"),
 ("Schwimmbad Frederikshavn – Preise", "svommehal.frederikshavn.dk"),
 ("Kystmuseet – Zeiten & Preise", "kystmuseet.dk"),
 ("Supermärkte – Adressen/Zeiten", "etilbudsavis.dk"),
 ("Wetter", "weatherspark.com (Skagen) · dmi.dk (Monats- und Klimanormalwerte)"),
]
