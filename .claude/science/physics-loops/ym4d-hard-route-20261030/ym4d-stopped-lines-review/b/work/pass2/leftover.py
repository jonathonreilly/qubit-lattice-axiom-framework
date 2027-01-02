# list the unread parts of notes, with sizes; writes L1..Ln lists
import glob,io,os,re
R="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/"
rows={}
for f in sorted(glob.glob(R+"work/pass2/R*.list")):
    if "R10b" in f: continue
    for l in io.open(f,encoding="utf-8"):
        p=[x.strip() for x in l.rstrip("\n").split(" | ")]
        if len(p)>=5 and re.match(r"^\d{4}$",p[0]): rows.setdefault(p[0],[]).append((os.path.basename(f)[:-5],p[1],p[2],int(p[3]),int(p[4])))
# read ranges already covered (row -> list of (a,b)); "ALL" = whole
read={
 "2280":[(1,60)], 
 "1957":[(1,281),(861,1023)],"1958":[(100,172)],"1960":[(95,160)],"1964":[(230,357)],"1965":[(61,103)],"1966":[(120,187)],
 "1926":[(1,120)],"1933":None,"1977":[(60,112)],"1976":None,"1987":[(90,174)],"2006":[(1,192)],
 "1980":[(1,103),(142,287)],"1978":[(405,490),(676,797)],
 "1988":[(1,72)],"1993":[(1,131)],"1996":None,"1999":[(1,34),(181,301)],"1998":[(60,107)],"2000":[(89,154)],
 "2036":[(1,139)],"2041":[(1,82)],"2038":[(1,346)],"2042":[(1,252)],"2007":[(56,163)],"2009":[(473,640)],
 "2002":[],"2003":[],"2004":[],"2008":[],"2010":[],"2012":[],"2013":[],"2014":[],"2034":[],
 "2135":[(1,138)],"2138":[(1,91)],"2139":[(1,107)],"2136":None,"2132":[],"2134":[],"2146":[],"2151":[],"2148":[],"2149":[],
 "2105":[(1,137)],"2106":[(1,76)],"2113":None,"2121":[(45,77)],"2126":[(150,206)],"2107":[(30,57)],
 "2108":[],"2109":[],"2111":[],"2112":[],"2115":[],"2116":[],"2117":[],"2118":[],"2119":[],"2120":[],"2122":[],
 "2160":[(1,207)],"2157":[(1,137)],"2165":[(180,221)],"2167":[(55,89)],"2169":[(236,266)],"2172":[(225,264)],"2158":[],"2162":[],"2164":[],
 "2175":[(236,274)],"2159":[],"2166":[],"2171":[],"2173":[],"2174":[],
 "2386":None,"2387":None,"2404":None,"2406":[],"2407":[],"2412":[],"2413":[],"2414":[],"2415":[],"2416":[],
}
tot=0
for r in sorted(read):
    for (b,name,fn,nl,nc) in rows.get(r,[("??","?","?",0,0)]):
        p=R+"record/"+fn
        if not os.path.exists(p): print(r,"NO FILE",fn); continue
        L=io.open(p,encoding="utf-8",errors="replace").read().split("\n")
        n=len(L); cov=[False]*(n+1)
        rr=read[r]
        if rr is None: rr=[(n//2,n)]
        for a,bb in rr:
            for i in range(a,min(bb,n)+1): cov[i]=True
        un=[i for i in range(1,n+1) if not cov[i]]
        ch=sum(len(L[i-1]) for i in un)
        # ranges
        seg=[];s=None
        for i in range(1,n+2):
            u=i<=n and not cov[i]
            if u and s is None: s=i
            if not u and s is not None: seg.append((s,i-1)); s=None
        tot+=ch
        print(r,b,name,fn,n,"unread",seg,ch)
print("total unread chars",tot)
