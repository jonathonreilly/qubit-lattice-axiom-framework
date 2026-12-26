# one-loop (Ricci) flow of the double face, derived independently:
# S=(1/2) sum M_{yy'} int w_y.w_y', w_y = dg_y g_y^-1, gauge g_{y0}=1, P=M^-1:
# Ric = 4[ diag(1) - M o P + (1/2) M (P o P) M ],  dM/dl = -Ric/(2 pi)   (check: one site gives d beta/dl=-1/pi, O(4) model)
from math import pi
def inv(A):
    n=len(A); B=[r[:]+[float(i==j) for j in range(n)] for i,r in enumerate(A)]
    for i in range(n):
        p=max(range(i,n),key=lambda r:abs(B[r][i])); B[i],B[p]=B[p],B[i]; d=B[i][i]; B[i]=[x/d for x in B[i]]
        for r in range(n):
            if r!=i and B[r][i]!=0:
                f=B[r][i]; B[r]=[x-f*y for x,y in zip(B[r],B[i])]
    return [r[n:] for r in B]
def mm(A,B):
    Bt=list(zip(*B)); return [[sum(a*b for a,b in zip(r,c)) for c in Bt] for r in A]
def rhs(M):
    n=len(M); P=inv(M); PP=[[x*x for x in r] for r in P]; Q=mm(mm(M,PP),M)
    return [[-(2/pi)*((1.0 if i==j else 0.0)-M[i][j]*P[i][j]+0.5*Q[i][j]) for j in range(n)] for i in range(n)]
def lap(a,b):
    n=a*b; M=[[0.0]*n for _ in range(n)]
    for i in range(a):
        for j in range(b):
            y=i*b+j
            for di,dj in ((1,0),(0,1)):
                z=((i+di)%a)*b+(j+dj)%b
                M[y][y]+=1; M[z][z]+=1; M[y][z]-=1; M[z][y]-=1
    return [r[1:] for r in M[1:]]
def run(M,name):
    n=len(M); t=0.0; tr0=sum(M[i][i] for i in range(n)); st=0
    while True:
        k=rhs(M); sp=max(abs(k[i][i])/M[i][i] for i in range(n)); h=min(0.05,0.03/sp)
        a=lambda K,f:[[M[i][j]+f*K[i][j] for j in range(n)] for i in range(n)]
        k2=rhs(a(k,h/2)); k3=rhs(a(k2,h/2)); k4=rhs(a(k3,h))
        M=[[M[i][j]+h/6*(k[i][j]+2*k2[i][j]+2*k3[i][j]+k4[i][j]) for j in range(n)] for i in range(n)]; t+=h; st+=1
        tr=sum(M[i][i] for i in range(n))
        if tr<1e-3*tr0 or st>4000: break
    print(name,"stiffness vanishes at l/beta = %.3f (steps %d)"%(t,st),flush=True)
run([[1.0]],"single O(4) bond (expected pi)")
run([[2.0]],"double bond (expected 2 pi)")
run([[2.0,-1.0],[-1.0,2.0]],"triangle")
run(lap(2,2),"Y=2x2 torus")
run(lap(4,4),"Y=4x4 torus")
