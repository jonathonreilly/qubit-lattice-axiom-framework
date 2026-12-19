# Harmonic (abelianized Gaussian) guide, weak coupling, one spatial slice + time transfer, temporal gauge.
# Unfreeze link layers 0..n around the vertex-sharing pair P={+1,+2}@0, Q={-1,+3}@0; all other links fixed at identity.
# Potential (beta/2) sum_p (curl_p x)^2 over spatial plaquettes with >=1 unfrozen link; kinetic: one-link convolution, gamma=1/beta.
# Mode i: K_V eigenvalue kappa_i, cosh w_i = 1 + kappa_i/2 (beta-independent). GUIDE ONLY.
import numpy as np, itertools
E = [np.array(v) for v in [(1,0,0),(0,1,0),(0,0,1)]]
def link(v, d):  # canonical link: base vertex, positive direction
    return (tuple(v), d)
def plaq_links(v, i, j):  # plaquette at v in plane (i<j): links with orientation signs
    v = np.array(v)
    return [(link(v,i),1),(link(v+E[i],j),1),(link(v+E[j],i),-1),(link(v,j),-1)]
def plaq_of_link(l):
    (v, d) = l; v = np.array(v); out = []
    for e in range(3):
        if e == d: continue
        i, j = min(d,e), max(d,e)
        out.append((tuple(v), i, j)); out.append((tuple(v - E[e]), i, j))
    return out
P = plaq_links((0,0,0), 0, 1)
Q = plaq_links((-1,0,0), 0, 2)
layer0 = set(l for l,_ in P) | set(l for l,_ in Q)
assert len(layer0) == 8
def run(n):
    U = set(layer0); front = set(layer0)
    for _ in range(n):
        new = set()
        for l in front:
            for (v,i,j) in plaq_of_link(l):
                for l2,_ in plaq_links(v,i,j):
                    if l2 not in U: new.add(l2)
        U |= new; front = new
    idx = {l:k for k,l in enumerate(sorted(U))}
    plaqs = set()
    for l in U: plaqs |= set(plaq_of_link(l))
    K = np.zeros((len(U),len(U)))
    for (v,i,j) in plaqs:
        vec = np.zeros(len(U))
        for l,s in plaq_links(v,i,j):
            if l in idx: vec[idx[l]] += s
        K += np.outer(vec, vec)
    kap, phi = np.linalg.eigh(K)
    vP = np.zeros(len(U)); vQ = np.zeros(len(U))
    for l,s in P: vP[idx[l]] += s
    for l,s in Q: vQ[idx[l]] += s
    cP = phi.T @ vP; cQ = phi.T @ vQ
    phys = kap > 1e-9
    assert np.allclose(cP[~phys], 0, atol=1e-8) and np.allclose(cQ[~phys], 0, atol=1e-8)
    w = np.arccosh(1 + np.clip(kap,0,None)/2)
    mP = phys & (np.abs(cP) > 1e-8); mQ = phys & (np.abs(cQ) > 1e-8)
    # two-quantum rates e^{-(w_i+w_j)} weighted by |cP_i cQ_j|^2 (i != j), plus i=j two-quantum part
    W = np.outer(cP**2, cQ**2); R = np.exp(-(w[:,None]+w[None,:]))
    tot = W.sum(); rate_mean = (W*R).sum()/tot
    wmin = min(w[mP].min(), w[mQ].min())
    best = np.exp(-(w[mP].min() + w[mQ].min()))
    return len(U), int(phys.sum()), w[mP].min(), w[mQ].min(), best, rate_mean
print("n  links  physmodes  wmin(P)  wmin(Q)  top two-quantum rate e^{-(wP+wQ)}  overlap-weighted mean rate")
for n in range(0, 7):
    print(n, *["%.5g" % x for x in run(n)])
print("column (factorized cap, harmonic): vector rate 3-2sqrt2 = %.5f per column; pair (two columns) %.5f" % (3-2*np.sqrt(2), (3-2*np.sqrt(2))**2))
