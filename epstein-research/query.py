import sys, json, urllib.request, urllib.parse, time
BASE="https://epstein-data.com/api/corpus/"
def get(path, **params):
    url=BASE+path+("?"+urllib.parse.urlencode(params) if params else "")
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"research-script"}),timeout=90) as r:
                return json.load(r)
        except Exception as e:
            err=e; time.sleep(3)
    return {"error":str(err),"url":url}
if __name__=="__main__":
    cmd=sys.argv[1]; args=sys.argv[2:]
    if cmd=="count":
        for q in args: print(f"{q!r}: {get('count',q=q)}")
    elif cmd=="search":
        q=args[0]; lim=int(args[1]) if len(args)>1 else 10
        d=get("search",q=q,limit=lim)
        print("TOTAL:",d.get("total") or d.get("count") or d.get("total_results"), "| keys:",list(d.keys())[:8])
        for h in (d.get("results") or d.get("hits") or d.get("documents") or []):
            print("---",{k:(str(v)[:140]) for k,v in h.items() if k not in("text","snippet","text_content","full_text")})
            s=h.get("snippet") or h.get("text") or h.get("text_content") or ""; print("   >",str(s)[:500].replace("\n"," "))
    elif cmd=="emails":
        kw=dict(a.split("=",1) for a in args)
        d=get("emails",**kw); print("keys:",list(d.keys())[:8],"| total:",d.get("total") or d.get("count"))
        for h in (d.get("results") or d.get("emails") or [])[:int(kw.get("limit",20))]:
            print("---",{k:(str(v)[:120]) for k,v in h.items()})
    elif cmd=="doc":
        d=get("document",id=args[0]); print(json.dumps(d)[:int(args[1]) if len(args)>1 else 4000])
    elif cmd=="meta":
        for a in args: print(json.dumps(get("metadata",id=a))[:1500])
    elif cmd=="raw":
        print(json.dumps(get(args[0],**dict(a.split("=",1) for a in args[1:])))[:int(6000)])
