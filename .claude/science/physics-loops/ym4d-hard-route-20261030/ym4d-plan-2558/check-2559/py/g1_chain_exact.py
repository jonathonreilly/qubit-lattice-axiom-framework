"""G1 (exact rational arithmetic). Small periodic chains with reflection positive transfer.
Fixed before the run: the script FAILS if any of the following is violated in any instance.
 (4)  S_0 = K_X(u), S_j - S_{j+1} = ||f_j - f_{j+1}||^2
 (5)  S_j <= K_X(u+2j) for every j with the mark inside (-j, L-j)
 (6)  K_{F,X}((m+1)u)^2 <= sup|F|^2 S_j whenever m u >= j and the reflected centre stays in the exterior
 (20) (1/Z) sum B_+^2 v = (1/Z) sum D_0 E (|f|^2 - P)  for every admissible move d
 and Y_n - S_n = E v >= 0, S_n = the direct two-row prediction.
u = 2 steps, so centres sit on integer rows. States are arbitrary, kernels U = M K K^T M > 0 with rationals."""
from fractions import Fraction as Fr
import random, sys
random.seed(25590)
def mul(A,B): return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
def ident(q): return [[Fr(int(i==j)) for j in range(q)] for i in range(q)]
def tr(A): return sum(A[i][i] for i in range(len(A)))
bad=0; cnt={'4a':0,'4b':0,'5':0,'6':0,'20':0,'proj':0}; strict5=0; tight6=0.0
for inst in range(36):
    q=random.choice([2,3,4]); L=random.choice([4,5,6,7])
    r=random.choice([q,max(1,q-1)])
    C=[[Fr(random.randint(1,9)) for _ in range(r)] for _ in range(q)]
    K=[[sum(x*y for x,y in zip(C[i],C[j])) for j in range(q)] for i in range(q)]
    m=[Fr(random.randint(1,7),random.randint(1,5)) for _ in range(q)]
    U=[[m[i]*K[i][j]*m[j] for j in range(q)] for i in range(q)]
    # scale to keep integers small
    s=max(max(r_) for r_ in U); U=[[x/s for x in r_] for r_ in U]
    pw=[ident(q)]
    for t in range(2*L+4*L): pw.append(mul(pw[-1],U))
    Z=tr(pw[2*L]); R=range(q)
    X=[Fr(random.randint(-6,6)) for _ in R]; F=[Fr(random.randint(-6,6)) for _ in R]
    u=2
    def Kc(A,B,s): return sum(A[y]*pw[s][y][w]*B[w]*pw[2*L-s][w][y] for y in R for w in R)/Z
    def f(j): return [[sum(pw[1+j][x][y]*X[y]*pw[L-1][y][r_] for y in R)/pw[L+j][x][r_] for r_ in R] for x in R]
    def S(j): 
        fj=f(j); return sum(pw[L+j][x][r_]*pw[L-j][r_][x]*fj[x][r_]**2 for x in R for r_ in R)/Z
    if S(0)!=Kc(X,X,u): bad+=1; print('FAIL 4a',inst)
    cnt['4a']+=1
    for j in range(0,L-1):
        a,b=f(j),f(j+1)
        d=sum(U[xp][x]*pw[L+j][x][r_]*pw[L-j-1][r_][xp]*(a[x][r_]-b[xp][r_])**2 for xp in R for x in R for r_ in R)/Z
        if S(j)-S(j+1)!=d: bad+=1; print('FAIL 4b',inst,j)
        cnt['4b']+=1
    for j in range(0,L-1):       # 1 < L-j
        if S(j)>Kc(X,X,u+2*j): bad+=1; print('FAIL 5',inst,j)
        if S(j)<Kc(X,X,u+2*j): strict5+=1
        cnt['5']+=1
        M2=max(x*x for x in F)
        mm=0
        while (2*mm+1)<=L:        # reflected centre at -(2m+1), exterior row between -L and -j
            if mm*u>=j and M2>0:
                k2=Kc(F,X,(mm+1)*u)**2
                if k2>M2*S(j): bad+=1; print('FAIL 6',inst,j,mm)
                cnt['6']+=1
                if S(j)>0: tight6=max(tight6,float(k2/(M2*S(j))))
            mm+=1
    # (20)
    for n in range(1,L-1):
        for p in range(1,L-1):
            A=[[sum(pw[p][x][y]*X[y]*pw[L-p][y][z] for y in R) for z in R] for x in R]
            D0=pw[L]; k=pw[n]; Bp=pw[L+n]; Bm=pw[L-n]; E=pw[L+2*n]
            ff=[[A[x][z]/D0[x][z] for z in R] for x in R]
            v=[[sum(D0[x][z]*k[z][r_]*ff[x][z]**2 for z in R)/Bp[x][r_]-(sum(A[x][z]*k[z][r_] for z in R)/Bp[x][r_])**2 for r_ in R] for x in R]
            Y=sum(D0[x][z]**2*ff[x][z]**2 for x in R for z in R)/Z
            Sn=sum(Bp[x][r_]*Bm[x][r_]*(sum(A[x][z]*k[z][r_] for z in R)/Bp[x][r_])**2 for x in R for r_ in R)/Z
            Ev=sum(Bp[x][r_]*Bm[x][r_]*v[x][r_] for x in R for r_ in R)/Z
            if Y-Sn!=Ev or Ev<0: bad+=1; print('FAIL proj',inst,n,p)
            cnt['proj']+=1
            lhs=sum(Bp[x][r_]**2*v[x][r_] for x in R for r_ in R)/Z
            for d in range(p+1,L-p):
                P=[[sum(pw[d-p][x][y]*X[y]*pw[2*p][y][w]*X[w]*pw[L-d-p][w][z] for y in R for w in R)/D0[x][z] for z in R] for x in R]
                rhs=sum(D0[x][z]*E[x][z]*(ff[x][z]**2-P[x][z]) for x in R for z in R)/Z
                if lhs!=rhs: bad+=1; print('FAIL 20',inst,n,p,d)
                cnt['20']+=1
print('instances 36, tests',cnt,'strict cases of (5):',strict5,'largest ratio in (6): %.6f'%tight6)
print('violations',bad)
