# usage: python3 -I tools/check_chain.py
# Integration of a closed chain of links V_1..V_n between two given closed chains A_1..A_n, B_1..B_n (group Q_8, exact sums):
#   (1/|G|^n) sum_V prod_k w(V_k^-1 A_k V_{k+1} B_k^-1)  =  sum_r c_r^n chi_r(A_1...A_n) conj(chi_r(B_1...B_n)),
# c_r = (1/|G|) sum_g w(g) conj(chi_r(g)) / d_r, w a class function.  Used in entry (o) of section 18 (corner with beta_03, beta_13 small).
import random, itertools
random.seed(3)
# Q8 as unit quaternions (a,b,c,d)
E=[(s,0,0,0) for s in (1,-1)]+[(0,s,0,0) for s in (1,-1)]+[(0,0,s,0) for s in (1,-1)]+[(0,0,0,s) for s in (1,-1)]
def mul(x,y): return (x[0]*y[0]-x[1]*y[1]-x[2]*y[2]-x[3]*y[3], x[0]*y[1]+x[1]*y[0]+x[2]*y[3]-x[3]*y[2], x[0]*y[2]-x[1]*y[3]+x[2]*y[0]+x[3]*y[1], x[0]*y[3]+x[1]*y[2]-x[2]*y[1]+x[3]*y[0])
def inv(x): return (x[0],-x[1],-x[2],-x[3])
def ax(x): return 0 if x[0] else (1 if x[1] else (2 if x[2] else 3))
CH=[lambda x:1]                                             # trivial
CH+=[(lambda k:(lambda x: 1 if ax(x) in (0,k) else -1))(k) for k in (1,2,3)]   # three signs
CH+=[lambda x:2*x[0]]                                       # two-dimensional
D=[1,1,1,1,2]
mx=0; cases=0; mult=0
for trial in range(60):
    a=[random.random()*3 for _ in range(5)]
    cls=lambda x:(0 if x[0]==1 else 1) if x[0] else 1+ax(x)
    w=lambda x:a[cls(x)]
    c=[sum(w(g)*ch(g) for g in E)/8/d for ch,d in zip(CH,D)]
    for n in (1,2,3):
        A=[random.choice(E) for _ in range(n)]; B=[random.choice(E) for _ in range(n)]
        s=0
        for V in itertools.product(E,repeat=n):
            p=1
            for k in range(n): p*=w(mul(mul(inv(V[k]),A[k]),mul(V[(k+1)%n],inv(B[k]))))
            s+=p
        s/=8**n
        PA=(1,0,0,0); PB=(1,0,0,0)
        for k in range(n): PA=mul(PA,A[k]); PB=mul(PB,B[k])
        t=sum(c[r]**n*CH[r](PA)*CH[r](PB) for r in range(5))
        mx=max(mx,abs(s-t)/max(1e-12,abs(t))); cases+=1
        # control: wrong exponent n+1
        t2=sum(c[r]**(n+1)*CH[r](PA)*CH[r](PB) for r in range(5)); mult+=abs(s-t2)>1e-6
print("cases %d, largest relative error %.1e; control with a wrong exponent differs in %d cases"%(cases,mx,mult))
