# -*- coding: utf-8 -*-
import json
import data, art, content as T
from common import maps_url, web_url, qr_svg, mapsvg
import photos as PH, os
from PIL import Image
os.makedirs('site/img', exist_ok=True)
def wimg(k):
    out = f'site/img/{k}.jpg'
    if not os.path.exists(out):
        im = Image.open(f'{PH.IMG}/{k}.jpg'); im.thumbnail((1100, 1100)); im.save(out, quality=74)
    return f'img/{k}.jpg'


def phot(i):
    p = PH.photo(i)
    if not p: return {}
    k, cap = p
    return dict(photo=wimg(k), cap=cap + " · " + PH.credit_short(k))

def item(x, kind):
    km, mins = data.dist(x["lat"], x["lon"])
    return dict(id=x["id"], kind=kind, name=x["name"], town=x.get("town", ""), addr=x["addr"], phone=x.get("phone", ""),
                web=web_url(x.get("web", "")), webl=(x.get("web", "") or "").split("/")[0], hours=x.get("hours", x.get("note", "")),
                status=x.get("status", "uc"), price=x.get("price", ""), rating=x.get("rating", ""), g12=x.get("g12", ""),
                tip=x.get("tip", x.get("note", "")), img=x.get("img", "fireworks"), tags=x.get("tags", []), km=km, min=mins,
                maps=maps_url(x), qr=qr_svg(maps_url(x)), **phot(x['id']))

items = [item(x, "essen") for x in data.RESTAURANTS] + [item(x, "fruehstueck") for x in data.BREAKFAST] + \
        [item(x, "einkauf") for x in data.SHOPS] + [item(x, "ausflug") for x in data.SIGHTS] + \
        [item(dict(x, status="uc", town=x["addr"].split(", ")[-1][5:], img="fireworks", tags=["Feuerwerk"]), "fw") for x in data.FIREWORKS_SHOPS]

ill = {k: f() for k, f in art.ILL.items()}
pts = [dict(id=x["id"], lat=x["lat"], lon=x["lon"], name=x["name"],
            col={"essen": "#b8432f", "fruehstueck": "#b8432f", "einkauf": "#2f6f7a", "ausflug": "#3f7f4f", "fw": "#8a5cc2"}[k])
       for k, L in (("essen", data.RESTAURANTS), ("fruehstueck", data.BREAKFAST), ("einkauf", data.SHOPS), ("ausflug", data.SIGHTS), ("fw", data.FIREWORKS_SHOPS)) for x in L]
radmap = mapsvg(pts, interactive=True)

STOPMAP = {"Grenen": "grenen", "Skagens Museum": "skagensmuseum", "Skagen Fiskerestaurant": "skagenfisk", "Den Tilsandede Kirke": "kirke",
           "Råbjerg Mile": "raabjerg", "Aalbæk Badehotel": "aalbaek", "Jerup Strand": "jerupstrand", "Frederikshavn Svømmehal": "svommehal",
           "Restaurant Empire": "empire", "Terminalen1": "terminalen", "Palads Teatret": "palads", "Bangsbo Dyrehave": "dyrehave",
           "Restaurant Møllehuset": "mollehuset", "Palmestranden": "palme", "Penna’s Restaurant": "pennas", "Strand Jerup": "jerupstrand"}
import maps_extra as MX
def _route(t):
    ids = MX.trip_ids(t, STOPMAP)
    return MX.route_url(ids) if len(ids) >= 2 else ""
trips = [dict(title=t["title"], when=t["when"], route=_route(t), stops=[dict(t=a, n=b, d=c, id=STOPMAP.get(b, "")) for a, b, c in t["stops"]]) for t in data.DAYTRIPS]

extra = {}
for k in ("cover", "grenen2", "skagenhavn", "skagen26", "raabjerg", "kirke"):
    if PH.ok(k): extra[k] = dict(src=wimg(k), cred=PH.credit_short(k))
_all = [x["id"] for x in data.RESTAURANTS + data.BREAKFAST + data.SHOPS + data.SIGHTS]
creds = [dict(PH.credit(k)) for k in PH.used_keys(_all)]
D = dict(items=items, ph=extra, creds=creds, ill=ill, trips=trips, hol=T.HOLIDAYS, shoprules=T.SHOP_RULES, fwkey=T.FW_KEY, fwdist=T.FW_DIST,
         fwhol=T.FW_HOLIDAY, fwsafe=T.FW_SAFETY, weather=T.WEATHER, wtext=T.WEATHER_TEXT, sources=T.SOURCES)
js = json.dumps(D, ensure_ascii=False).replace("</", "<\\/")

tpl = open("web_template.html", encoding="utf-8").read()
out = tpl.replace("/*__DATA__*/", js).replace("<!--__MAP__-->", radmap).replace("<!--__FWART__-->", art.fireworks())
open("site/index.html", "w", encoding="utf-8").write(out)
print(len(out) // 1024, "KB")
