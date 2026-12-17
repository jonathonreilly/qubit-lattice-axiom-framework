"""BS56. Finite thermal controls, no Wilson trajectory used."""
import numpy as np
from numpy.linalg import matrix_power as power, eigvalsh, norm
from itertools import product

rng = np.random.default_rng(55610)


def scores(P):
    assert abs(P.sum()-1)<1.e-11
    plus = np.einsum('ij,kl->ikjl',P,P)
    minus = plus.swapaxes(2,3)
    both = plus+minus
    f = np.divide(plus-minus,both,out=np.zeros_like(plus),where=both!=0)
    D = np.sum(both*f*f)/2
    aff = np.sum(np.sqrt(plus*minus))
    Q = np.sqrt(P)
    assert abs(aff - np.trace(power(Q@Q.T,2))) < 1.e-11
    assert 1-aff-1.e-11 <= D <= 2*(1-aff)+1.e-11
    assert aff <= norm(Q,2)**2 + 1.e-11
    # Average of signs from two conditionally independent draws.
    assert abs(np.sum(both*((1+f)**2+(1-f)**2-2*(1-f*f)))/8-D)<1.e-11
    return D,aff


def osc(A):
    L=np.log(A)
    return max(np.ptp(u-v) for u in L for v in L)


def finite_switch():
    # Two different disclosed middle observations, one with erasure.
    n = 4
    X = np.eye(n)+rng.random((n,n))*.1
    T = X@X.T
    T /= eigvalsh(T)[-1]
    def observe(left,right,e):
        return [power(T,left) @ np.diag((1-e)*np.eye(n)[i]+e/n) @ power(T,right)
                for i in range(n)]
    A = observe(1,2,.007)
    B = observe(3,1,.013)
    L1,L2,d1,d2 = 3,4,2,1
    M = L1+L2+d1+d2
    G,F = power(T,d1),power(T,d2)
    def heat(t):
        return np.trace(power(T,t))
    def row(a,b):
        return a@G@b@F
    P=np.array([[np.trace(row(a,b)) for b in B] for a in A])/heat(M)
    D,aff = scores(P)
    a0=(max(map(osc,A))+max(map(osc,B)))/2
    assert 1-D<=np.exp(2*a0)*heat(2*M)/heat(M)**2
    assert 1-D<=np.exp(a0)/heat(M)
    assert D<=4*(heat(2*d1)+heat(2*d2)-2)
    # Exact entrywise switch inequality on r=2,3, with r directed kernels.
    # Products of unnormalized short traces must be compared with BOTH long traces.
    for r in (2,3):
        vals = []
        for w in product(range(n),repeat=r):
            for z in product(range(n),repeat=r):
                fwd = [row(A[w[i]],B[z[i]]) for i in range(r)]
                rev = [row(A[w[(i+1)%r]],B[z[i]]) for i in reversed(range(r))]
                def tr(xs):
                    res=np.eye(n)
                    for x in xs:
                        res=res@x
                    return np.trace(res)
                short = np.prod([np.trace(x) for x in fwd+rev])
                a = sum(osc(A[k]) for k in w)+sum(osc(B[k]) for k in z)
                crossed = tr(fwd)*tr(rev)
                assert short <= np.exp(a)*crossed*(1+1.e-11)
                vals.append((short,tr(fwd),tr(rev)))
        q = np.array(vals)
        assert np.max(abs(q[:,1:].sum(axis=0)-heat(M*r)))<1.e-10
        assert abs(np.sqrt(q[:,0]).sum()/heat(M)**r-np.trace(
            power(np.sqrt(P)@np.sqrt(P).T,r)))<1.e-10
    print('all 4352 two- and three-record cyclic switches passed')
    print('unequal observation channels and durations, D and affinity',format(D,'.9g'),format(aff,'.9g'))


def negative():
    for eps in (.5,.0001,1.e-10):
        pi=np.array([1-eps,eps])
        t=.999
        K=t*np.eye(2)+(1-t)*pi[None,:]
        P=K*K.T/(1+t*t)
        D,aff=scores(P)
        miss=scores(pi[:,None]*K)[0]
        a,b=P[0,0]*P[1,1],P[1,0]*P[0,1]
        assert abs(aff-(1+t**4)/(1+t*t)**2)<1.e-10
        assert abs(D-2*(a-b)**2/(a+b)) < 1.e-12
        assert miss<=2*eps+1.e-12
        print('bit pi, thermal D, stationary D',eps,format(D,'.9g'),format(miss,'.9g'))
    for d in (2,5,8):
        assert abs(scores(np.eye(d)/d)[0]-(1-1/d))<1.e-11
    s=.001
    for d in (10,1000,100000):
        L=1000000
        heat=1+(d-1)*(s/(d+s))**(1+4/L)
        assert np.log(heat) < np.log(1+s)
        assert np.log(heat) > 2*np.log(1+s)**2
        print('sharpness d, log heat / cost',d,format(np.log(heat)/np.log(1+s),'.9g'))
    print('oscillator minimum D',format(1-np.tanh(.25),'.9g'))


finite_switch()
negative()

# Double traces miss orientation, even for unit pure-imaginary transports.
def mul(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],
                 a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]


i,j,k=np.eye(4)[1:]
for x in (i,j):
    assert mul(x,k)[0]==mul(x,-k)[0]
assert mul(mul(i,j),k)[0]==-1 and mul(mul(i,j),-k)[0]==1
print('triple half trace detects orientation missed by the doubles')
