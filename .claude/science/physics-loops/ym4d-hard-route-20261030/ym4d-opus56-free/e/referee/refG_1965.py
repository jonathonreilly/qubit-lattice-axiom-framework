# Test of display (1965) of transfer.md in Z2 gauge theory on the 3^3 torus.
# weights w_p(s)=1+t_p s, 0<=t_p<=1 : nonnegative, central, even, positive type (all character coefficients >=0).
# Z({t}) = sum over closed surfaces X inside the active set of prod t_p  (exact character expansion).
import itertools, math
P=3
def add(v,i,k=1):
    v=list(v); v[i]=(v[i]+k)%P; return tuple(v)
sites=list(itertools.product(range(P),repeat=3))
links={}
for v in sites:
    for i in range(3): links[(v,i)]=len(links)
def bd(v,i,j):
    m=0
    for l in ((v,i),(add(v,i),j),(add(v,j),i),(v,j)): m^=1<<links[l]
    return m
plaq=[(v,i,j) for v in sites for (i,j) in ((0,1),(0,2),(1,2))]
def closed(S):
    """all closed surfaces inside the list S of plaquettes, as list of index lists"""
    rows=[(bd(*p),1<<k) for k,p in enumerate(S)]
    piv={}; null=[]
    for r,c in rows:
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h][0]; c^=piv[h][1]
            else: piv[h]=(r,c); break
        if r==0: null.append(c)
    out=[]
    for bits in itertools.product((0,1),repeat=len(null)):
        c=0
        for b,n in zip(bits,null):
            if b: c^=n
        out.append(c)
    return out
def Zpoly(S):
    d={}
    for c in closed(S):
        a=bin(c).count('1'); d[a]=d.get(a,0)+1
    return d
# LHS: only the six faces of the unit cube at the origin active
cube=[]
for (i,j,k) in ((0,1,2),(0,2,1),(1,2,0)):
    cube+= [((0,0,0),i,j),(add((0,0,0),k),i,j)]
L=Zpoly(cube); print("cube only: Z(t) = sum N_a t^a with", L)
# reindexing of the text: plaquette (v;ij) <-> z = v - e_i - e_j
def z(p): v,i,j=p; return add(add(v,i,-1),j,-1)
active={}
for p in cube: active.setdefault(z(p),set()).add((p[1],p[2]))
print("sites z with active orientations:",{k:sorted(v) for k,v in active.items()})
R={}
polys=[]
for s in sites:
    o=active.get(s,set())
    S=[p for p in plaq if (p[1],p[2]) in o]
    polys.append(Zpoly(S))
print("uniform polynomials used:",[p for p in polys if p!={0:1}])
for t in (0.1,0.3,0.5,0.8,1.0):
    lhs=sum(n*t**a for a,n in L.items())
    rhs=math.exp(sum(math.log(sum(n*t**a for a,n in p.items())) for p in polys)/27)
    print("t=%.1f   Z = %.6f    prod_z Z_unif(z)^(1/27) = %.6f   (1965) %s"%(t,lhs,rhs,"holds" if lhs<=rhs else "VIOLATED"))
# same configuration in SU(2) with w = 1 + a chi_1, 0<=a<=1/2 (nonnegative, central, even, positive type):
# cube (sphere, 8 vertices, 12 links): int prod chi_1 = 2^(8-12) ; one plane (torus, 9 vertices, 18 links): 2^(9-18)
for a in (0.1,0.2064*1,0.5):
    lhs=1+a**6*2**(-4); rhs=(1+a**9*2**(-9))**(3*6/27)
    print("SU(2): a=%.4f  Z = %.9f  bound = %.9f  %s"%(a,lhs,rhs,"holds" if lhs<=rhs else "VIOLATED"))
