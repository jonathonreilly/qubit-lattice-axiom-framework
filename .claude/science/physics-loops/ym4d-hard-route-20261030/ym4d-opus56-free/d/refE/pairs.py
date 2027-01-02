import math, itertools
def mul(a,b): return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
def cj(a): return (a[0],-a[1],-a[2],-a[3])
def key(a): return tuple(int(round(x*1e6)) for x in a)
def gen(gs):
    el={key((1,0,0,0)):(1.0,0.0,0.0,0.0)}; fr=list(el.values())
    while fr:
        nw=[]
        for a in fr:
            for g in gs:
                b=mul(a,g); k=key(b)
                if k not in el: el[k]=b; nw.append(b)
        fr=nw
    return el
ph=(1+math.sqrt(5))/2
G={'Q8':gen([(0,1,0,0),(0,0,1,0)]),'2T':gen([(0,1,0,0),(.5,.5,.5,.5)]),'2O':gen([(.5,.5,.5,.5),(1/math.sqrt(2),1/math.sqrt(2),0,0)]),'2I':gen([(.5,.5,.5,.5),(ph/2,1/(2*ph),.5,0)])}
for name,el in G.items():
    E=list(el.values()); im=[a for a in E if abs(a[0])<1e-9]
    pairs=[(a,b) for a in im for b in im if abs(sum(x*y for x,y in zip(a,b)))<1e-9]
    seen=set(); cl=0; st=set()
    for a,b in pairs:
        k=(key(a),key(b))
        if k in seen: continue
        cl+=1; orb=set()
        for g in E: orb.add((key(mul(mul(g,a),cj(g))),key(mul(mul(g,b),cj(g)))))
        seen|=orb; st.add(len(E)//len(orb))
        # is the class of (b,a) the same?
    print(name,'order',len(E),'trace-zero',len(im),'anticommuting pairs',len(pairs),'classes',cl,'stabiliser sizes',st)
