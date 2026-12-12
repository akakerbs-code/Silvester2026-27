import json, sys, time, urllib.request, os
UA = "JerupGuide/1.0 (private family travel guide; contact via claude.ai)"
A = json.load(open('/home/claude/photos_dl/all.json'))
P = {"raabjerg":("raabjerg",1),"raabjerg2":("raabjerg",5),"grenen":("grenen",4),"grenen2":("grenen",0),"kirke":("kirke",2),"kirke2":("kirke",4),
"palme":("palme",3),"palme2":("palme",2),"bratten":("jerupstrand",0),"skagensmuseum":("skagensmuseum",2),"kystskagen":("kystskagen",0),"kystboat":("kystskagen",1),
"pikker":("bangsbo",0),"pikker2":("bangsbo",2),"bangsbomus":("kystbangsbo",0),"bangsbomus2":("dyrehave",4),"odde":("odde",1),"skagenhavn":("skagenhavn",1),"skagenhavn2":("skagenhavn",4),
"ruths":("ruths",0),"strandby":("strandby",0),"fhvn":("frederikshavn",0),"fhvn_n1":("frederikshavn",1),"fhvn_n2":("frederikshavn",2),
"aalbaek":("aalbaek",0),"aalbaekbugt":("aalbaek",3),"skagenby":("skagenby",0),"skagen26":("skagenby",5),"cover":("cover",0),"storm":("weather",1),"gammelskagen":("skagenby",2)}
os.makedirs('/home/claude/photos_dl/img', exist_ok=True)
meta = {}
for k,(c,i) in P.items():
    x = A[c][i]
    fn = f'/home/claude/photos_dl/img/{k}.jpg'
    for t in range(3):
        try:
            req = urllib.request.Request(x['thumb'], headers={"User-Agent": UA})
            open(fn,'wb').write(urllib.request.urlopen(req, timeout=30).read()); break
        except Exception as e:
            time.sleep(2)
    meta[k] = x
    time.sleep(0.3)
json.dump(meta, open('/home/claude/photos_dl/meta.json','w'), ensure_ascii=False, indent=1)
