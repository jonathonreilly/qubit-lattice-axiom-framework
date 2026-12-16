"""Finite coefficient diagnostics for ND23, not the asymptotic proof."""
import numpy as np
from scipy.special import ive, jn_zeros
from scipy.fft import dct

for dot in np.linspace(-1,1,9):
    a=np.array([1.,0.,0.,0.]);b=np.array([dot,np.sqrt(1-dot**2),0.,0.]);staples=np.array([a]*3+[b]*3)
    S=staples.sum(axis=0);r2=S@S
    assert abs(r2-18*(1+dot))<1e-12
    assert np.max(abs(staples@S-r2/6))<1e-12
print('ND23 realizable three-plus-three staple trace and scalar restriction: pass')
N=16384;theta=np.pi*(np.arange(N)+.5)/N;x=np.cos(theta)
for alpha in (.08,.5,1.5):
    c=dct(1/(x*x+alpha*alpha),type=2)/N
    for n in (1,2,5,10):
        expected=2*(-1)**n*np.exp(-2*n*np.arcsinh(alpha))/(alpha*np.sqrt(1+alpha*alpha))
        assert abs(c[2*n]-expected)<1e-10*max(1.,abs(expected))
print('ND23 exact geometric cosine coefficient of a single reciprocal: pass')
zeros=jn_zeros(1,128)
for beta in (2.,6.,12.,24.):
    r=6*abs(x);t=beta*r;m=np.divide(ive(2,t),ive(1,t))
    B=beta*(1-r*m/6);c=dct(B,type=2)/N
    a=zeros/(6*beta)
    for n in (1,2,5,10,20):
        full=abs(c[2*n]);partial=(2/3)*sum(a/np.sqrt(1+a*a)*np.exp(-2*n*np.arcsinh(a)))
        first=(2/3)*a[0]/np.sqrt(1+a[0]**2)*np.exp(-2*n*np.arcsinh(a[0]))
        assert (-1)**n*c[2*n]>=-1e-12
        assert full+1e-11>=partial>=first-1e-15
        lower=(zeros[0]/(9*beta*np.sqrt(1+a[0]**2)))*np.exp(-n*zeros[0]/(3*beta))
        assert full+1e-11>=lower
print('ND23 same-sign Bessel-pole expansion and first-pole degree obstruction on finite modes: pass')
