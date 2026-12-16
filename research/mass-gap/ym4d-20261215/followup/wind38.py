"""WD38. Local identities and finite controls, no Wilson simulation."""
import math
import numpy as np


def derivatives():
    u=np.arange(1.,5.)
    u/=np.linalg.norm(u)
    I=np.eye(4)
    d1=I-np.outer(u,u)
    d2=-sum(np.einsum(s,I,u) for s in ('ij,k->ijk','ik,j->ijk','jk,i->ijk'))
    d3=-sum(np.einsum(s,I,I) for s in
            ('ij,kl->ijkl','ik,jl->ijkl','il,jk->ijkl'))
    norms=[np.sum(z*z) for z in (d1,d2,d3)]
    assert np.allclose(norms,[3,18,72])
    assert np.allclose(d1@u,0)
    for c in I:
        assert np.isclose(np.sum((c@d1)**2),1-np.dot(c,u)**2)
    print('squared derivative norms',*[int(round(t)) for t in norms])


def characters():
    theta=np.geomspace(1.e-6,math.acos(.25),5000)
    k=2*np.rint((3*math.pi/(2*theta)-1)/2)+1
    r=2*np.sin(theta/2)**2
    value=np.sin(k*theta)/(k*np.sin(theta))
    assert max(value)<-1/(8*math.pi)
    assert np.max(k*k*r)<2*math.pi**2
    print('odd character choices',len(k),'largest value %.6f'%max(value))
    for n in (4,40,40000):
        beta=1.e4*n
        q=4*beta/(4*beta+1)
        delta=n/beta
        assert (3/8)*(1-q**(2*n))>.16*delta


def time_test():
    j=np.r_[0.,np.geomspace(1.,1.e22,20000)]
    for d in np.geomspace(1.e-18,.01,40):
        err=d*math.log(math.e/d)
        rate=d*(1-err)
        assert np.max(np.abs(np.exp(j*np.log1p(-d))-np.exp(-rate*j)))<2*err
    print('relative exponent comparison checks',len(j)*40)
    for h in (1.,1.e-3,1.e-7):
        # Independent continuous-time flip processes. The neutral bit has rate h/2.
        w=h*h*1.e-4
        energies=sorted([h*int(k>7)+2*w*(k%8).bit_count() for k in range(16)])
        assert energies[8]==h
        assert energies[7]<=6.001*w
    print('neutral controls have identical winding spectra at fixed winding rate')
    for w in (1.e-10,1.e-13):
        for h in (1.,1.e-5):
            loss=[-math.expm1(-2*w*k.bit_count()) for k in range(8)]
            assert max(loss)<-math.expm1(-h)
            assert math.isclose(sum(loss),24*w,rel_tol=1.e-8)


if __name__=='__main__':
    derivatives()
    characters()
    time_test()
