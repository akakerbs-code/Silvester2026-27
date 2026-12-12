import json, time, urllib.request, io, os, urllib.parse
from PIL import Image
UA = "JerupGuide/1.0 (private family travel guide; contact via claude.ai)"
M = json.load(open('/home/claude/photos_dl/meta.json'))
for k, x in M.items():
    out = f'/home/claude/photos_dl/img/{k}.jpg'
    if os.path.exists(out) and os.path.getsize(out) > 1000: continue
    u = x['thumb'].split('?')[0].replace('https://thumb.wikimedia.org/', 'https://upload.wikimedia.org/')
    for t in range(4):
        try:
            data = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=40).read()
            im = Image.open(io.BytesIO(data)).convert('RGB'); im.thumbnail((1400, 1400)); im.save(out, quality=80)
            print(k, 'ok', flush=True); break
        except Exception as e:
            print(k, 'retry', str(e)[:40], flush=True); time.sleep(8 + 6*t)
    time.sleep(1.5)
