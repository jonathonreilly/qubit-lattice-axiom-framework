"""Finite diagnostics for SU38. Deterministic, standard library only."""
import math
from itertools import product


def qmul(a,b):
    w,x,y,z=a
    r,s,t,u=b
    return (w*r-x*s-y*t-z*u,w*s+x*r+y*u-z*t,w*t-x*u+y*r+z*s,w*u+x*t-y*s+z*r)


def inv(q):
    w,x,y,z=q
    return w,-x,-y,-z


def norm2(q):
    return sum(x*x for x in q)


def delta(a,b):
    return tuple(x-y for x,y in zip(a,b))


def qpow(q,n):
    x=(1.,0.,0.,0.)
    for _ in range(n):
        x=qmul(x,q)
    return x


def unit(i):
    x=tuple(math.cos((i+1.7)*(j+1.2)) for j in range(4))
    return tuple(t/math.sqrt(norm2(x)) for t in x)


def gauge():
    # Compare the recursion with four ordered links and their inverses.
    X=[unit(2),unit(3),inv(unit(4)),inv(unit(5))]
    I=(1.,0.,0.,0.)
    H=I
    for q in X:
        H=qmul(H,q)
    t=math.acos(H[0])
    h=(math.cos(t/len(X)),)+tuple(x*math.sin(t/len(X))/math.sin(t) for x in H[1:])
    g=I
    for q in X:
        next_g=qmul(qmul(inv(h),g),q)
        assert norm2(delta(qmul(qmul(g,q),inv(next_g)),h))<1.e-27
        g=next_g
    assert norm2(delta(g,I))<1.e-27
    assert norm2(delta(qpow(h,4),H))<1.e-27


def mixture(theta,p,z):
    # Independent integration over relative angle cosine, uniform on [-1,1].
    r=z*p*(1-math.cos(theta/p))**2
    b=z*p*math.sin(theta/p)**2
    n=4096
    chi=sum(math.expm1(r+b*(2*i+1-n)/n) for i in range(n))/n
    exact=math.exp(r)*math.sinh(b)/b-1
    assert abs(chi-exact)<1.e-7*max(1,exact)
    return exact,math.expm1(r+b)



def tiny_snr():
    # A four-element subgroup of SU(2), a four-cycle and vertex gauges.
    # With the last edge removed, every open forest is Haar on this subgroup.
    roots=((1,0),(0,1),(-1,0),(0,-1))
    acc={}
    for hol,sign in [(0,-1),(1,1)]:
        for choice in product(range(4),repeat=3):
            b=(0,)+choice+(0,)
            row=[roots[(b[i]-b[i+1]+(hol if i==3 else 0))%4] for i in range(4)]
            for degree in range(1,5):
                for edges in product(range(4),repeat=degree):
                    # The real coordinate monomial tests each degree.
                    val=math.prod(row[i][0] for i in edges)
                    acc[edges]=acc.get(edges,0)+sign*val
    assert all(v==0 for key,v in acc.items() if len(set(key))<4)
    assert acc[(0,1,2,3)]!=0
    print('four-cycle gauge moment differences through degree 3 vanish, degree 4 =',
          acc[(0,1,2,3)]/64)


def main():
    gauge()
    tiny_snr()
    for p,z,t in product((4,16,64),(1,3,10),(0.01,0.1,1.,math.pi)):
        s=z*4*math.sin(t/2)**2/p
        if s<=1:
            mix,raw=mixture(t,p,z)
            assert 0<=mix<=32*s*s and mix<raw
    a,b=mixture(0.04,8,3)
    c,d=mixture(0.02,8,3)
    assert 15.9<a/c<16.1 and 3.9<b/d<4.1
    print('gauge recursion OK, likelihood ratios for doubled angle %.4f (mixed) %.4f (fixed axis)'%(a/c,b/d))
    for m in [16,256,4096]:
        v=m**0.75
        charge=((m/v)**4*v/m**2)**2
        assert abs(charge*m**0.5-1)<1e-10
    print('subdivision squared cost times sqrt(m) = 1 (pure powers)')
    # A common one-time fair variable fails to expose the slow sign in either model.
    # Pair response after conditioning on a sign chain with transition rate h/2,
    # visible flip rate (2 + rho z)/2. In {1,z}, generator [[2,rho],[rho,2+h]].
    def slow(h,rho):
        r=math.hypot(h/2,rho)
        return -math.exp(-2-h/2)*rho*math.sinh(r)/r
    assert slow(0.25,0)==0 and slow(0.25,0.1)<0
    h=0.25
    assert math.exp(-h)<.8
    def massless(t):
        return sum((2.**-j*slow(2.**-j,.1))**2*math.exp(-t*2.**-j)
                   for j in range(1,60))
    q=[massless(t+1)/massless(t) for t in [1,100,10000]]
    assert q[0]<q[1]<q[2] and q[2]>.999
    print('isolated return %.6f, dyadic positive mixture ratios'%math.exp(-h),*(f'{x:.6f}' for x in q))
    print('fixed-axis perturbation and hidden sign controls OK')


if __name__=='__main__':
    main()


def exchange_test():
    # Two overlapping boxes in a strip, with shared edges split at contacts.
    # Sort all possible weights on a small multicycle graph, including ties.
    edges=[(0,1),(1,2),(2,3),(3,0),(1,4),(4,5),(5,2)]
    count=0
    for weights in product((1,2,3),repeat=len(edges)):
        parts=list(range(6))
        forest=[[] for _ in parts]
        for w,(a,b) in sorted(zip(weights,edges)):
            u,v=parts[a],parts[b]
            if u!=v:
                parts=[u if h==v else h for h in parts]
                forest[a].append((b,w))
                forest[b].append((a,w))
            else:
                seen={a:0}
                todo=[a]
                while todo:
                    c=todo.pop()
                    for x,p in forest[c]:
                        if x not in seen:
                            seen[x]=max(seen[c],p)
                            todo.append(x)
                assert seen[b]<=w
                count+=1
    print('shared-edge forest cycle exchange checks',count)


if __name__=='__main__':
    exchange_test()
