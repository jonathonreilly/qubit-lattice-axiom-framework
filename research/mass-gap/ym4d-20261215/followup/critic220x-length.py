"""PL220x finite symbolic controls, Python 3 with SymPy."""
from functools import cache
from itertools import product
from sympy import Matrix, Rational, Symbol, expand, diag, eye, kronecker_product
from sympy import diff

def radial_checks():
    h=Symbol("h")
    b=Symbol("b",positive=True)
    # Direct differentiation of C times a polynomial, with C=exp(-h).
    def radial(p):
        return expand(-(2*h-h*h/b)*(diff(p,h,2)-2*diff(p,h)+p)
                      -3*(1-h/b)*(diff(p,h)-p))
    q=1-h/b
    assert expand(radial(1)-(3*q-b*(1-q*q)))==0
    assert radial(1).subs(h,0)==3
    for j in range(8):
        y= -j*(2*j+1)*h**(j-1)+(4*j+3+j*(j+2)/b)*h**j
        y+= -(2+(2*j+3)/b)*h**(j+1)+h**(j+2)/b
        assert expand(radial(h**j)-y)==0
    # Truncate by rises only. Residual is a separate polynomial in h.
    for beta in (5,31):
        @cache
        def walk(k,n):
            if k==0:
                return h**0,0*h
            if n==0:
                return 0*h,h**k
            j=k-1
            den=2+Rational(2*j+3,beta)
            lo=walk(k-1,n)
            deep=walk(k-2,n) if k>=2 else (0*h,0*h)
            up=walk(k+1,n-1)
            d=4*j+3+Rational(j*(j+2),beta)
            return tuple(expand((d*lo[i]-radial(lo[i]).subs(b,beta)
                                -j*(2*j+1)*deep[i]+up[i]/beta)/den)
                         for i in range(2))
        for k,n in product((1,2),range(1,5)):
            main,residual=walk(k,n)
            assert expand(main+residual-h**k)==0
            assert expand(main-h**k)!=0

def transfer_checks():
    # Two links interact in D. The third is disjoint from either.
    bits=list(product((0,1),repeat=3))
    c=Matrix([[2,1],[1,2]])
    L=Matrix([[1,-1],[-1,1]])
    def embed(a,j):
        return kronecker_product(*(a if k==j else eye(2) for k in range(3)))
    A=kronecker_product(c,c,c)
    C=A*A
    D=diag(*[(2+x+2*y+4*x*y)*(2+z) for x,y,z in bits])
    T=D*C*D
    n=6
    Z=(T**n).trace()
    def read(B,w):
        return (B*T**(n-w)).trace()/Z
    def mark(B,F):
        return B.multiply_elementwise(F)
    H=[]
    K=[]
    for j in range(3):
        P=embed(L,j)
        H.append((P*C).multiply_elementwise(C.applyfunc(lambda x:1/x)))
        K.append(D.inv()*P*D-D*P*D.inv())
        assert K[-1].T==-K[-1]
        S=mark(T,H[-1])
        assert S*T-T*S==T*K[-1]*T
    def crossing(i,j):
        S,R=mark(T,H[i]),mark(T,H[j])
        B=mark(S,H[j])
        return B*T+T*B-S*R-R*S
    assert crossing(0,2)==T*K[0]*K[2]*T
    assert crossing(0,1)!=T*K[0]*K[1]*T
    assert crossing(0,0)!=T*K[0]*K[0]*T
    d=-read(T*K[0]**2*T,2)
    raw=read(crossing(0,0),2)
    assert d>0 and raw>0
    J=T*K[0]*T
    for sign in (-1,1):
        actual=2*raw+2*sign*read(J*J,4)
        assert 0<=actual<=2*(raw+d)
    # Tangential marks. Here even the two interacting locations are allowed.
    M=[embed(diag(0,1),i) for i in range(2)]
    diffs=[Matrix(8,8,lambda i,j:m[i,i]-m[j,j]) for m in M]
    skew=[A.inv()*(m*C-C*m)*A.inv() for m in M]
    prices=[]
    for i in range(2):
        Q=C.inv()*M[i]*C-M[i]
        assert skew[i]*A==A*Q
        assert mark(T,diffs[i])==D*A*skew[i]*A*D
        prices.append(-read(D*A*skew[i]**2*A*D,1))
    cross=mark(mark(T,diffs[0]),diffs[1])
    assert cross==D*A*skew[0]*skew[1]*A*D
    rawsum=sum(read(mark(mark(T,u),u),1) for u in diffs)
    assert read(cross,1)!=0
    actual=rawsum+2*abs(read(cross,1))
    assert rawsum<actual<=rawsum+sum(prices)

def tree_check(periods,reverse):
    points=list(product(*(range(n) for n in periods)))
    def move(x,i,k):
        return x[:i]+((x[i]+k)%periods[i],)+x[i+1:]
    trees={(x,i) for i in range(4) for x in points
           if not any(x[i+1:]) and x[i]<periods[i]-1}
    assert len(trees)==len(points)-1
    given=trees|{(move((0,0,0,0),i,-1),i) for i in range(4)}
    squares=set()
    for i in (range(3,-1,-1) if reverse else range(4)):
        targets=sorted((bool(any(x[i+1:])),sum(x[i+1:]) if any(x[i+1:])
                        else sum(x[:i]),x) for x in points if (x,i) not in given)
        for later,_,x in targets:
            axes=range(i+1,4) if later else range(i)
            j=max(a for a in axes if x[a])
            base=move(x,j,-1)
            face=(base,min(i,j),max(i,j))
            assert face not in squares
            squares.add(face)
            square={(base,i),(base,j),(move(base,i,1),j),(move(base,j,1),i)}
            if square-given!={(x,i)}:
                return False
            given.add((x,i))
    assert len(squares)==3*len(points)-3
    assert len(given)==4*len(points)
    return True

if __name__=="__main__":
    radial_checks()
    transfer_checks()
    for sides in ((2,2,2,2),(3,4,5,6),(8,9,10,11)):
        assert tree_check(sides,False)
        assert not tree_check(sides,True)
    print("PL220x recurrence, walks, skew, contact and torus tree controls passed")
