# -*- coding: utf-8 -*-
import base64, html, io, urllib.parse
import segno
import data, art

NATURE = {"raabjerg", "grenen", "kirke", "jerupstrand", "palme", "dyrehave", "posebyen", "bokeskogen", "stavern", "larvik", "fiskebrygga"}

def esc(s):
    return html.escape(s or "", quote=True)

def maps_url(x):
    if x["id"] in NATURE:
        q = f'{x["lat"]:.5f},{x["lon"]:.5f}'
    else:
        q = f'{x["name"].split(" (")[0].split(" –")[0]}, {x["addr"].split(" (")[0].split(" –")[0]}'
    return "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(q)

def web_url(w):
    if not w:
        return ""
    return w if w.startswith("http") else "https://" + (w if w.startswith("www.") or w.count(".") > 1 or "/" in w else "www." + w)

def qr_svg(url, dark="#17323a"):
    q = segno.make(url, error="m")
    buf = io.BytesIO()
    q.save(buf, kind="svg", scale=4, border=1, dark=dark, light="#ffffff", xmldecl=False, svgns=True, nl=False, omitsize=True)
    s = buf.getvalue().decode()
    return s.replace("<svg ", '<svg class="qr" ', 1)

def font_face():
    out = []
    base = "node_modules/@fontsource/"
    for fam, f, w in [("Familjen Grotesk", "familjen-grotesk/files/familjen-grotesk-latin-500-normal.woff2", 500),
                      ("Familjen Grotesk", "familjen-grotesk/files/familjen-grotesk-latin-600-normal.woff2", 600),
                      ("Familjen Grotesk", "familjen-grotesk/files/familjen-grotesk-latin-700-normal.woff2", 700),
                      ("Inter", "inter/files/inter-latin-400-normal.woff2", 400),
                      ("Inter", "inter/files/inter-latin-500-normal.woff2", 500),
                      ("Inter", "inter/files/inter-latin-600-normal.woff2", 600),
                      ("Inter", "inter/files/inter-latin-700-normal.woff2", 700)]:
        b = base64.b64encode(open(base + f, "rb").read()).decode()
        out.append(f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2')}}")
    return "\n".join(out)

STATUS = {"ok": ("bestätigt", "st-ok"), "uc": ("Zeiten unbestätigt", "st-uc"), "closed": ("saisonal geschlossen", "st-cl")}

def mapsvg(points, w=520, h=520, interactive=False):
    """Radius-Karte: Jerup in der Mitte, 30-km-Kreis, Orte als Punkte."""
    import math
    cx, cy = w / 2, h / 2
    R = w * 0.44  # 30 km
    lat0, lon0 = data.JERUP
    def xy(lat, lon):
        dx = (lon - lon0) * 111.32 * math.cos(math.radians(lat0))
        dy = (lat - lat0) * 110.57
        return cx + dx / 30 * R, cy - dy / 30 * R
    # grobe Küstenlinie Vendsyssel (Näherung, nur zur Orientierung)
    coast = [(57.745, 10.640), (57.735, 10.600), (57.718, 10.585), (57.69, 10.53), (57.64, 10.47), (57.60, 10.43), (57.555, 10.43),
             (57.52, 10.445), (57.49, 10.505), (57.46, 10.54), (57.44, 10.545), (57.40, 10.53), (57.36, 10.52), (57.33, 10.52), (57.30, 10.51)]
    west = [(57.745, 10.640), (57.735, 10.59), (57.71, 10.50), (57.67, 10.38), (57.63, 10.28), (57.60, 10.15), (57.58, 10.05)]
    land = [xy(a, b) for a, b in coast] + [(0, h), (0, 0)]
    landw = [xy(a, b) for a, b in west]
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in [xy(*coast[0])] + landw + [(0, landw[-1][1]), (0, h), (xy(*coast[-1])[0], h)] + [xy(a, b) for a, b in reversed(coast)])
    s = [f'<svg class="radmap" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">',
         f'<rect width="{w}" height="{h}" fill="#cfe3e6"/>',
         f'<polygon points="{poly}" fill="#efe6d2" stroke="#b9a98a" stroke-width="1.5"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#1d4e5a" stroke-width="2" stroke-dasharray="6 6"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{R/3}" fill="none" stroke="#1d4e5a" stroke-width="1" stroke-dasharray="3 5" opacity=".5"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{2*R/3}" fill="none" stroke="#1d4e5a" stroke-width="1" stroke-dasharray="3 5" opacity=".5"/>',
         f'<text x="{cx+R/3+4:.0f}" y="{cy-4:.0f}" font-size="11" fill="#1d4e5a">10 km</text><text x="{cx+2*R/3+4:.0f}" y="{cy-4:.0f}" font-size="11" fill="#1d4e5a">20 km</text><text x="{cx+R-34:.0f}" y="{cy-R+40:.0f}" font-size="12" font-weight="600" fill="#1d4e5a">30 km</text>',
         f'<text x="{w-90}" y="{h*0.62:.0f}" font-size="13" fill="#2f6f7a" font-style="italic">Kattegat</text><text x="30" y="{h*0.12:.0f}" font-size="13" fill="#2f6f7a" font-style="italic">Skagerrak</text>']
    towns = [("Skagen", 57.7225, 10.585), ("Ålbæk", 57.5934, 10.4127), ("Strandby", 57.4925, 10.4978), ("Frederikshavn", 57.4407, 10.5366), ("Sæby", 57.3316, 10.5225)]
    for n, a, b in towns:
        x, y = xy(a, b)
        s.append(f'<text x="{x-8:.0f}" y="{y+4:.0f}" font-size="13" font-weight="600" fill="#17323a" text-anchor="end">{n}</text>')
    for p in points:
        x, y = xy(p["lat"], p["lon"])
        col = p.get("col", "#b8432f")
        attr = f' data-id="{p["id"]}" tabindex="0" role="button" aria-label="{esc(p["name"])}"' if interactive else ""
        s.append(f'<g class="pt"{attr}><circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{col}" opacity=".18" class="pulse"/><circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{col}" stroke="#fff" stroke-width="1.5"/>'
                 + (f'<text x="{x+9:.0f}" y="{y+4:.0f}" font-size="10.5" fill="#17323a">{esc(p.get("label",""))}</text>' if p.get("label") else "") + '</g>')
    s.append(f'<g><circle cx="{cx}" cy="{cy}" r="9" fill="#f0b429" stroke="#17323a" stroke-width="2"/><text x="{cx+14}" y="{cy+5}" font-size="15" font-weight="700" fill="#17323a">Jerup</text></g>')
    s.append('</svg>')
    return "".join(s)
