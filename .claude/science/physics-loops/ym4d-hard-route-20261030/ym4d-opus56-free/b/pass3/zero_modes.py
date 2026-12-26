# Count the transverse modes for (a) one neutral colour (U(1), periodic) and (b) the untwisted SU(2) torus at a
# generic commuting holonomy, and (c) the twisted fibre, by the rank of the lattice curl D_1.
import numpy as np, itertools
def curl(dims, phases):
    # phases[mu]: transport factor picked up when crossing x_mu = L_mu - 1 -> 0 (real +-1 or complex)
    sites = list(itertools.product(*[range(d) for d in dims])); idx = {s:i for i,s in enumerate(sites)}
    V = len(sites); planes = [(a,b) for a in range(4) for b in range(a+1,4)]
    M = np.zeros((V*6, V*4), complex)
    def sh(s,m):
        t=list(s); t[m]+=1; ph=1.0
        if t[m]==dims[m]: t[m]=0; ph=phases[m]
        return idx[tuple(t)],ph
    for s in sites:
        i=idx[s]
        for k,(a,b) in enumerate(planes):
            r=6*i+k
            ja,pa=sh(s,a); jb,pb=sh(s,b)
            M[r,4*i+a]+=1; M[r,4*ja+b]+=pa; M[r,4*jb+a]-=pb; M[r,4*i+b]-=1
    return M,V
for dims in [(2,2,3,3),(2,2,3,4),(3,3,3,3)]:
    for name,ph in [("neutral (periodic)",(1,1,1,1)),("antiperiodic in 1",(-1,1,1,1)),("antiperiodic in 1,2",(-1,-1,1,1)),
                    ("generic angle",tuple(np.exp(1j*t) for t in (.7,.3,1.1,.5)))]:
        M,V=curl(dims,ph); r=np.linalg.matrix_rank(M,tol=1e-9)
        print(dims,name,"V=",V,"rank D1 =",r,"= 3V -",3*V-r)
