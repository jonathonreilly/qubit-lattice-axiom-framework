import os,re,sys
# scan all files in record, _astra-thread for two-letter section labels GE..NI used as equation tags or headings
import itertools,string
def labs():
    out=[]
    for a in string.ascii_uppercase:
        for b in string.ascii_uppercase:
            out.append(a+b)
    return out
L=labs()
lo=L.index('GE'); hi=L.index('NI')
S=set(L[lo:hi+1])
pat=re.compile(rb'\(([G-N][A-Z])\.(\d+[a-z]?)\)')
pat2=re.compile(rb'(?m)^#+\s+([G-N][A-Z])\.(?:\d+\.?)?\s+(.{0,120})')
res={}
for root in ['record','_astra-thread','_releases','work/outside']:
    for d,ds,fs in os.walk(root):
        for f in fs:
            p=os.path.join(d,f)
            try: b=open(p,'rb').read()
            except Exception as e: print('ERR',p,e); continue
            c={}
            for m in pat.finditer(b):
                l=m.group(1).decode()
                if l in S: c[l]=c.get(l,0)+1
            h=[(m.group(1).decode(),m.group(2)[:100]) for m in pat2.finditer(b) if m.group(1).decode() in S]
            if c or h: res[p]=(c,h)
for p,(c,h) in sorted(res.items(), key=lambda t:-sum(t[1][0].values())):
    print(p, 'tags',sum(c.values()),dict(list(sorted(c.items()))[:60]),'heads',len(h),h[:5])
