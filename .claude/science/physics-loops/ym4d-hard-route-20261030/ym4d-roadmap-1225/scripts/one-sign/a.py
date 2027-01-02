# Independent check of (1),(4),(7),(8) of 2730: every conserved, symmetric, rotation-covariant tensor pair is a sum of the two shell forms acting on arbitrary radial functions f0,f2.
import sympy as s
x=s.symbols('x0:4',real=True); r=s.symbols('r',positive=True)
R=s.sqrt(sum(t*t for t in x))
def D(a,b,F): return s.diff(F,x[a],x[b])-(sum(s.diff(F,t,2) for t in x) if a==b else 0)
def build(F,spin):
    c={}
    def DD(a,b,cc,d):
        k=(tuple(sorted((a,b))),tuple(sorted((cc,d)))); k=min(k,k[::-1])
        if k not in c: c[k]=D(*k[0],D(*k[1],F))
        return c[k]
    if spin==0: return lambda a,b,cc,d: DD(a,b,cc,d)
    return lambda a,b,cc,d: (DD(a,cc,b,d)+DD(a,d,b,cc))/2-DD(a,b,cc,d)/3
import random
def test(name,f):
    F=f(R)
    for spin in (0,2):
        G=build(F,spin); at=lambda e,p: e.subs(dict(zip(x,p)))
        def rd(e,p): return s.simplify(at(e,p))
        T0=(r,0,0,0); g=lambda *i: rd(G(*i),T0)
        X=lambda p: rd(G(1,1,1,1)-G(1,1,2,2)-G(2,2,1,1)+G(2,2,2,2),p)
        P=X((0,r,0,0)); Z=X((0,0,0,r)); V=-X((0,r/s.sqrt(2),r/s.sqrt(2),0))
        A=g(0,0,0,0); C=g(0,0,1,1); B=-g(0,1,0,1); L=A+3*C
        T=s.simplify(sum(g(a,a,b,b) for a in range(4) for b in range(4)))
        d=lambda h: -r*s.diff(h,r); H=B+A/3; W=(24*B-4*A+L)/15; I=7*P+Z-8*V; M=P+3*Z-4*V; U=P+Z-2*V
        E={'(4)':d(H)-(P+Z/2+6*B),'V=4B':V-4*B,'I':I-(s.Rational(2,3)*(d(d(A))-16*d(A)+64*A)-(T+28*L)/3),'U':U-(d(W)-8*W),'10U':10*U-I-3*M,'L':d(L)-4*L+T}
        print(name,'spin',spin,{k:s.simplify(v)==0 or abs(s.N(v.subs(r,1.3)))<1e-9 for k,v in E.items()}, 'P,Z,V at r=1.3:',[round(float(s.N(q.subs(r,1.3))),6) for q in (P,Z,V)],'15W/B,A/B',round(float(s.N((15*W/B).subs(r,1.3))),4),round(float(s.N((A/B).subs(r,1.3))),4))
test('power r^-2',lambda R:R**-2); test('power r^-5',lambda R:R**-5); test('gauss*poly',lambda R:s.exp(-R)*(1+R))
