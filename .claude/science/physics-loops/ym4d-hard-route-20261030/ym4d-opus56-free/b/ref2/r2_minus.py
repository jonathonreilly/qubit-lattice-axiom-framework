# Referee 2: a direct bound that replaces 8.6.  For f in H_- average the Haar-invariant substitution U'_4(x) -> zeta(x_4) U'_4(x) over zeta in {+-1}^{Z/M}:
#   avg_zeta (prod zeta) prod_{x4} exp(beta zeta A(x4)) = prod sinh(beta A(x4)),  |sinh| <= tanh(beta n^2) cosh,  A(x4)=sum over the n^2 fibre sites of (1/2)tr <= n^2,
# so ||T_M on H_-|| <= tanh(beta n^2)^M mu_0(M) for EVERY M, n, beta (no twist, no hypothesis needed).
# Exact test: Z_2 gauge theory in 3 dimensions, slice = (Z/n) x (Z/M) (fibre of n sites, so the bound is tanh(beta n)^M), full transfer matrix with gauge projection.
import numpy as np, itertools, math
def run(n,M,beta,seed=None):
    # slice links: a(x,y) in fibre direction, b(x,y) in base direction 4;  N=2nM bits
    N=2*n*M; ia=lambda x,y:(x%n)*M+(y%M); ib=lambda x,y:n*M+(x%n)*M+(y%M)
    S=np.array(list(itertools.product([1,-1],repeat=N)),dtype=np.int8)
    pl=np.zeros(len(S))
    for x in range(n):
        for y in range(M): pl+=S[:,ia(x,y)]*S[:,ib(x+1,y)]*S[:,ia(x,y+1)]*S[:,ib(x,y)]
    h=np.exp(0.5*beta*pl)
    # K = product over links of exp(beta s s'), then gauge projection on the slice sites
    k=np.array([[math.exp(beta),math.exp(-beta)],[math.exp(-beta),math.exp(beta)]]); K=np.ones((1,1))
    for _ in range(N): K=np.kron(K,k)
    # gauge projector: average over site flips as permutations
    idx=np.arange(len(S)); w=2**np.arange(N)[::-1]; code=lambda T:((1-T)//2).astype(np.int64)@w
    P=np.zeros_like(K)
    for g in itertools.product([1,-1],repeat=n*M):
        G=np.array(g).reshape(n,M); f=np.ones(N,dtype=np.int64)
        for x in range(n):
            for y in range(M): f[ia(x,y)]=G[x,y]*G[(x+1)%n,y]; f[ib(x,y)]=G[x,y]*G[x,(y+1)%M]
        P[idx,code(S*f)]+=1/2**(n*M)
    T=h[:,None]*(P@K)*h[None,:]; T=(T+T.T)/2
    f=np.ones(N,dtype=np.int64)
    for x in range(n): f[ib(x,0)]=-1
    C=np.zeros_like(K); C[idx,code(S*f)]=1
    I=np.eye(len(S)); mu=np.linalg.eigvalsh((I+C)@T@(I+C)/4)[-1]; nu=np.linalg.eigvalsh((I-C)@T@(I-C)/4)[-1]
    return nu/mu,math.tanh(beta*n)**M
for n,M in ((1,3),(2,2),(1,4),(2,3)):
    if 2*n*M>12: continue
    for beta in (0.1,0.3,0.7,1.2):
        r,b=run(n,M,beta); print("Z2 3D n=%d M=%d beta=%.1f: nu0/mu0=%.6f <= tanh(beta n)^M=%.6f : %s"%(n,M,beta,r,b,r<=b*(1+1e-12)))
