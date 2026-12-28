"""Exact finite controls for local curvature and translated wells."""
from fractions import Fraction as Q
from itertools import product

def mul(i, j):
    s = 1 if i*j > 0 else -1
    a,b = abs(i), abs(j)
    if 1 in (a,b):
        return s*max(a,b)
    if a == b:
        return -s
    return s*(9-a-b)*(1 if (a,b) in ((2,3),(3,4),(4,2)) else -1)

def local():
    # Signed indices 1,i,j,k. Reverse edges act by conjugation.
    def conj(a):
        return a if abs(a)==1 else -a

    def path(p, steps):
        out=[]
        for step in steps:
            j=abs(step)-1
            q=tuple(p[i]+(1 if step>0 else -1)*(i==j) for i in range(3))
            out.append((p,q))
            p=q
        return out

    head=(1,0,0)
    first=path((0,0,0),[1])[0]
    def mirror(p):
        return (p[0],-p[1],p[2])
    def transform(edge):
        p,q=edge
        return (mirror(p),mirror(q)), (-1 if head in edge else 1)
    def key(edge):
        return tuple(sorted(edge))
    def stored(edge, val):
        return val if key(edge)==edge else conj(val)
    def assign(z, edge, val):
        assert key(edge) not in z
        z[key(edge)]=stored(edge,val)

    order=[[2], [3,1,-3,-1], [-3,2,3,-2], [-1,-2]]
    p=(1,1,0)
    arms=[path(head,order[0])] + [path(p,w) for w in order[1:]]
    z={}
    for w,initial in zip(arms,[1,2,3,1]):
        for j,e in enumerate(w):
            val=initial if not j else 1
            assign(z,e,val)
            me,sgn=transform(e)
            assign(z,me,sgn*val)
    assert len(z)==22 and key(first) not in z
    assert transform(first)==(first,-1)
    for edge,val in z.items():
        me,sgn=transform(edge)
        assert stored(me,z[key(me)])==sgn*val
    assert any(stored(transform(e)[0],z[key(transform(e)[0])]) != v
               for e,v in z.items())  # A bare reflection is insufficient.
    gradients, hs = [], []
    for i,j in product(range(2),repeat=2):
        steps=order[0]+order[1]*i+order[2]*j+order[3]
        walk=path(head,steps)
        assert walk[-1][1]==first[0]
        assert len(set(map(key,walk)))==len(walk)
        def value(a, replace=None, b=None):
            for e in walk:
                c=b if e==replace else z[key(e)]
                a=mul(a,stored(e,c))
            return a if abs(a)==1 else 0
        gradients.append([value(a) for a in range(1,5)])
        hs.append(2*sum(value(a,e,b)**2
                        for e in walk for a,b in product(range(1,5),repeat=2)))
    assert sorted(hs)==[24,56,56,88]
    for i,j in product(range(4),repeat=2):
        assert sum(a*b for a,b in zip(gradients[i],gradients[j])) == (i==j)
    for beta,t in product([7,20,700],[Q(1,2),Q(1,3),Q(7,8)]):
        curvature=sum(hs)/Q(4)+sum(beta/a-beta**2/(4*a*a) for a in [t,1-t])
        assert curvature <= 56+4*beta-2*beta**2 < 0

def wells():
    for m,t in product([1,2,113,10**6],[Q(0),Q(1,2),Q(3,5),Q(1)]):
        k=Q(1,m)
        r=1/(1+k)
        sig=1/(1/r-r)
        a=k/(2+k)
        assert (1+k)*sig-r*sig==1 and (1+k)*r*sig-sig==0
        assert (2+k)*a==k
        assert 2*sig/(2*m+1)==(1-a*a)/2>=Q(4,9)
        v=sig*((1-t)**2+t*t+2*r*t*(1-t))+t*(1-t)
        assert v==1/(1/(m+t)+1/(m+1-t))==sig+t*(1-t)*(1-r)/(1+r)
        post=1/sig+2*(1-r)**2/r
        assert Q(1,4)<=m/(sig*(2+post))<=2
        assert m*(1-r*r)>=Q(1,2)
    assert Q(1,16)>Q(1,32)
    assert Q(1,2)>Q(1,32)

def midpoint():
    # Relative masses in the Gaussian expansion at exp(2 beta z) = c.
    # Common factors of exp(-2 beta z^2) cancel.
    for a,c in product([Q(1,8),Q(1,2**40)], [Q(1),Q(1,8),Q(10)]):
        p=1/(1+a)
        flip=a/(1+a)
        W=4*p*flip
        assert W==1-(p-flip)**2
        weights=(a*c*c,a/c**2,a,a)
        center=sum(weights)/Q(2*(1+a))
        pred=(weights[0]-weights[1])/sum(weights)
        assert pred==(c-1/c)/(c+1/c)
        assert center*(1-pred**2)**2/W==(1+a)/2*(2/(c+1/c))**2

if __name__=="__main__":
    local()
    wells()
    midpoint()
    print("finite quaternion and Gaussian controls passed")
