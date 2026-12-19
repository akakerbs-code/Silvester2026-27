# -*- coding: utf-8 -*-
import urllib.parse, html
import data
import norway as NO
from common import maps_url, web_url

ALL = {x["id"]: x for x in data.RESTAURANTS + data.BREAKFAST + data.SHOPS + data.SIGHTS + data.FIREWORKS_SHOPS}
J = data.JERUP

def route_url(ids):
    pts = [ALL[i] for i in ids if i in ALL]
    wp = "|".join(f'{p["lat"]:.5f},{p["lon"]:.5f}' for p in pts)
    q = dict(api="1", origin=f"{J[0]},{J[1]}", destination=f"{J[0]},{J[1]}", waypoints=wp, travelmode="driving")
    return "https://www.google.com/maps/dir/?" + urllib.parse.urlencode(q, safe="|,")

def trip_ids(t, stopmap):
    out = []
    for a, b, c in t["stops"]:
        i = stopmap.get(b)
        if i and i not in out:
            out.append(i)
    return out

def kml():
    cats = [("Restaurants", data.RESTAURANTS, "ff2f43b8"), ("Frühstück & Bäckereien", data.BREAKFAST, "ff2f8ad7"),
            ("Einkaufen", data.SHOPS, "ff7a6f2f"), ("Ausflüge & Aktivitäten", data.SIGHTS, "ff4f7f3f"),
            ("Feuerwerk-Verkauf", [dict(x, hours=x["note"], price="", tip="") for x in data.FIREWORKS_SHOPS], "ffc25c8a"),
            ("Norwegen-Ausflug & Fähren", [dict(f, name=f'{f["op"]} {f["route"]} (Terminal Hirtshals)', addr=f["terminal"], hours=f["valid"], price=f["price"], tip="", phone="")
                                          for f in NO.FERRIES[:2]] + NO.ITEMS, "ff2e2eb0")]
    e = lambda s: html.escape(s or "", quote=False)
    out = ['<?xml version="1.0" encoding="UTF-8"?><kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>Jerup Silvester 2026/27</name>',
           '<description>Alle Orte aus dem Urlaubsführer (Stand 19.12.2026). Öffnungszeiten teils unbestätigt – vorher prüfen.</description>']
    for n, (name, L, col) in enumerate(cats):
        out.append(f'<Style id="s{n}"><IconStyle><color>{col}</color></IconStyle></Style>')
    out.append(f'<Folder><name>Start</name><Placemark><name>Jerup</name><Point><coordinates>{J[1]},{J[0]},0</coordinates></Point></Placemark></Folder>')
    for n, (name, L, col) in enumerate(cats):
        out.append(f"<Folder><name>{e(name)}</name>")
        for x in L:
            km, mins = data.dist(x["lat"], x["lon"])
            far = f"ca. {km} km / {mins} Min. ab Jerup" if x["lat"] < 58 else "Norwegen – Anreise mit der Fähre ab Hirtshals"
            d = [x["addr"], far, "Zeiten: " + x.get("hours", "")]
            if x.get("price"): d.append("Preise: " + x["price"])
            if x.get("phone"): d.append("Tel.: " + x["phone"])
            if x.get("web"): d.append(web_url(x["web"]))
            if x.get("tip"): d.append(x["tip"])
            out.append(f'<Placemark><name>{e(x["name"])}</name><styleUrl>#s{n}</styleUrl><description>{e(chr(10).join(d))}</description>'
                       f'<Point><coordinates>{x["lon"]:.5f},{x["lat"]:.5f},0</coordinates></Point></Placemark>')
        out.append("</Folder>")
    out.append("</Document></kml>")
    return "".join(out)

if __name__ == "__main__":
    open("Jerup Silvester Orte.kml", "w", encoding="utf-8").write(kml())
    print("kml ok")
