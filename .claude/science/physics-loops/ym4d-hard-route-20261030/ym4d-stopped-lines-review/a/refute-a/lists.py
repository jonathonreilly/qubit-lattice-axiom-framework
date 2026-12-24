# read the case lists of SquareOrbitB, HexOrbits, OctOrbits, DecOrbitsA-G; rebuild every graph from its edge list; recompute symmetry class, orbit size,
# the ten statistics and the price F_c of (2007) with my own code; compare with the listed numbers.
import re,sys,itertools
from math import exp
D='../t4/lean/'
files=['SquareOrbitB','HexOrbits','OctOrbits']+['DecOrbits'+c for c in 'ABCDEFG']
P=[1,3,9]
def ends(e):
    n,i=divmod(e,3); t=n//P[i]%3
    return tuple(n+(((t+j)%3)-t)*P[i] for j in (1,2))
E=[ends(e) for e in range(81)]; eid={}
for e,(a,b) in enumerate(E): eid[a,b]=e; eid[b,a]=e
assert len(eid)==162
maps=[]
S3=list(itertools.permutations(range(3)))
for ax in S3:
    for p in itertools.product(S3,repeat=3):
        im=[sum(p[i][v//P[ax[i]]%3]*P[i] for i in range(3)) for v in range(27)]
        maps.append([eid[im[a],im[b]] for a,b in E])
u,q,R=0.2064,0.04261,4.01
def stats(edges):
    c=set(edges); adj=[set() for _ in range(27)]; cad=[set() for _ in range(27)]
    for e,(a,b) in enumerate(E):
        (cad if e in c else adj)[a].add(b); (cad if e in c else adj)[b].add(a)
    V=[v for v in range(27) if cad[v]]; comp=[]; left=set(V)
    while left:
        st=[left.pop()]; C=set(st)
        while st:
            x=st.pop()
            for y in cad[x]:
                if y not in C: C.add(y); left.discard(y); st.append(y)
        comp.append(C)
    assert all(len(cad[v])%2==0 for v in V)
    where={v:i for i,C in enumerate(comp) for v in C}
    P1=sum(1 for a in V for b in adj[a] if b in where and where[a]==where[b])//2
    O1=sum(1 for a in V for b in adj[a] if b in where and where[a]!=where[b])//2
    P2=O2=0
    for a in V:
        for m in adj[a]:
            for b in adj[m]:
                if b!=a and b in where:
                    if where[a]==where[b]: P2+=1
                    else: O2+=1
    n=[]
    cur={}
    for a in V:
        for m in adj[a]: cur[a,m]=cur.get((a,m),0)+1     # directed edges, number of walks
    for l in range(2,7):
        nx={}
        for (a,m),w in cur.items():
            for b in adj[m]:
                if b!=a: nx[m,b]=nx.get((m,b),0)+w
        cur=nx
        if l>=3: n.append(sum(w for (a,b),w in cur.items() if b in where))
    return len(V),len(comp),P1,O1,P2//2,O2//2,[x//2 for x in n]
def price(k,s):
    v,p,P1,O1,P2,O2,n=s; h=k-v; r=h+p; n=list(n)
    A,J=((1.217,1.106),(1.263,1.190),(1.307,1.275))[min(h,2)]
    f=1.00011**(27-v)*1.00171**v*1.008**h; y=A*q; tri=27*R*y**3
    tau=tri+R*(81*y**4+324*y**5+1148*y**6+5508*y**7+26366*y**8+108405*y**9+81*5**8*y**10/(10*(1-5*y)))
    x,z,X,Z=A*y*P1,A*y*O1,A*y*y*P2,A*y*y*O2
    e=tau+8*v*5**5*A*y**7/(1-5*y)+x+z+X+Z+A*sum(n[i]*y**(i+3) for i in range(4))
    G=exp(e)-(z+Z)*(1+x+X+tau); W=0
    if k==4: g=G-1-X-A*y**3*n[0]-tri; W=2*f*u**10*J**4*n[0]
    elif k==6: g=G-1-x-X-(x*x+z*z)/2-tri+q*q*(P2*J**3+(P1*(P1-1)/2+O1*(O1-1)/2)*J**4)+27*R*(q*J)**3; W=2*((0.0012*u**6 if r==2 else 0)+0.121*u**8*P1)
    elif k==8: g=G-1-x+q*P1*J*J; W=2*0.121*u**8 if r==2 else 0
    else: g=G-2/2**r
    return 2**r*u**k*f*g+W
tot={}; seen=set(); bad=0; mind=1; ncase=0
for fn in files:
    t=open(D+fn+'.lean').read()
    for m in re.finditer(r'⟨(\d+), \[([\d, ]+)\], (\d+), \[([\d, ]+)\], (\d+)⟩',t):
        ident=int(m.group(1)); ed=[int(x) for x in m.group(2).split(',')]; num=int(m.group(3)); fact=[int(x) for x in m.group(4).split(',')]; cap=int(m.group(5)); k=len(ed); ncase+=1
        img={sum(1<<g[e] for e in ed) for g in maps}
        if sum(1<<e for e in ed)!=ident or ident!=min(i for i in img if i&1): bad+=1; print('identity problem',fn,ident)  # least image containing edge zero
        if len(img)!=num: bad+=1; print('orbit size',fn,ident,len(img),num)
        key=min(img)
        if key in seen: bad+=1; print('repeated class',fn,ident)
        seen.add(key)
        dirs=[sum(1 for e in ed if e%3==i) for i in range(3)]
        if any(d%2 for d in dirs): bad+=1; print('direction parity',fn,ident)
        s=stats(ed); mine=list(s[:6])+s[6]  # the list holds the counts before the correction by four at k=4
        if mine!=fact: bad+=1; print('statistics differ',fn,ident,mine,fact)
        s2=list(s[:6])+[s[6] if k!=4 else [s[6][0]-4]+s[6][1:]]; F=price(k,s2); 
        if not F<cap/1e12: bad+=1; print('cap too small',fn,ident,F,cap)
        mind=min(mind,cap/1e12-F); a=tot.setdefault(k,[0,0,0.0,0]); a[0]+=1; a[1]+=num; a[2]+=num*(cap/1e12)**2; a[3]=max(a[3],cap/1e12)
print('cases',ncase,'problems',bad,'smallest cap minus my price',mind)
for k in sorted(tot): print(k,'classes %d, graphs %d, sum of squared caps %.6e, largest cap %.6e'%tuple(tot[k]))
print('sum over 6,8,10:',sum(tot[k][2] for k in (6,8,10)))
