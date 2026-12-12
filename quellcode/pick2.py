import json, time, urllib.request, re, io
from PIL import Image
UA = "JerupGuide/1.0 (private family travel guide; contact via claude.ai)"
M = json.load(open('/home/claude/photos_dl/meta.json'))
for k, x in M.items():
    out = f'/home/claude/photos_dl/img/{k}.jpg'
    m = re.match(r'https://thumb\.wikimedia\.org/wikipedia/commons/thumb/(\w/\w\w/[^/]+)/', x['thumb'])
    url = 'https://upload.wikimedia.org/wikipedia/commons/' + m.group(1)
    for t in range(3):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read()
            im = Image.open(io.BytesIO(data)).convert('RGB'); im.thumbnail((1400, 1400)); im.save(out, quality=80, optimize=False)
            print(k, 'ok', flush=True); break
        except Exception as e:
            print(k, 'retry', e, flush=True); time.sleep(3)
    time.sleep(0.5)
