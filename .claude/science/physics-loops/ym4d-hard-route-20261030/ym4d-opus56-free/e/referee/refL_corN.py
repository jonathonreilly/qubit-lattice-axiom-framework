# Referee L: test of the claim in Corollary N:  sum_{j<=q}(1-w_{0,j}) <= 2 sum_{j<=q}(1-w_{chi,j})  on random positive semidefinite, entrywise nonnegative kernels
# that commute with a finite abelian group H of permutations (H = Z_2 or Z_3), top eigenvalue 1. For Z_3 complex characters are handled through the real pair (cos, sin).
import random, math
random.seed(20261223)
def jacobi(A):
    n=len(A); A=[r[:] for r in A]
    for sweep in range(60):
        off=sum(A[i][j]**2 for i in range(n) for j in range(i))
        if off<1e-26*(1e-300+sum(A[i][i]**2 for i in range(n))): break
        for p in range(n-1):
            for q in range(p+1,n):
                if abs(A[p][q])<1e-300: continue
                th=(A[q][q]-A[p][p])/(2*A[p][q]); t=(1 if th>=0 else -1)/(abs(th)+math.sqrt(th*th+1)); c=1/math.sqrt(t*t+1); s=t*c
                for k in range(n):
                    a,b=A[k][p],A[k][q]; A[k][p],A[k][q]=c*a-s*b,s*a+c*b
                for k in range(n):
                    a,b=A[p][k],A[q][k]; A[p][k],A[q][k]=c*a-s*b,s*a+c*b
    return sorted((A[i][i] for i in range(n)),reverse=True)
def sub(K,V):  # compression to orthonormal list V
    n=len(K); KV=[[sum(K[i][j]*v[j] for j in range(n)) for i in range(n)] for v in V]
    return [[sum(V[a][i]*KV[b][i] for i in range(n)) for b in range(len(V))] for a in range(len(V))]
viol=0;tests=0;tight=9;cases=0
for case in range(2500):
    order=2 if random.random()<0.7 else 3
    orbits=random.randint(1,3 if order==3 else 4); fixed=random.randint(0,2)
    n=order*orbits+fixed
    m=random.randint(1,n+2); spread=random.choice([0.5,2,6,12])
    # factors b_k(x) >= 0, then symmetrize over H
    K=[[0.0]*n for _ in range(n)]
    def g(x,s): return x if x>=order*orbits else order*(x//order)+((x%order)+s)%order
    for k in range(m):
        b=[math.exp(-spread*random.random()) if random.random()<0.8 else 0.0 for _ in range(n)]
        for s in range(order):
            bs=[b[g(x,s)] for x in range(n)]
            for i in range(n):
                if bs[i]:
                    for j in range(n): K[i][j]+=bs[i]*bs[j]
    if random.random()<0.5:
        for i in range(n): K[i][i]+=0  # leave
        d=[math.exp(-spread*random.random()) for _ in range(orbits+fixed)]
        for i in range(n): K[i][i]+=d[i//order if i<order*orbits else orbits+i-order*orbits]*random.choice([0,1])*0+ (d[i//order if i<order*orbits else orbits+i-order*orbits] if case%3==0 else 0)
    # invariant vectors, and one real vector per orbit for each nontrivial character (order 2) or the two dimensional real space (order 3)
    inv=[];chi=[]
    for o in range(orbits):
        v=[0.0]*n
        for s in range(order): v[order*o+s]=1/math.sqrt(order)
        inv.append(v)
        if order==2:
            v=[0.0]*n; v[2*o]=1/math.sqrt(2); v[2*o+1]=-1/math.sqrt(2); chi.append(v)
        else:
            v=[0.0]*n; u=[0.0]*n
            for s in range(3): v[3*o+s]=math.sqrt(2/3)*math.cos(2*math.pi*s/3); u[3*o+s]=math.sqrt(2/3)*math.sin(2*math.pi*s/3)
            chi.append(v); chi.append(u)
    for f in range(fixed):
        v=[0.0]*n; v[order*orbits+f]=1.0; inv.append(v)
    e0=jacobi(sub(K,inv)); e1=jacobi(sub(K,chi))
    top=e0[0]
    if top<=0: continue
    if order==3: e1=e1[::2]        # each complex character sees every eigenvalue once
    w0=[max(x,0)/top for x in e0]; w1=[max(x,0)/top for x in e1]
    if w1[0]>1+1e-10: print('top not invariant?',case,w1[0])
    L=max(len(w0),len(w1))+1; w0+= [0.0]*(L-len(w0)); w1+=[0.0]*(L-len(w1)); cases+=1
    for q in range(1,L+1):
        a=sum(1-x for x in w0[:q]); b=sum(1-x for x in w1[:q]); tests+=1
        if a>2*b+1e-9: viol+=1; print('VIOLATION',case,order,q,a,b)
        if b>1e-7: tight=min(tight,(2*b-a)/(2*b))
print('kernels %d, tests %d, violations %d, smallest relative slack (2b-a)/(2b) = %.4f'%(cases,tests,viol,tight))
