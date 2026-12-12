import json, sys, time, urllib.parse, urllib.request
UA = "JerupGuide/1.0 (private family travel guide; contact via claude.ai)"
def api(params):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    for k in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            return json.load(urllib.request.urlopen(req, timeout=15))
        except Exception as e:
            time.sleep(2)
    return {}
Q = json.load(open(sys.argv[1]))
out = {}
for key, queries in Q.items():
    cands = []
    for q in queries:
        d = api(dict(action="query", format="json", generator="search", gsrsearch=q + " filetype:bitmap", gsrnamespace=6, gsrlimit=10,
                     prop="imageinfo", iiprop="url|extmetadata|size|mime", iiurlwidth=1200))
        pages = sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99))
        for p in pages:
            ii = (p.get("imageinfo") or [{}])[0]
            if ii.get("mime") != "image/jpeg" or ii.get("width", 0) < 900: continue
            m = ii.get("extmetadata", {})
            cands.append(dict(title=p["title"], thumb=ii.get("thumburl"), page=ii.get("descriptionurl"), w=ii["width"], h=ii["height"],
                              lic=m.get("LicenseShortName", {}).get("value", ""), artist=m.get("Artist", {}).get("value", ""),
                              desc=m.get("ImageDescription", {}).get("value", "")[:200]))
        time.sleep(0.3)
        if len(cands) >= 6: break
    out[key] = cands[:6]
    print(key, len(out[key]), file=sys.stderr)
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
