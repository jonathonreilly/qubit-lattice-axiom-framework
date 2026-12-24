import re,sys
p='work/attack2/h8/review-snapshot.md'
L=open(p,encoding='utf-8').read().split('\n')
lo,hi=2441,2587
hits={n:[] for n in range(lo,hi+1)}
# match ranges "2441 to 2587", "2546-2551", "2443 to 2445", pairs "2500/2501", singles, suffix letters 2570a etc
rng=re.compile(r'(?<![\d.])(2[45]\d\d)(?:[a-e])?\s*(?:-|–|to|through)\s*(2[45]\d\d)(?!\d)')
sng=re.compile(r'(?<![\d.])(2[45]\d\d)([a-e]?)(?!\d)')
for i,l in enumerate(L,1):
    # which section
    spans=[]
    for m in rng.finditer(l):
        a,b=int(m.group(1)),int(m.group(2))
        if a<b and b-a<200:
            kind='RANGE' if b-a>60 else 'range'
            for n in range(max(a,lo),min(b,hi)+1):
                hits[n].append((i,kind,m.group(0)))
            spans.append(m.span())
    for m in sng.finditer(l):
        if any(s<=m.start()<e for s,e in spans): continue
        n=int(m.group(1))
        if lo<=n<=hi:
            hits[n].append((i,'single',m.group(0)))
def sec(i):
    s=''
    for k in range(i,0,-1):
        if L[k-1].startswith('#'):
            return L[k-1].lstrip('# ')[:28]
    return s
for n in range(lo,hi+1):
    hs=[h for h in hits[n] if h[1]!='RANGE']
    print(n, len(hs), '; '.join('%d[%s]%s'%(h[0],h[1][0],'') for h in hs) if hs else 'NONE except overall range')
