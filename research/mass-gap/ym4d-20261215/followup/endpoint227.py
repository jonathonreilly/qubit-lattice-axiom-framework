"""EO227 exact controls on one square. Python 3 only."""
from fractions import Fraction as Q


def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)


def bar(x):
    return (x[0], *(-a for a in x[1:]))


def plus(x,y):
    return tuple(a+b for a,b in zip(x,y))


def minus(x,y):
    return tuple(a-b for a,b in zip(x,y))


def sq(x):
    return sum(a*a for a in x)


def unit(j):
    v=(j,1-j,j*j+1)
    h=sq(v)
    return tuple(Q(a,1+h) for a in (1-h,*(2*i for i in v)))


def detail(x,y,v):
    w=[]
    for j in range(4):
        k=(j-1)%4
        # Outgoing rays from vertex j to j-1 and j+1 respectively.
        w.append((mul(bar(x[k]),v[k]),mul(x[j],bar(v[j]))))
    rest=0
    corner=[]
    for j,(a,b) in enumerate(w):
        # Each used ray pairs against four missing ones.
        rest+=4*(sq(a)+sq(b))+sq(plus(a,b))
        k=(j-1)%4
        if j<2:
            corner.append(mul(mul(x[k],minus(b,a)),y[j]))
        else:
            corner.append(mul(mul(bar(x[j]),minus(a,b)),bar(y[k])))
    main=0
    for j in (0,1):
        main+=sq(minus(corner[j],corner[j+2]))/2
        rest+=sq(plus(corner[j],corner[j+2]))/2
    assert main+rest == 12*sum(map(sq,v))
    return main,rest,corner,w


x=[unit(i) for i in range(4)]
y=[unit(i+4) for i in range(4)]
h=[minus(q,p) for p,q in zip(x,y)]
d2,rest,c,w=detail(x,y,h)
for j in (0,1):
    k=(j-1)%4
    assert c[j]==minus(mul(x[k],x[j]),mul(y[k],y[j]))
    k=j+2
    assert c[k]==minus(bar(mul(x[k-1],x[k])),bar(mul(y[k-1],y[k])))
vertex=sum(sq(plus(*a)) for a in w)
assert rest>=vertex>=sum(sq(b)**2 for b in h)/2>0
assert d2+rest-vertex != 12*sum(map(sq,h))
v=[(i+1,-1,4,i*i) for i in range(4)]
detail(x,y,v)
detail(x,x,v)
print("corner orientations, arbitrary vectors, square decomposition and vertex defect")
