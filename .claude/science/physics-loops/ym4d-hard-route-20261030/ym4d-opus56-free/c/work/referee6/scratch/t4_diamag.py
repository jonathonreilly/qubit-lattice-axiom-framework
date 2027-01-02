# Lemma B.1 with a finite non-abelian group (quaternion group Q8 acting on S = Q8 by left multiplication), 2 x 2 and 2 x 3 torus (double edges for side 2)
# w(g,h) = class function of h g^-1.  Exact traces by transfer matrices (dimension 8^n1).
import random, itertools, math
random.seed(3)
els=[(1,0,0,0),(-1,0,0,0),(0,1,0,0),(0,-1,0,0),(0,0,1,0),(0,0,-1,0),(0,0,0,1),(0,0,0,-1)]
def mul(a,b):
    a0,a1,a2,a3=a;b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0)
I={e:i for i,e in enumerate(els)}
M=[[I[mul(a,b)] for b in els] for a in els]
inv=[next(j for j in range(8) if M[i][j]==0) for i in range(8)]
chi={'1':[1]*8,'i':[1,1,1,1,-1,-1,-1,-1],'j':[1,1,-1,-1,1,1,-1,-1],'k':[1,1,-1,-1,-1,-1,1,1],'2':[2,-2,0,0,0,0,0,0]}
def weight(co): return [sum(co[n]*chi[n][g] for n in chi) for g in range(8)]
def Z(wt,n0,n1,u0,u1):
    # u0[(x0,x1)] twist of the edge (x,x+e0), u1 of (x,x+e1): factor wt[ (u sigma_y) sigma_x^-1 ]
    conf=list(itertools.product(range(8),repeat=n1)); D=len(conf)
    def V(j,c):
        p=1.0
        for x in range(n1): p*=wt[M[M[u1[(j,x)]][c[(x+1)%n1]]][inv[c[x]]]]
        return p
    mats=[]
    for j in range(n0):
        vv=[V(j,c) for c in conf]
        A=[]
        for a,c in enumerate(conf):
            row=[]
            for d in conf:
                p=vv[a]
                for x in range(n1): p*=wt[M[M[u0[(j,x)]][d[x]]][inv[c[x]]]]
                row.append(p)
            A.append(row)
        mats.append(A)
    if n0==2:
        A,B=mats
        return sum(A[i][k]*B[k][i] for i in range(D) for k in range(D))
    raise
def rand_u(n0,n1): return {(i,j):random.randrange(8) for i in range(n0) for j in range(n1)}
def one(n0,n1): return {(i,j):0 for i in range(n0) for j in range(n1)}
mx=0
for t in range(8):
    co={n:random.random()*.3 for n in chi}; co['1']=1+co['2']*2+.9; co['2']=random.random()*.6
    wt=weight(co); assert min(wt)>0
    z1=Z(wt,2,2,one(2,2),one(2,2))
    for r in range(12):
        z=Z(wt,2,2,rand_u(2,2),rand_u(2,2)); mx=max(mx,z/z1)
print('w positive definite (all characters with coefficients >=0): max Z(u)/Z(1) over random u = %.5f (claim <=1)'%mx)
mx=0
for t in range(8):
    co={'1':2.2,'i':-.5*random.random(),'j':-.5*random.random(),'k':.2,'2':-.5*random.random()}
    wt=weight(co)
    if min(wt)<=0: continue
    z1=Z(wt,2,2,one(2,2),one(2,2))
    for r in range(12): mx=max(mx,Z(wt,2,2,rand_u(2,2),rand_u(2,2))/z1)
print('w NOT positive definite: max Z(u)/Z(1) = %.5f  (so (W2) is really needed for Lemma B.1)'%mx)
