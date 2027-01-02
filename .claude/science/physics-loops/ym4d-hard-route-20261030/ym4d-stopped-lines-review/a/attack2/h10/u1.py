# H10 claim B: compact U(1), integer-base windows. a = w_z on links of ONE spatial direction i, constant in field space.
# Form = sum_e w^2 (sum_{p ni e} beta cos th_p + 2q) - sum over coupled pairs cosh(h d)/c * w w' * (beta cos th_p  or  q).
# All coupled pairs are generated from the faces / vertices themselves (no hand count), for a random configuration; sum over all window positions.
import random, math
L=5; m=3; beta=0.7; q=0.9; h=0.4; i=0; T=3
random.seed(3)
def add(x,mu,s=1):
    y=list(x); y[mu]=(y[mu]+s)%L; return tuple(y)
sites=[(a,b,c,d) for a in range(L) for b in range(L) for c in range(L) for d in range(L)]
for bias in (0.0,1.0):
    th={(x,mu):random.uniform(-math.pi,math.pi)*(1-0.6*bias) for x in sites for mu in range(4)}
    c=math.cos(math.pi/(m+1))
    v=[math.sqrt(2/(m+1))*math.sin(math.pi*(k+1)/(m+1)) for k in range(m)]
    def cosp(x,mu,nu): return math.cos(th[x,mu]+th[add(x,mu),nu]-th[add(x,nu),mu]-th[x,nu])
    # overlap sum_z w_z(x) w_z(y), computed directly from the windows on the torus
    ov={}
    def w(z,x):
        r=1.0
        for k in range(4):
            d=(x[k]-z[k])%L
            if d>=m: return 0.0
            r*=v[d]
        return r
    x0=(0,0,0,0)
    neigh={0:c}
    s0=sum(w(z,x0)**2 for z in sites)
    s1=[sum(w(z,x0)*w(z,add(x0,mu)) for z in sites) for mu in range(4)]
    total=0.0; pairs={'spatial':0,'time':0,'collinear':0}
    for x in sites:
        # diagonal: faces containing link (x,i)
        for nu in range(4):
            if nu==i: continue
            for y in (x,add(x,nu,-1)):
                total+=s0*beta*cosp(y,i,nu)
                # partner: the opposite edge of that face
                d=1 if nu==T else 0
                ch=math.cosh(h*d)
                total-=s1[nu]/c*ch*beta*cosp(y,i,nu)
                if x==x0: pairs['time' if nu==T else 'spatial']+=1
        total+=2*q*s0
        for s in (1,-1):
            total-=q*s1[i]/c
            if x==x0: pairs['collinear']+=1
    pred=-2*beta*(math.cosh(h)-1)*sum(cosp(x,i,T) for x in sites)
    print("bias",bias,"overlaps",round(s0,12),[round(t/c,12) for t in s1],"neighbours",pairs,"sum over windows %.10f  predicted %.10f"%(total,pred))
