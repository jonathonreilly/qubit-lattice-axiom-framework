"""Finite exact-law tests of TY21 (not Wilson proof verification)."""
import itertools, math
import numpy as np

s,h=8,2
B=np.array(list(itertools.product((0,1),repeat=s)),dtype=int)
# Finite toy: reversible stationary law with adjacent and long-range correlations.
sign=2*B-1
pi=np.exp(.7*np.sum(sign[:,:-1]*sign[:,1:],axis=1)+.2*sign[:,0]*sign[:,-1])
pi/=pi.sum()
p=.25+.5*B
noise=np.prod(np.where(B[None,:,:]==1,p[:,None,:],1-p[:,None,:]),axis=2)
PX=pi@noise
C=noise*np.sqrt(pi[:,None]/PX[None,:])
# PSD true reversible normalized transfer (toy): whole-slice refresh.
v=np.sqrt(pi); R=.91*np.eye(len(pi))+.09*np.outer(v,v); tau=2
Rt=np.linalg.matrix_power(R,tau)
Q=C.T@Rt@C
qp=Q*np.sqrt(PX[:,None]*PX[None,:])
assert abs(qp.sum()-1)<1e-12 and np.linalg.norm(C,2)<1+1e-12

def labels(ids):
    return (B[:,ids]*np.array([2**j for j in range(len(ids))],dtype=int)).sum(axis=1), 2**len(ids)

def H(x):
    x=x[x>0]
    return -np.dot(x,np.log(x))

def I(j):
    return H(j.sum(axis=0))+H(j.sum(axis=1))-H(j.flatten())

delta=.02
blocks=[]
num_erased=0
for start in range(0,s,h):
    g,ng=labels(tuple(range(start,start+h)))
    e,ne=labels(tuple(range(start)))
    mg=np.bincount(g,weights=PX,minlength=ng)
    me=np.bincount(e,weights=PX,minlength=ne)
    eg=np.zeros((ne,ng)); np.add.at(eg,(e,g),PX)
    cond=eg/me[:,None]
    rr=cond/mg[None,:]
    good=rr[e,g]<=math.exp(delta*h)
    badprob=PX@(~good)
    num_erased+=int(np.any(~good))
    IE=I(eg)
    neg=rr<1
    assert -(eg[neg]*np.log(rr[neg])).sum()<=1/math.e+1e-12
    assert badprob<=(IE+1/math.e)/(delta*h)+1e-12
    A=(g[:,None]==np.arange(ng))*np.sqrt(PX[:,None]/mg[None,:])*good[:,None]
    E=(e[:,None]==np.arange(ne))*np.sqrt(PX[:,None]/me[None,:])
    PE=E@E.T
    deletion=np.linalg.norm(PE@A,'fro')**2
    assert abs(deletion-np.sum(eg*rr*(rr<=math.exp(delta*h))))<1e-11
    assert deletion<=math.exp(delta*h)+1e-11
    joint=np.zeros((ng,ng)); retain=np.zeros((ng,ng))
    for i in range(len(PX)):
        np.add.at(joint[g[i]],g,qp[i,:])
        if good[i]:
            np.add.at(retain[g[i]],g,qp[i,:]*good)
    mass=retain.sum()
    assert mass>=1-2*badprob-1e-12 and mass>0
    kept=retain/mass
    assert I(kept)>=I(joint)-4*(1-mass)*h*math.log(2)-3*H(np.array([mass,max(0.,1-mass)]))-1e-11
    K=A.T@Q@A
    assert np.linalg.norm(K-retain/np.sqrt(mg[:,None]*mg[None,:]))<1e-11
    assert np.linalg.eigvalsh(K).min()>-1e-12
    assert np.trace(K)+1e-12>= np.linalg.norm(K,'fro')**2 >= mass**2*math.exp(I(kept))-1e-12
    J=A-PE@A
    F=C@J
    assert np.linalg.norm(v@F)<1e-11
    assert np.trace(F.T@Rt@F)+1e-12>=max(0.,math.sqrt(np.trace(K))-math.sqrt(deletion))**2
    blocks.append(F)
assert num_erased>0
F=np.concatenate(blocks,axis=1)
assert np.linalg.norm(F,2)<=1+1e-10
for t in (.001,.01,.1,.5,.9):
    l,V=np.linalg.eigh(Rt); V=V[:,l>=t]
    assert np.linalg.norm(V.T@F,'fro')**2<=V.shape[1]+1e-10
    assert np.linalg.norm(V.T@F,'fro')**2>=sum(np.trace(G.T@Rt@G)-t*G.shape[1] for G in blocks)-1e-10
for n,h in [(10,2),(100,7),(100,100),(1000,800)]:
    # Repetition-allowed occupation count in n massless oscillator modes.
    count=math.comb(n+h-1,h)
    assert math.log(count)>=math.log(n//h)+.01*h-math.log(32)
print("TY21 actual finite paired good-event subprobability, original-marginal collision, entropy loss, past HS cost, Bessel and massless controls: pass.")
