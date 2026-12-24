import math, itertools
def quat_mul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0)
def finish(els,mulf,htr):
    idx={e:i for i,e in enumerate(els)}
    n=len(els)
    mul=[[idx[mulf(els[i],els[j])] for j in range(n)] for i in range(n)]
    e=[i for i in range(n) if all(mul[i][j]==j for j in range(n))][0]
    inv=[mul[i].index(e) for i in range(n)]
    return n,mul,inv,e,[htr(x) for x in els]
def Q8():
    els=[]
    for i in range(4):
        for s in (1,-1):
            v=[0]*4; v[i]=s; els.append(tuple(v))
    return finish(els,quat_mul,lambda q:float(q[0]))
def S3():
    els=list(itertools.permutations(range(3)))
    def m(a,b): return tuple(a[b[i]] for i in range(3))
    def ht(p):
        f=sum(1 for i in range(3) if p[i]==i)
        return (f-1)/2.0      # half trace of the 2-dim rep
    return finish(els,m,ht)
def matmul(A,B):
    Bt=list(zip(*B))
    return [[sum(map(lambda x,y:x*y,r,c)) for c in Bt] for r in A]
def trace(A): return sum(A[i][i] for i in range(len(A)))
def matpow_trace(A,L):
    M=A
    for _ in range(L-1): M=matmul(M,A)
    return trace(M)
def jacobi(A,tol=1e-13):
    # symmetric real eigen-solver
    n=len(A); A=[r[:] for r in A]
    V=[[1.0 if i==j else 0.0 for j in range(n)] for i in range(n)]
    for sweep in range(60):
        off=sum(A[i][j]**2 for i in range(n) for j in range(i))
        if off<tol*tol: break
        for p in range(n-1):
            for q in range(p+1,n):
                if abs(A[p][q])<1e-300: continue
                th=(A[q][q]-A[p][p])/(2*A[p][q])
                t=(1 if th>=0 else -1)/(abs(th)+math.sqrt(th*th+1))
                c=1/math.sqrt(t*t+1); s=t*c
                Ap=A[p]; Aq=A[q]
                for k in range(n):
                    a=Ap[k]; b=Aq[k]; Ap[k]=c*a-s*b; Aq[k]=s*a+c*b
                for k in range(n):
                    r=A[k]; a=r[p]; b=r[q]; r[p]=c*a-s*b; r[q]=s*a+c*b
                Vp=V[p]; Vq=V[q]
                for k in range(n):
                    a=Vp[k]; b=Vq[k]; Vp[k]=c*a-s*b; Vq[k]=s*a+c*b
    ev=[A[i][i] for i in range(n)]
    o=sorted(range(n),key=lambda i:-ev[i])
    return [ev[i] for i in o],[V[i] for i in o]   # eigenvectors as rows
