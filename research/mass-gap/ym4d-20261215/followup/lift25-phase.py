"""Finite diagnostics for LP25 forward/reverse information and persistent cells."""
import math, itertools
import numpy as np

def kl(p,q):
    return sum(float(a)*(math.log(float(a))-math.log(float(b)))
               for a,b in zip(p.ravel(),q.ravel()) if a>0)

T=np.array([[.7,.2,.1],[.2,.6,.2],[.1,.2,.7]])
A=np.linalg.matrix_power(T,2)
M=np.sum(A*A)
J=A*A/M
mu=J.sum(axis=1)
U=np.outer(mu,mu)
nu=np.diag(A)/np.trace(A)
S=np.trace(A)/math.sqrt(M)
ip,im=kl(J,U),kl(U,J)
assert ip<=2*math.log(S)+1e-13
assert abs(ip-kl(J,np.outer(nu,nu))+2*kl(mu,nu))<1e-13
pairs=list(itertools.product(range(3),repeat=2))
for m in (2,3,4):
    observed=0.
    for z in itertools.product(pairs,repeat=m):
        p=math.prod(J[x,y] for x,y in z)
        L=sum(math.log(A[z[i][0],z[(i+1)%m][1]])-math.log(A[z[i][0],z[i][1]]) for i in range(m))
        observed-=p*L
    assert abs(observed-m*(ip+im)/2)<1e-13
    print('m',m,'minus mean logW',round(observed,12),'m/2 sym info',round(m*(ip+im)/2,12))
print('forward',round(ip,12),'bound',round(2*math.log(S),12),'reverse',round(im,12))
for a in (.3,.1,.03,.01):
    s=math.ceil(1/a)
    l=math.exp(-a*a*s)
    # rho extremely unequal, but not numerically underflowed in the diagnostic
    rho=math.exp(-1/a) 
    M=1+l*l
    off=rho*(1-rho)*(1-l)**2/M
    J=np.array([[(rho+(1-rho)*l)**2/M,off],[off,((1-rho)+rho*l)**2/M]])
    mu=J.sum(axis=1)
    U=np.outer(mu,mu)
    ip,im=kl(J,U),kl(U,J)
    d=2*mu[0]*mu[1]
    lower=d*math.log(1/(2*off))-math.log(2)
    assert im>=lower-1e-12
    assert abs(J.sum()-1)<1e-12
    pm=(1+l**4)/M**2
    print('rare a',a,'J off',format(2*off,'.6g'),'forward',round(ip,8),
          'reverse',round(im,8),'binary lower',round(lower,8),
          'forward D2',round(-2*math.log(pm),8))
for r,B,g in ((2,3,.8),(3,5,.9)):
    for ell in (2,20,100):
        d=1/(r+B*g**(ell-1))
        h=r*(r-1)*d*d
        # algebraically equivalent expression avoids subtraction cancellation
        e=B*g**(ell-1)/(r+B*g**(ell-1))
        lower=h*math.log(1/e)-math.log(2)
        print('phase r,B,g,ell',r,B,g,ell,'reverse lower',round(lower,8))

# One-period Cheeger obstruction on the rare-state control; all constants explicit.
for a in (.001, .0001, .00001):
    s=math.ceil(1/a)
    # use a moderate rare rho to retain positive finite IEEE arithmetic
    rho=.0001
    l=math.exp(-a*a*s)
    B=1+l*l
    delta=1-l*l
    eps=2*math.sqrt(2*delta)
    off=rho*(1-rho)*(1-l)**2/B
    J=np.array([[(rho+(1-rho)*l)**2/B,off],[off,((1-rho)+rho*l)**2/B]])
    mu=J.sum(axis=1)
    im=kl(np.outer(mu,mu),J)
    lower=max(0,1-8*eps-math.sqrt(eps))/(16*B*B)*math.log(1/eps)-math.log(2)
    assert im>=lower-1e-12
    K=math.sqrt(rho*(1-rho))*(1-l)
    assert K<=eps+1e-12
    assert off<=eps/B+1e-12
    print('one-period a',a,'eps',format(eps,'.6g'),'reverse',round(im,9),
          'coarse lower',round(lower,9))
