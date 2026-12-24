# Exact check of the bound |E W(C)| <= tanh(beta_12 V)^A at fixed number V of transverse sites.
# Group Z_4 (centre sign -1 = i^2) as a small stand-in: links U in {1,i,-1,-i}, W = Re U(C).
# Longitudinal plane: free 2x2 block of plaquettes (3x3 sites), V = 2 transverse sites joined by one transverse edge
# field q (Z_4 valued) at every longitudinal site; mixed plaquettes q(u) U_0(l) q(u+mu)* U_1(l)*.
# Sum exactly by enumerating plaquette fluxes: gauge-fix U_0 by a tree, so U_0 <-> its 4 fluxes; put B(l) = U_0(l)U_1(l)*.
import itertools, math, sys
sites=[(i,j) for i in range(3) for j in range(3)]
links=[((i,j),0) for i in range(2) for j in range(3)]+[((i,j),1) for i in range(3) for j in range(2)]
idx={l:k for k,l in enumerate(links)}
plaqs=[(i,j) for i in range(2) for j in range(2)]
def flux(U,p):
    i,j=p
    return (U[idx[((i,j),0)]]+U[idx[((i+1,j),1)]]-U[idx[((i,j+1),0)]]-U[idx[((i,j),1)]])%4
c=[1,0,-1,0]
def run(b12,b):
    # weights depend on f0[p] = flux of layer 0, and the relative field R(l) = U_0(l) - U_1(l) + q(u) - q(u+mu) (Z_4), i.e.
    # layer 1 flux f1 = f0 - curl R.  R ranges over all Z_4^12 (gauge invariant variable), f0 over Z_4^4.
    w12=[math.exp(b12*c[k]) for k in range(4)]; wb=[math.exp(b*c[k]) for k in range(4)]
    # distribution of curl R by convolution (transfer over links)
    dist={(0,0,0,0):1.0}
    for l in links:
        eff=[0]*4
        for k,p in enumerate(plaqs):
            e=[0]*12; e[idx[l]]=1; eff[k]=flux(e,p)
        new={}
        for key,val in dist.items():
            for r in range(4):
                kk=tuple((key[k]+r*eff[k])%4 for k in range(4))
                new[kk]=new.get(kk,0)+val*wb[r]
        dist=new
    Z=0; W=0
    for f0 in itertools.product(range(4),repeat=4):
        a=1.0
        for k in range(4): a*=w12[f0[k]]
        s=0
        for g,val in dist.items():
            t=val
            for k in range(4): t*=w12[(f0[k]-g[k])%4]
            s+=t
        Z+=a*s; W+=a*s*c[sum(f0)%4]
    return W/Z
for b12 in (0.3,1.0,2.0):
    for b in (0.0,0.5,2.0,5.0):
        e=run(b12,b); bd=math.tanh(b12*2)**4
        print(b12,b,"E W = %.6f"%e,"bound = %.6f"%bd, "ok" if abs(e)<=bd else "VIOLATION")
