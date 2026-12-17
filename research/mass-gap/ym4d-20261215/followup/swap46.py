"""SP46 finite exact controls on projected spectra and two independent pairs."""
from fractions import Fraction as Q
from itertools import product

def test(t,rest):
    assert 0<=t<=1 and all(0<=x<=t for x in rest)
    W=sum(rest)
    H=1+t+W
    p=(1+t*t+sum(x*x for x in rest))/(H*H)
    assert p*H<=1
    residual=(1-t)**2-((2*p-1)*H*H+2*W+W**2)
    assert residual==2*sum(x*(t-x) for x in rest)>=0
    return p
for i in range(11):
    t=Q(i,10)
    assert test(t,[])==Q(1,2)+(1-t)**2/(2*(1+t)**2)
    for j,k in product(range(11),repeat=2):
        test(t,[t*j/10,t*k/10])
print("1331 ordered spectra and two-state equality passed")

# Fix L and t=1-L^{-3}. The threshold balances L^{-6}, with a
# calibrated volume L^3. Equal weights L^{-8} and L^{-10} split it.
for L in (8,16,32,64):
    t=1-Q(1,L**3)
    values=[]
    for c in (8,9,10):
        N=L**3-1
        x=Q(1,L**c)
        W=N*x
        H=1+t+W
        p=(1+t*t+N*x*x)/H**2
        assert (1-t)**2>=(2*p-1)*H**2+2*W+W**2
        if c==8:
            assert H<2 and p<Q(1,2)
        values.append(p-Q(1,2))
    assert values[0]<values[1]<0<values[2]
    print("L, scaled margins",L,*(f"{L**6*float(y):.6f}" for y in values))

# Reversible two-state half-period with eigenvalue z and nonuniform law.
pi=[Q(1,4),Q(3,4)]
z=Q(4,5)
def R(x,y):
    return (1-z)+z*(x==y)/pi[x]
H=1+z**2
read=tail=wrong=Q(0)
tau=Q(1,10)
for x,y,u,v in product(range(2),repeat=4):
    a=R(x,y)*R(u,v)
    b=R(x,v)*R(u,y)
    weight=pi[x]*pi[y]*pi[u]*pi[v]*a**2/H**2
    read+=weight*(2*a*b)/(a*a+b*b)
    tail+=weight*(b/a<tau)
    wrong+=weight # Reusing a pair gives a=b in the ratio.
assert read==(1+z**4)/H**2 and wrong==1 and wrong>read
assert 1-z**2>=tau*max(2*read**2-tail,0)/9
print("weighted swap, tail and repeated-pair read",read,tail,wrong)
