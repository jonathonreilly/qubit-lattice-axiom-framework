# Numerical test of the structural identities behind Lemmas 3.2, 3.5 and Corollary 3.7 on a small exactly solvable stand-in:
# spins in the finite group Z_q (q even) replaced by the quaternion group Q8 (non-abelian, 8 elements) on a circle of n sites, G x G twists.
# Checks, by power iteration in plain Python:
#  (1) Tr t_{n,h}^L = Tr(t_L^n R(h)) (reading the torus in the two directions)
#  (2) <Omega_h, Omega_{vh}>^2 is nearly independent of h and of n when the excited trace is small
import itertools, math, random
# quaternion group as unit quaternions
Q=[(1,0,0,0),(-1,0,0,0),(0,1,0,0),(0,-1,0,0),(0,0,1,0),(0,0,-1,0),(0,0,0,1),(0,0,0,-1)]
def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
            a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
def inv(a): return (a[0],-a[1],-a[2],-a[3])
idx={q:i for i,q in enumerate(Q)}
M=[[idx[mul(a,b)] for b in Q] for a in Q]; I=[idx[inv(a)] for a in Q]
re=[q[0] for q in Q]
beta=0.9
w=[math.exp(-beta*(1-r)) for r in re]
def sites(n): return list(itertools.product(range(8),repeat=n))
def bondweight(g,gp,u1,u0):  # w(g u1 gp^-1 u0^-1)
    return w[M[M[M[g][u1]][I[gp]]][I[u0]]]
def V(conf,h):
    n=len(conf); p=1.0
    for t in range(n):
        u0=conf[t]; u1=conf[(t+1)%n]
        p*= bondweight(h[0],h[1],u1,u0) if t==0 else bondweight(0,0,u1,u0)
    return p
def Kapply(psi,n):  # convolution with w at every site (normalised Haar = 1/8)
    size=8**n
    for s in range(n):
        st=8**(n-1-s); out=[0.0]*size
        for base in range(size):
            d=(base//st)%8
            if d: continue
            vals=[psi[base+k*st] for k in range(8)]
            for a in range(8):
                out[base+a*st]=sum(w[M[a][I[b]]]*vals[b] for b in range(8))/8
        psi=out
    return psi
def top(n,h,it=60):
    S=sites(n); v=[V(c,h) for c in S]; rt=[math.sqrt(x) for x in v]
    psi=[1.0]*len(S); lam=0
    for _ in range(it):
        ph=[a*b for a,b in zip(psi,rt)]; ph=Kapply(ph,n); ph=[a*b for a,b in zip(ph,rt)]
        nn=math.sqrt(sum(x*x for x in ph)/len(ph)); lam=nn/math.sqrt(sum(x*x for x in psi)/len(psi)); psi=[x/nn for x in ph]
    return lam,psi,rt
def overlap(n,h,h2):
    # <Omega_h,Omega_h'> = (lam lam')^(-1/2) <omega_h, e^{-V_h/2} K e^{-V_h'/2} omega_h'>
    l1,o1,r1=top(n,h); l2,o2,r2=top(n,h2)
    a=[x*y for x,y in zip(o2,r2)]; a=Kapply(a,n)
    return sum(x*y*z for x,y,z in zip(o1,r1,a))/len(o1)/math.sqrt(l1*l2)
def trace(n,h,L):  # Tr t_{n,h}^L by brute force for tiny sizes: sum over the torus
    S=sites(n); W=[V(c,h) for c in S]
    size=len(S)
    # K matrix product; build full matrix for n<=2 only
    T=[[W[i]*math.prod(w[M[S[i][s]][I[S[j][s]]]] for s in range(n))/size for j in range(size)] for i in range(size)]
    P=T
    for _ in range(L-1):
        P=[[sum(P[i][k]*T[k][j] for k in range(size)) for j in range(size)] for i in range(size)]
    return sum(P[i][i] for i in range(size))
if __name__=="__main__":
    for h in ((0,0),(2,0),(2,4),(1,0),(2,2)):
        a=trace(2,h,1); # circle 2, one column
        # other direction: circle 1, two steps, with rotation R(h): sum_{u} [t_1^2 R(h)](u,u)
        S=range(8); T1=[[w[M[i][I[j]]]*1.0/8 for j in S] for i in S]  # n=1: V is trivial for the untwisted circle of length 1
        R=lambda i:M[M[h[0]][i]][I[h[1]]]
        T2=[[sum(T1[i][k]*T1[k][j] for k in S) for j in S] for i in S]
        b=sum(T2[i][R(i)] for i in S)
        print("h",h,"Tr t_{2,h}^1 =",round(a,10)," Tr(t_1^2 R(h)) =",round(b,10))
    for n in (3,4):
        for v in (1,2):
            vals=[]
            for h in ((0,0),(2,0),(4,2),(1,6)):
                h2=(M[v][h[0]],h[1]); vals.append(overlap(n,h,h2)**2)
            print("n",n,"v",Q[v],"overlap^2 for four twists h:",[round(x,6) for x in vals])
