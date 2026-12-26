"""ML212c. Finite Gaussian channel and sine localization tests."""
import numpy as np
from math import pi
rng=np.random.default_rng(517)
for N in (4,16,31):
    # Scalar Markov chain with neighboring precision -beta.
    beta=1.5
    rho=.76
    C=rho**abs(np.subtract.outer(np.arange(N+1),np.arange(N+1)))
    C/=beta*(1/rho-rho)
    cov=np.eye(2*N+1)
    cov[:N+1,:N+1]=C
    v=np.r_[rng.normal(size=N+1),np.zeros(N)]
    P=[]
    for j in range(N):
        def project(u):
            obs=np.eye(2*N+1)[list(range(j+1))+list(range(N+1,N+1+j))]
            z=np.zeros(2*N+1)
            z[j],z[j+1],z[N+1+j]=1-u,u,np.sqrt(u*(1-u)/beta)
            obs=np.vstack([obs,z])
            a=np.linalg.solve(obs@cov@obs.T,obs@cov@v)
            f=a@obs
            return f,f@cov@f,a[-1]**2
        u=rng.uniform(.2,.8)
        h,p,g=project(u)
        e=1.e-5
        assert np.isclose(beta*(project(u+e)[1]-project(u-e)[1])/(2*e),g,atol=1.e-6)
        P.append(h)
    D=np.diff(np.vstack([np.zeros_like(v),P,v]),axis=0)
    assert np.allclose(D@cov@D.T,np.diag(np.diag(D@cov@D.T)))
    Q=(D*np.r_[np.ones(N+1),88*beta*np.ones(N)])@D.T
    assert np.max(abs(np.triu(Q,3)))<1.e-8
    for n in (2,5,9):
        w=np.sqrt(2/(n+1))*np.sin(np.arange(1,n+1)*pi/(n+1))
        A=np.array([np.pad(w,(N,N))[N+i:N+i+N+1] for i in range(-N,n)])
        assert np.allclose(np.diag(A.T@A),1)
        assert abs(np.sum((A.T@A)*Q)-Q.sum())<=5*pi**2*np.trace(Q)/(n+1)**2
from fractions import Fraction
u=[Fraction(2*j+1,256) for j in range(128)]
c=sum(1/(1+86*z-74*z*z) for z in u)/128
assert c>Fraction(726,10000)
assert (22/7)**2*(2/.0726+np.sqrt(176/.0726))<760
print("Gaussian prediction, bandwidth, sine and coefficient consistent.")
