"""Finite diagnostics for I18. Not verification of the Wilson estimates."""
import math
import numpy as np

def info(q):
    p=q.sum(1)
    r=q.sum(0)
    u=np.outer(p,r)
    mask=q>0
    return float(np.sum(q[mask]*np.log(q[mask]/u[mask])))

def entropy(p):
    a=np.asarray(p)
    a=a[a>0]
    return -float(np.sum(a*np.log(a)))

def aggregate(q, a, b):
    x=np.zeros((max(a)+1,max(b)+1))
    for i,j in np.ndindex(q.shape):
        x[a[i],b[j]]+=q[i,j]
    return x

rng=np.random.default_rng(20261215)
for d in (2,3,5,12):
    for _ in range(20):
        b=rng.uniform(0,1,(d,d))
        a=b.T@b
        a/=np.linalg.eigvalsh(a)[-1]
        for u in (1,2,4):
            c=np.linalg.matrix_power(a,u)
            M=np.sum(c*c)
            q=c*c/M
            r=q.sum(axis=0)
            a0=np.sum(np.sqrt(q*np.outer(r,r)))
            assert math.log(M)<=-2*math.log(a0)+1e-12<=info(q)+2e-12
            dv=np.sum(abs(q-np.outer(r,r)))
            if dv<2:
                assert M<=(1-dv/2)**-2+1e-12
print("I18.1 affinity, entropy, variation: 240 positive finite kernels.")

# Difference from the ordinary quotient; label group acts separately on each end.
# Projection by averaging all sign permutations on a 2-label orbit.
r=.6
A=np.array([[1+r,1-r],[1-r,1+r]])/2
P=np.ones((2,2))/2
neutral=A@P
q=(neutral*neutral)/np.sum(neutral*neutral)
ordinary=A*A/np.sum(A*A)
assert abs(info(q))<1e-12 and info(ordinary)>0
# Averaging ordinary amplitude squares while retaining both raw orbit labels
# is not the square-averaged unnormalized amplitude:
assert abs(np.sum(neutral**2)-np.sum(A**2))>.1
print("Projection-before-square differs from averaging ordinary squared weight.")

# Two signs, independent per-copy projection vs diagonal neutral-even projection.
T=A
TT=np.kron(T,T)
proj_sep=np.kron(P,P)
flip=np.array([[0,1],[1,0]])
proj_diag=(np.eye(4)+np.kron(flip,flip))/2
sep=np.trace(proj_sep@np.linalg.matrix_power(TT,4))
diag=np.trace(proj_diag@np.linalg.matrix_power(TT,4))
assert abs(sep-1)<1e-12 and abs(diag-(1+r**8))<1e-12
print("Replicated neutral heat: separate and diagonal projections differ.")

# Rare stationary state is still an order-one contributor to thermal circle.
s=.8
for p in (1e-2,1e-4,1e-6,1e-8):
    v=np.array([math.sqrt(1-p),math.sqrt(p)])
    w=np.array([-math.sqrt(p),math.sqrt(1-p)])
    c=np.outer(v,v)+s*np.outer(w,w)
    thermal=c*c/(1+s*s)
    stationary=np.outer(v,v)*c
    assert info(stationary)<=entropy([1-p,p])+1e-12
    assert info(thermal)>=math.log(1+s*s)-1e-12
assert info(stationary)<1e-6 and info(thermal)>.5
print("Rare stationary state: I_stat=",info(stationary),"; I_neutral=",info(thermal))

# Binary residual and finite coarse record chain: random projected pair
# reconstructed with independent uniform fibers, verifies no orbit charge.
q=rng.uniform(size=(6,6)); q=(q+q.T); q/=q.sum()
lift=np.kron(q,np.ones((4,4))/16)
B=[0,0,1,1,2,2]; C=[0,1,0,1,0,1]
bc=aggregate(q,B,B)
h=sum((q.sum(1)[2*i]+q.sum(1)[2*i+1])*entropy(q.sum(1)[2*i:2*i+2]/sum(q.sum(1)[2*i:2*i+2])) for i in range(3))
assert abs(info(lift)-info(q))<1e-12
assert info(q)<=info(bc)+2*h+1e-12
bins=[0,0,0,1,1,1]
f=aggregate(q,bins,bins)
assert info(f)<=info(q)+1e-12
print("Uniform lift fibers cost zero; binary entropy and finite-channel information checked.")

# Exact information loss relative to Haar (here finite uniform measure).
def d(p, h):
    mask=p>0
    return float(np.sum(p[mask]*np.log(p[mask]/h[mask])))
def qloss(p, labels):
    p=np.asarray(p); uniform=np.repeat(1/len(p),len(p))
    k=max(labels)+1
    p_f=np.bincount(labels,weights=p,minlength=k)
    h_f=np.bincount(labels,weights=uniform,minlength=k)
    return d(p,uniform)-d(p_f,h_f)
y=q.sum(0); x=q.sum(1)
one=aggregate(q,bins,list(range(len(y))))
conditional=sum(y[j]*qloss(q[:,j]/y[j],bins) for j in range(len(y)))
assert abs(info(q)-info(one)-(conditional-qloss(x,bins)))<1e-12
print("Finite Haar-entropy quantization loss identity verified.")

# Continuous one-dimensional interval test for the elementary cell entropy proof.
z=(np.arange(20000)+.5)/20000
for alpha in (.01,.2,1.,5.,15.):
    f=np.exp(alpha*(np.cos(2*np.pi*z)-1))
    df=-2*np.pi*alpha*np.sin(2*np.pi*z)*f
    norm=np.average(f*f)
    p=f*f/norm
    ent=np.mean(p*np.log(p))
    energy=np.mean(df*df)/norm
    assert ent<=8*energy+1e-10
print("Smooth interval entropy-energy control at five concentrations (numerical only).")

for eta in (.001,.01,.1,1.,2.):
    x=2*math.pi*eta
    log_M=-math.log1p(-math.exp(-2*x))
    I=-math.log(math.tanh(x))
    assert abs(I-log_M-math.log1p(math.exp(-2*x)))<1e-11
    if eta<=.01:
        assert -math.log1p(-math.exp(-4*x))>math.log(1.25)
print("Massless oscillator antipodal exact identity and neutral short-aspect failure.")

# Orthogonal finite bin compression of a symmetric PSD positive kernel
# (projection of both coordinates in Hilbert--Schmidt space).
for _ in range(20):
    b=rng.uniform(size=(12,12))
    a=b.T@b
    a/=np.linalg.eigvalsh(a)[-1]
    # Four disjoint Haar-normalized block indicators of three coordinates.
    U=np.kron(np.eye(4), np.ones((3,1))/math.sqrt(3))
    P=U@U.T
    comp=P@a@P
    M=np.sum(a*a); rem=np.sum((a-comp)**2)
    Mc=np.sum(comp*comp)
    assert abs(M-Mc-rem)<1e-11
    eig=np.linalg.eigvalsh(a)[::-1]
    ceig=np.linalg.eigvalsh(comp)[::-1]
    assert np.all(ceig<=eig+1e-12)
    assert abs(np.sum(eig**2-ceig**2)-rem)<1e-11
    assert 1-math.sqrt(rem)<=ceig[0]+1e-12<=1+1e-12
print("I18.4a finite matrix: orthogonal HS loss, min-max square weights, top cost.")

# Casimir truncation: exact low-level multiplet counts on a small reduced product.
def casimir_counts(links, cap):
    acc={0:1}
    for _ in range(links):
        nxt={}
        for e,v in acc.items():
            l=0
            while e+l*(l+2)<=cap:
                E=e+l*(l+2)
                nxt[E]=nxt.get(E,0)+v*(l+1)**2
                l+=1
        acc=nxt
    return acc
assert casimir_counts(2,3)=={0:1,3:8}
assert casimir_counts(2,6)=={0:1,3:8,6:16}
for links in (1,2,5):
    for cap in (3,8,20):
        count=sum(casimir_counts(links,cap).values())
        for t in (.2,.8):
            z=sum((l+1)**2*math.exp(-t*l*(l+2)) for l in range(100))
            assert count<=math.exp(t*cap)*z**links+1e-11
# Weighted coefficient deletion in the two-endpoint basis.
weights=np.array([0,3,3,3,3,8,8,15,15],float)
b=rng.random((len(weights),len(weights)))
b=(b+b.T)/2
for cap in (3,8,14):
    high=(weights[:,None]>cap)|(weights[None,:]>cap)
    rem=np.sum(b[high]**2)
    energy=np.sum(b*b*(weights[:,None]+weights[None,:]))
    assert rem<=energy/cap
print("I18.4b/c Casimir multiset counting and two-endpoint weighted deletion.")
