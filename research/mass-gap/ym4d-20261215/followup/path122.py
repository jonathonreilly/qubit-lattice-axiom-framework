"""PH122 and PR122. Exact algebra checks and finite affinity controls."""
from fractions import Fraction as F
from math import sqrt, prod
from itertools import product

# Cross matrix of a pair in S^3 and the scalar sign in PR122 (5).
def mul(x,y):
    a,b,c,d=x
    w,i,j,k=y
    return (a*w-b*i-c*j-d*k,a*i+b*w+c*k-d*j,a*j-b*k+c*w+d*i,a*k+b*j-c*i+d*w)
def bar(x):
    return (x[0],-x[1],-x[2],-x[3])
def sub(x,y):
    return tuple(i-j for i,j in zip(x,y))
def dot(x,y):
    return sum(i*j for i,j in zip(x,y))
basis=[tuple(int(i==k) for i in range(4)) for k in range(4)]
qs=basis+[(F(3,5),0,F(-4,5),0),(0,F(4,5),0,F(3,5))]
wrong=0
for p,q,a,b in product(qs,repeat=4):
    delta=sub(p,mul(mul(a,q),bar(a)))
    d=sub(mul(mul(bar(p),a),q),a)
    D=[mul(mul(d,y),bar(b)) for y in basis]
    assert all(dot(x,y)==(i==j)*dot(delta,delta) for i,x in enumerate(D) for j,y in enumerate(D))
    wrong+=dot(sub(p,q),sub(p,q))!=dot(d,d)
assert wrong>0
for c,s in [(3,4),(4,3),(12,-5),(20,21)]:
    for sign in [-1,1]:
        assert mul(mul((c,-s,0,0),(c,0,s,0)),(0,0,0,sign))[0]==sign*s*s
for b in (1,2,4,8,16):
    f={u:prod(b-abs(x) for x in u) for u in product(range(-b,b+1),repeat=3)}
    m=sum(y*y for u,y in f.items() if u[2]==0)
    edges=[(y,f[u[:j]+(u[j]+1,)+u[j+1:]]) for u,y in f.items() for j in range(3) if u[j]<b]
    h=sum((a-c)**2 for a,c in edges)
    h0=sum((a-c)**2 for a,c in edges if a*c)
    assert b*h==6*m and b*h0!=6*m and 9*m==b**4*(2*b*b+1)**2
print("Quaternion defects if transport omitted:",wrong,". Five full tent energies pass.")

# Nonuniform reverse laws on three successive transitions.
# At each edge, augment the reverse conditional by a binary interior.
def kernel(z,u,v):
    return F([1,2,3,4][2*(u^z)+v],10)
for rate in [F(0),F(2,3),F(999,1000)]:
    # Base chain starts with a fair terminal row, then uses the above kernels.
    r=[[1-rate,1+rate]]
    # Kernel is doubly stochastic on the retained variables.
    for i in range(3):
        r.append([sum(kernel(z,u,v)*r[-1][u] for u,v in product(range(2),repeat=2)) for z in range(2)])
    lhs=corrected=0.0
    prob=second=F(0)
    for x in product(range(2),repeat=4):
        for v in product(range(2),repeat=3):
            a=prod(kernel(x[i+1],x[i],v[i]) for i in range(3))
            w=prod(kernel(x[i+1],x[i]^x[3],v[i]^1)/kernel(x[i+1],x[i],v[i]) for i in range(3))
            p=a*r[0][x[0]]/2
            prob+=p
            second+=p*w/r[0][x[0]]
            lhs+=float(p)*sqrt(w/r[0][x[0]])
            # Exact conditional affinities can be divided out.
            c=1.
            for i in range(3):
                z=x[i+1]
                c*=sum(sqrt(kernel(z,l,k)*r[i][l]/r[i+1][z]*kernel(z,l^x[3],k^1))
                       for l,k in product(range(2),repeat=2))
            corrected+=float(p)*sqrt(w/r[0][x[0]])/c
    assert prob==second==1
    rhs=sum(map(sqrt,r[-1]))/2
    assert lhs<rhs and abs(corrected-rhs)<1e-12
# Illegal reuse of an earlier fair bit by all three factors.
assert (sqrt(2**3)/2)>1
print("Path likelihood, conditional affinity and hidden-bit control pass.")
