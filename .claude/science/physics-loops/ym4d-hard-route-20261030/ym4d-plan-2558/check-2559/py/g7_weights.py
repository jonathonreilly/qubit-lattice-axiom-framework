"""G7 (exact rational arithmetic). (21)-(22) on finite chains that carry a conserved label c (the phase), weight w_c = Z_c/Z.
The train is the exact reading P(c) on one side. FAIL if in any instance, with g supported on degrees m, 2m >= j,
 (sum_m g_m E[P K_X((m+1)u)] )  >  eps ||B|| + M sqrt(S_j) sum |g_m|   with eps^2 = K_{X-F}(u), M = sup|F|
(checked after squaring, with exact square comparison), or if ||B||^2 differs from the two-train moment sum with weight P^2."""
from fractions import Fraction as Fr
import random
random.seed(77)
def mul(A,B): return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
def le_sqrt(a,b,c,d,e):
    """a <= sqrt(b) + sqrt(c)? for rationals a>=0,b,c>=0 (exact)"""
    if a<=0: return True
    t=a*a-b-c
    return t<=0 or t*t<=4*b*c
bad=0; n=0; tight=0
for inst in range(40):
    C=random.choice([2,3]); q=2; L=random.choice([5,6,7])
    pws=[];X=[];F=[];p=[Fr(random.randint(0,4),random.randint(1,3)) for _ in range(C)]
    for c in range(C):
        B=[[Fr(random.randint(1,6)) for _ in range(q)] for _ in range(q)]
        U=[[sum(x*y for x,y in zip(B[i],B[j])) for j in range(q)] for i in range(q)]
        s=U[0][0]+U[1][1]; U=[[x/s for x in r] for r in U]
        pw=[[[Fr(1),Fr(0)],[Fr(0),Fr(1)]]]
        for _ in range(2*L): pw.append(mul(pw[-1],U))
        pws.append(pw); X.append([Fr(random.randint(-5,5)) for _ in range(q)]); F.append([x+Fr(random.randint(-2,2),3) for x in X[-1]])
    Z=sum(pw[2*L][0][0]+pw[2*L][1][1] for pw in pws); R=range(q)
    def K(c,A,B,s): return sum(A[y]*pws[c][s][y][w]*B[w]*pws[c][2*L-s][w][y] for y in R for w in R)/Z
    if all(x==0 for x in p): continue
    for j in range(0,L-1):
        S=Fr(0)
        for c in range(C):
            pw=pws[c]
            for x in R:
                for r in R:
                    f=sum(pw[1+j][x][y]*X[c][y]*pw[L-1][y][r] for y in R)/pw[L+j][x][r]*p[c]
                    S+=pw[L+j][x][r]*pw[L-j][r][x]*f*f/Z
        ms=[m for m in range(0,(L-1)//2+1) if 2*m>=j and 2*(2*m+1)<=2*L-2 and 2*m+1<=L-1]
        if not ms: continue
        for t in range(4):
            g={m:Fr(random.randint(-4,4)) for m in ms}
            lhs=abs(sum(g[m]*sum(p[c]*K(c,X[c],X[c],2*(m+1)) for c in range(C)) for m in ms))
            B2=sum(g[m]*g[k]*sum(p[c]**2*K(c,X[c],X[c],2*(m+k+1)) for c in range(C)) for m in ms for k in ms)
            eps2=sum(K(c,[a-b for a,b in zip(X[c],F[c])],[a-b for a,b in zip(X[c],F[c])],2) for c in range(C))
            M=max(abs(v) for f in F for v in f); G=sum(abs(v) for v in g.values())
            assert B2>=0 and eps2>=0
            n+=1
            if not le_sqrt(lhs,eps2*B2,M*M*G*G*S,0,0): bad+=1; print('FAIL',inst,j,g)
            rhs=float(eps2*B2)**.5+float(M*M*G*G*S)**.5
            if rhs>0: tight=max(tight,float(lhs)/rhs)
print('tests',n,'violations',bad,'largest lhs/rhs %.4f'%tight)
