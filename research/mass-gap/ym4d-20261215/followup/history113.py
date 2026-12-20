"""HP113 finite identities, no simulation. Python 3 standard library."""
from fractions import Fraction as F
from itertools import product
from math import sqrt, log


def verify_local():
    count=0
    for a,b in product(range(1,20),repeat=2):
        p=[F(a,20),1-F(a,20)]
        q=[F(b,20),1-F(b,20)]
        t=[(v-u)/(v+u) for u,v in zip(p,q)]
        d=sum((v-u)**2/(v+u)/2 for u,v in zip(p,q))
        assert sum(v*w for v,w in zip(q,t))==d
        assert sum(v*w*w for v,w in zip(q,t))<=2*d
        assert sum((u+v)*w*w/2 for u,v,w in zip(p,q,t))==d
        for u,v,w in zip(p,q,t):
            for L in [1,2,4,8,16]:
                assert log(v/u)<=2*w+4*L*w*w+max(0,log(1/u)-L)+1e-12
            for l in [2,3,10]:
                assert (w*w+(1-w*w)/l)**2<=w*w+F(1,l*l)
            count+=1
    # Using the ordinary law for the conditional drift reverses its sign.
    assert sum(u*w for u,w in zip([F(1,4),F(3,4)],[F(1,2),-F(1,2)]))<0
    print(count,'local checks, wrong-law control rejected')


def sparse(n):
    # B = 4, exact T^2 entries on one group, eps=1/16.
    size=2**n
    eps=F(1,16)
    states=range(size)
    flag=[int(i.bit_count()==1) for i in states]
    kernel=[[int(i==j)*flag[i]+(eps*(flag[i]+flag[j])+eps**2)/size
             for j in states] for i in states]
    ww=[[k*k for k in row] for row in kernel]
    rows=list(map(sum,ww))
    tr=sum(rows)
    # Hellinger moment under the joint law and the Perron top bound.
    lhs=sum(sqrt(float((ww[i][j]/tr)*(rows[i]*rows[j]/tr**2)))
            for i,j in product(states,repeat=2))
    rhs=sum(float(kernel[i][j])*sqrt(float(rows[i]*rows[j]/tr**3))
            for i,j in product(states,repeat=2))
    assert abs(lhs-rhs)<1e-12
    mean=F(0)
    # Prefixes in binary lexicographic order. Sum conditional costs exactly.
    for x,row in enumerate(ww):
        width=size
        while width>1:
            for start in range(0,size,width):
                mid=start+width//2
                end=start+width
                m=sum(row[start:end])
                p=sum(rows[start:mid])/sum(rows[start:end])
                q=sum(row[start:mid])/m
                d=(p-q)**2/((p+q)*(2-p-q))
                mean+=m*d/tr
            width//=2
    # The constant vectors on supported and unsupported words give a 2x2 block.
    top=(1+float(eps)+sqrt((1-float(eps))**2+4*float(eps)*n/size))/2
    assert rhs<=top**2/sqrt(float(tr))+1e-12
    G=log(float(tr)/top**4)
    assert mean<=3 and G>=log(n)/2
    print('n=%d, epsilon=1/16, E D %.8f, G %.8f'%(n,float(mean),G))


if __name__=='__main__':
    verify_local()
    for n in [2,3,4,5]:
        sparse(n)
    for n in [10,100,1000]:
        expected=sum(F(r,n)*(F(1,r)*F(r-1,r+1)
              +F(r-1,r)*F(1,2*r-1)) for r in range(1,n+1))
        assert expected<=2
        print('n=%d, diagonal limit E D %.8f, G %.8f'%(n,float(expected),log(n)))
