"""Run python3 -B scratch/times.py. Times in minutes; distinct comparisons in the report."""
from counts import *
def minutes(t):
    h,m=map(int,t.split(':'))
    return h*60+m
def reported(n):
    t=body(n)
    # Range in a run record, never queue to collection. Exclude multi-day window.
    m=re.search(r'\bRan (?:about )?(\d\d:\d\d)Z? *(?:-|to) *(?:about )?(\d\d:\d\d)Z',t,re.I)
    if m:return (minutes(m[2])-minutes(m[1]))%1440
    if n in [1918,1970,1978,1979,1980,1992,1995,2019,2046,2047,2339]:
        m=re.search(r'(\d\d:\d\d)Z-(\d\d:\d\d)Z',t)
        return (minutes(m[2])-minutes(m[1]))%1440
    if n==1764:return # discarded first try, not whole
    if n in [1657,1674,1845,1849,1872,1896,2169,2354,2439]:
        pat=r'(?:Done|Ended)[^|]{0,112}?(?<![\d.])(\d+(?:\.\d+)?) h\b(?: (\d+) min)?'
        m=re.search(pat,t)
        return int(60*float(m[1]))+int(m[2] or 0)
    if n in [2330,2343,2344,2347,2350,2351,2440,2451,1840,2121,1660]:
        return {2330:53,2343:10,2344:47,2347:13,2350:58,2351:22,2440:15,2451:4,1840:12,2121:110,1660:8}[n]
    m=re.search(r'(?:\b[Dd]one|\bDONE|\b[Ee]nded|\b[Rr]eturned|\bran\b)[^|;]{0,100}?(?<![.\d])(\d+) min(?:utes)?\b',t)
    if m:return int(m[1])
    m=re.search(r'\((?:about )?(\d+) min(?:utes)?[, )]',t)
    if m:return int(m[1])
exp={n:reported(n) for n in W if reported(n) is not None}
extras=[1918,1970,1978,1979,1980,1992,1995,2019,2046,2047,2339,2330,2343,2344,2347,2350,2351,2440,2451,1840,2121]
rep={n:t for n,t in exp.items() if n not in extras}
rep[1764]=3 # first try, ONLY for reconstruction of R168
def ceilings(n):
    t=body(n)
    if n==2031:return 90
    if n in [2350,2354,2356]:return {2350:720,2354:480,2356:180}[n]
    m=re.search(r'\b(\d+)-hour ceiling',t[:600])
    if not m:m=re.search(r'[,;] (\d+) h\b',t[:400])
    if m:return 60*int(m[1])
B={n:ceilings(n) for n in W if ceilings(n)}
def out():
    if (tmp/'win.json').exists():
        z=compare()
        print('reconstruction mismatches',[(n,rep.get(n),z[n].get('mins2',z[n].get('mins'))) for n in W if rep.get(n)!=(z[n].get('mins2',z[n].get('mins')) if 'mins' in z[n] or n in [1657,1845,1849,1896,2354,2439] else None)])
    print('budgets',len(B))
    for k in keys:
        q=[v/60 for n,v in B.items() if category(n)==k]
        if q: print(k,len(q),median(q),Counter(q))
    for label,d in [('reconstruction',rep),('expanded',exp)]:
        print(label,stats(d.values()),'at least 120 min',sorted((n,v) for n,v in d.items() if v>=120))
        for k in keys:
            a=[v for n,v in d.items() if category(n)==k]
            if a:print(k,stats(a),'extrap',round(mean(a)*sum(category(n)==k for n in W)/60,3))
        for group in [W,[n for n in W if category(n)=='attack']]:
            pair={n:d[n]/B[n] for n in group if n in d and n in B}
            print('pairs',len(pair),median(pair.values()),max(pair.values()),sum(p<.25 for p in pair.values()),[(k,round(v,4)) for k,v in pair.items() if v>=.25])
        print('missing by time',[(l,h,sum(l<=n<=h for n in d)) for l,h in [(1643,1756),(1757,2195),(2196,2452)]])
    if 'list' in sys.argv:
        for n in W:print(n,ln[n],date(n),ID[n],category(n),rep.get(n),exp.get(n),B.get(n))
if __name__=='__main__':out()
