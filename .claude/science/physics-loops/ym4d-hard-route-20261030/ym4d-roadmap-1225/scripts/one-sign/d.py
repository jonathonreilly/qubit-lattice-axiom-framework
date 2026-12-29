# P and V for F=r^-n (n symbolic) in both shells, and the ratio on 2<=n<=4 ; then the value of G at angle (2,1).
import sympy as s
x=s.symbols('x0:4',positive=True); n=s.symbols('n',positive=True)
R2=sum(t*t for t in x); F=R2**(-n/2)
def lap(e): return sum(s.diff(e,t,2) for t in x)
def D(a,b,E): return s.diff(E,x[a],x[b])-(lap(E) if a==b else 0)
def val(e,p): return s.simplify(e.subs(dict(zip(x,p))))
q=1/s.sqrt(2); res={}
for spin in (0,2):
    # X = T11-T22 : D11-D22 = d1^2-d2^2 =: Q
    Q=lambda E: s.diff(E,x[1],2)-s.diff(E,x[2],2)
    XX=Q(Q(F))
    if spin==2:
        # sum over cd of (D_ac D_bd + D_ad D_bc)/2 contracted with diag(1,-1): D11D11 + D22D22 - 2 D12 D12
        XX=D(1,1,D(1,1,F))+D(2,2,D(2,2,F))-2*D(1,2,D(1,2,F))-XX/3
    P=s.factor(val(XX,(0,1,0,0))); V=s.factor(-val(XX,(0,q,q,0))); Z=s.factor(val(XX,(0,0,0,1)))
    res[spin]=(P,V,Z); print('spin',spin,'P',P,'| V',V,'| Z',Z); rt=s.factor(P/V); print('  P/V =',rt,' at 2,3,4,5:',[rt.subs(n,k) for k in (2,3,4,5)],' derivative zeros:',s.solve(s.numer(s.together(s.diff(rt,n))),n))
    dirv=(0,2/s.sqrt(5),1/s.sqrt(5),0); print('  G(2,1) =',s.factor(val(XX,dirv)),' check (9P-16V)/25:',s.simplify(val(XX,dirv)-(9*P-16*V)/25)==0)
    print('  (7P+Z)/V at 2,3,4:',[s.nsimplify(((7*P+Z)/V).subs(n,k)) for k in (2,3,4)])
