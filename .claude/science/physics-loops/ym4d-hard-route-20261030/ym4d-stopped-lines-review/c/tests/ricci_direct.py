# Independent check of the Ricci formula used in face_ricci*.py.
# Target: flat connections on a graph = {U_e = V_x V_y^{-1}}, metric beta*sum_e |dU_e|^2, G = SU(2).
# Fix the gauge V_root = 1: target = G^(V-1).  Work with an honest metric tensor in coordinates and get
# Ricci by finite differences of the metric (no Lie-group formula used), at the point U = 1.
import numpy as np, itertools, sys
def hat(v): return np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0.]])
def rot(v):
    t=np.linalg.norm(v)
    if t<1e-12: return np.eye(3)+hat(v)+0.5*hat(v)@hat(v)
    K=hat(v)/t
    return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
# In the adjoint (SO(3)) picture a unit rate rotation vector w corresponds to an su(2) element w/2.
# Normalise |dU|^2 by the rotation vector; curvature then scales by a common factor fixed by the one-link control.
def metric(x,n,edges,root):
    # x: (n-1)*3 exponential coordinates for V_x (x != root); metric = sum_e |right-inv form of V_x V_y^{-1}|^2
    m=len(x); V=[]; J=[]
    idx=0
    def Jl(v):   # left Jacobian: d exp(v) exp(v)^{-1} = hat(Jl(v) dv)
        t=np.linalg.norm(v)
        if t<1e-6: return np.eye(3)+0.5*hat(v)+hat(v)@hat(v)/6
        K=hat(v)
        return np.eye(3)+(1-np.cos(t))/t**2*K+(t-np.sin(t))/t**3*K@K
    E=[]
    for s in range(n):
        A=np.zeros((3,m))
        if s==root: V.append(np.eye(3))
        else:
            v=x[3*idx:3*idx+3]; V.append(rot(v)); A[:,3*idx:3*idx+3]=Jl(v); idx+=1
        E.append(A)
    G=np.zeros((m,m))
    for a,b in edges:
        # U=Va Vb^-1 ; dU U^-1 = wa - Ad(U) wb
        U=V[a]@V[b].T
        W=E[a]-U@E[b]
        G+=W.T@W
    return G
def ricci(n,edges,root=0,h=1.5e-2):
    m=3*(n-1); x0=np.zeros(m)
    g=lambda x:metric(x,n,edges,root)
    G0=g(x0); Gi=np.linalg.inv(G0)
    # 4th order finite differences for first and second derivatives
    I=np.eye(m)*h
    gp=[g(I[i]) for i in range(m)]; gm=[g(-I[i]) for i in range(m)]
    gp2=[g(2*I[i]) for i in range(m)]; gm2=[g(-2*I[i]) for i in range(m)]
    D1=np.array([(8*(gp[i]-gm[i])-(gp2[i]-gm2[i]))/(12*h) for i in range(m)])
    D2=np.zeros((m,m,m,m))
    for i in range(m):
        D2[i,i]=(-gp2[i]+16*gp[i]-30*G0+16*gm[i]-gm2[i])/(12*h*h)
        for j in range(i):
            f=lambda a,b:g(a*I[i]+b*I[j])
            s=(f(1,1)-f(1,-1)-f(-1,1)+f(-1,-1))/(4*h*h)
            s2=(f(2,2)-f(2,-2)-f(-2,2)+f(-2,-2))/(16*h*h)
            D2[i,j]=D2[j,i]=(4*s-s2)/3
    # Christoffel (lower) and Riemann at x0:  R_{abcd} = 1/2(d_b d_c g_ad + d_a d_d g_bc - d_a d_c g_bd - d_b d_d g_ac) + g(GG-GG)
    Gam=np.zeros((m,m,m))  # Gam[k,a,b] lower k
    for k in range(m):
        for a in range(m):
            for b in range(m):
                Gam[k,a,b]=0.5*(D1[a][k,b]+D1[b][k,a]-D1[k][a,b])
    Ric=np.zeros((m,m))
    # Ric_{bd} = g^{ac} R_{abcd}
    T1=0.5*(np.einsum('ac,bcad->bd',Gi,D2)+np.einsum('ac,adbc->bd',Gi,D2)-np.einsum('ac,acbd->bd',Gi,D2)-np.einsum('ac,bdac->bd',Gi,D2))
    Gu=np.einsum('kl,lab->kab',Gi,Gam)
    T2=np.einsum('ac,kbc,kad->bd',Gi,Gam,Gu)-np.einsum('ac,kac,kbd->bd',Gi,Gam,Gu)
    return G0,T1+T2
def formula(n,edges):
    Q=np.zeros((n,n))
    for a,b in edges: Q[a,a]+=1;Q[b,b]+=1;Q[a,b]-=1;Q[b,a]-=1
    J=np.ones((n,n))/n; P=np.linalg.inv(Q+J)-J
    R=np.eye(n)-Q*P+0.5*Q@(P*P)@Q; Pi=np.eye(n)-J
    return Q,Pi@R@Pi
def chain(n): return n,[(i,i+1) for i in range(n-1)]
tests={'one link':(2,[(0,1)]),'chain of 3 sites':chain(3),'triangle':(3,[(0,1),(1,2),(2,0)]),'plaquette':(4,[(0,1),(1,2),(2,3),(3,0)]),'two plaquettes':(6,[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)])}
base=None
for name,(n,e) in tests.items():
    G0,Rd=ricci(n,e)
    Q,Rf=formula(n,e)
    # gauge V_root=1 : directions u with u_root=0; formula form is invariant under constants, colour diagonal
    A=Rd[0::3,0::3]; B=Rf[1:,1:]
    if base is None: base=A[0,0]/B[0,0]
    off=np.abs(Rd[0::3,1::3]).max()
    print(name,"| ratio normalisation",round(base,6),"| max |direct/base - formula| =",np.abs(A/base-B).max().round(7),"| colour off-diagonal",off.round(9))
