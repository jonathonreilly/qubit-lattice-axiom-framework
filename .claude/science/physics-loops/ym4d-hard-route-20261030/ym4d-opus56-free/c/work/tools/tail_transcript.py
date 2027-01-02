import json,sys
path=sys.argv[1]; n=int(sys.argv[2])
rows=[]
with open(path,encoding='utf-8') as f:
    for line in f:
        try: rows.append(json.loads(line))
        except Exception: pass
out=[]
for r in rows[-n:]:
    t=r.get('type'); m=r.get('message') or {}
    c=m.get('content')
    ts=r.get('timestamp','')
    if isinstance(c,str):
        out.append(f"[{ts}] {t}: {c[:1500]}")
    elif isinstance(c,list):
        for b in c:
            k=b.get('type')
            if k=='text': out.append(f"[{ts}] {t} text: {b['text'][:2500]}")
            elif k=='tool_use': out.append(f"[{ts}] {t} tool_use {b.get('name')}: {json.dumps(b.get('input'))[:1800]}")
            elif k=='tool_result':
                cc=b.get('content')
                if isinstance(cc,list): cc=' '.join(x.get('text','') for x in cc if isinstance(x,dict))
                out.append(f"[{ts}] {t} result: {str(cc)[:900]}")
            elif k=='thinking': out.append(f"[{ts}] {t} thinking: {b.get('thinking','')[:3000]}")
print('\n'.join(out))
