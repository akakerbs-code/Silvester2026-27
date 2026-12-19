# -*- coding: utf-8 -*-
"""Fotos von Wikimedia Commons: Zuordnung, Bildnachweise."""
import json, os, re, html
IMG = "/home/claude/photos_dl/img"
META = json.load(open("/home/claude/photos_dl/meta.json"))

def ok(k):
    p = f"{IMG}/{k}.jpg"
    return os.path.exists(p) and os.path.getsize(p) > 1000

def first(*keys):
    for k in keys:
        if ok(k):
            return k
    return None

# id -> (Foto-Kandidaten, Bildunterschrift)
MAP = {
 "skagenfisk": (("skagenhavn",), "Die roten Packhäuser am Hafen von Skagen"),
 "pakhuset": (("skagenhavn2", "skagenhavn"), "Hafen von Skagen"),
 "havnensfiskehus": (("skagenhavn2", "skagenhavn"), "Hafen von Skagen"),
 "ruths": (("ruths",), "Ruths Hotel in Gl. Skagen"),
 "holger": (("skagen26",), "Skagen"),
 "mimis": (("strandby",), "Hafen von Strandby"),
 "havmaagen": (("strandby",), "Hafen von Strandby"),
 "brugsenstrandby": (("strandby",), "Hafen von Strandby"),
 "pennas": (("palme2",), "Palmestranden nahe Penna’s (Sommeraufnahme)"),
 "nerd": (("pikker",), "Blick über Frederikshavn und den Hafen"),
 "fiskebaren": (("fhvn",), "Danmarksgade, Fußgängerzone Frederikshavn"),
 "saeson": (("fhvn",), "Danmarksgade, Fußgängerzone Frederikshavn"),
 "empire": (("fhvn_n1",), "Frederikshavn am Abend"),
 "bones": (("fhvn_n2",), "Frederikshavn am Abend"),
 "frida": (("fhvn_n2",), "Frederikshavn am Abend"),
 "mollehuset": (("pikker2",), "Bangsbo-Gebiet am Pikkerbakken"),
 "aalbaek": (("aalbaek", "aalbaekbugt"), "Ålbæk"),
 "sparaalbaek": (("aalbaek", "aalbaekbugt"), "Ålbæk"),
 "skagenbageri": (("skagen26",), "Skagen"),
 "krages": (("skagen26",), "Skagen"),
 "lidlskagen": (("skagen26",), "Skagen"),
 "nettoskagen": (("skagen26",), "Skagen"),
 "raabjerg": (("raabjerg",), "Råbjerg Mile"),
 "grenen": (("grenen",), "Grenen – Skagerrak trifft Kattegat"),
 "kirke": (("kirke",), "Den Tilsandede Kirke"),
 "palme": (("palme",), "Palmestranden im Sommer – im Winter ohne Palmen"),
 "jerupstrand": (("bratten",), "Bratten Strand bei Jerup"),
 "skagensmuseum": (("skagensmuseum",), "Skagens Museum"),
 "kystskagen": (("kystskagen",), "Kystmuseet Skagen"),
 "dyrehave": (("pikker",), "Blick vom Pikkerbakken im Bangsbo-Gebiet"),
 "kystbangsbo": (("bangsbomus",), "Ausstellung im Bangsbo Museum"),
 "odde": (("odde",), "Skagen Odde Naturcenter"),
 "cl-krs": (("nor_superspeed",), "Color Line SuperSpeed 1 im Hafen von Hirtshals"),
 "cl-lar": (("nor_superspeed",), "Color Line SuperSpeed im Hafen von Hirtshals"),
 "kunstsilo": (("nor_kunstsilo",), "Kunstsilo in Kristiansand (Sommeraufnahme)"),
 "posebyen": (("nor_posebyen",), "Holzhäuser in Posebyen, Kristiansand (Sommeraufnahme)"),
 "christiansholm": (("nor_christiansholm",), "Christiansholm festning (Sommeraufnahme)"),
}

def photo(id_):
    if id_ not in MAP:
        return None
    keys, cap = MAP[id_]
    k = first(*keys)
    return (k, cap) if k else None

def strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()

def credit(k):
    m = META[k]
    return dict(title=m["title"][5:], artist=strip(m["artist"]) or "unbekannt", lic=m["lic"], url=m["page"])

def credit_short(k):
    c = credit(k)
    a = re.sub(r"@Wikimedia Commons|\(mail\)|, Germany \(User:.*|from Denmark|from Bremen, Germany", "", c["artist"]).strip(" ,")[:40]
    return f"Foto: {a} · {c['lic']} · Wikimedia Commons"

def used_keys(ids):
    out = []
    for i in ids:
        p = photo(i)
        if p and p[0] not in out:
            out.append(p[0])
    for extra in ("cover", "grenen2", "skagenhavn", "raabjerg", "kirke", "skagen26"):
        if ok(extra) and extra not in out:
            out.append(extra)
    return out
