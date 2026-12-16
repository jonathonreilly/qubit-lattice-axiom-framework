"""SP25 finite geometry check; no independent/formal proof."""
import numpy as np
r=3
# 3 phases, 3 subcells each; cyclic spatial translation shifts phase.
p=np.tile(np.array([1-2e-8,1e-8,1e-8])/3,3)
true=np.repeat(np.arange(r),3)
bad=true.copy(); bad[2]=1; bad[5]=0 # move tiny cells, preserving total masses
def indicator(lab):
    return np.column_stack([np.sqrt(p)*(lab==j)/np.sqrt(p[lab==j].sum()) for j in range(r)])
J=indicator(bad); I=indicator(true); P=I@I.T; Q=J@J.T
E=np.linalg.norm(P-Q,2)**2
alpha=np.sqrt((1-4*E)/r); D=4*E+(r-1)*(4*E/alpha)**2
h=np.sqrt(E)+np.sqrt(2*r*D); B=4*r*h*h
V=P@J; W=np.zeros_like(V)
sig=[]
for g in range(r):
    G=np.roll(np.eye(len(p)),3*g,axis=0)
    overlap=J.T@G@J
    assert np.linalg.norm(np.eye(r)-overlap.T@overlap,2)<=4*E+1e-14
    match=np.argmax(overlap,axis=0)
    assert len(set(match))==r
    S=np.eye(r)[:,match]
    sig.append(S)
    assert np.linalg.norm(G@J-J@S,'fro')**2<=2*r*D+1e-14
    W+=G@V@S.T/r
for g in range(r):
    for k in range(r): assert np.max(np.abs(sig[g]@sig[k]-sig[(g+k)%r]))<1e-15
vals,vec=np.linalg.eigh(W.T@W)
U=W@vec@np.diag(vals**-.5)@vec.T
assert np.linalg.norm(U.T@U-np.eye(r),2)<1e-13
assert np.linalg.norm(U-J,'fro')**2<=B+1e-14
for g in range(r):
    G=np.roll(np.eye(len(p)),3*g,axis=0)
    assert np.max(np.abs(G@U-U@sig[g]))<1e-13
# equivariant cap classification on actual weighted function values
psi=U/np.sqrt(p[:,None]); a=np.sqrt(r)
dists=np.stack([np.linalg.norm(psi-a*np.eye(r)[j],axis=1) for j in range(r)],axis=1)
caps=dists<a/4
assert np.all(caps.sum(axis=1)==1)
cell=np.argmax(caps,axis=1)
assert np.array_equal(cell,true)
print(f"approximate partition E={E:.9g}, D={D:.9g}, B={B:.9g}; exact cyclic permutation and polar intertwiner; caps recover all 3 true phases")
