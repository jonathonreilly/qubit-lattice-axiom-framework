import re,sys
pat=re.compile(r'(\\beta|β|\\\|\\beta\\\||beta)[^$\n]{0,25}?(\\leq?|≤|<=|<|\\leqslant)\s*\\?(?:frac|tfrac|dfrac)?\{?\s*([0-9]+(?:\.[0-9]+)?(?:\s*/\s*[0-9]+)?|\{?[0-9]+\}?\{[0-9]+\})')
for f in sys.argv[1:]:
    try: L=open(f,encoding='utf-8',errors='replace').read().split('\n')
    except Exception as e: print(f,e); continue
    out={}
    for i,l in enumerate(L,1):
        for m in pat.finditer(l):
            k=m.group(0).replace(' ','')
            out.setdefault(k,[]).append(i)
    print('=====',f)
    for k,v in sorted(out.items(), key=lambda kv: kv[1][0]):
        print('  ',k[:70],'|',len(v),'|',v[:8])
