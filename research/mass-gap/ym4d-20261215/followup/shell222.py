import numpy as np
for u in [2,3,7,15]:
    b=u+1
    N=3*b
    rho=np.exp(-.7/u)
    v=lambda j:1-rho**(2*j)
    D=lambda t,j:np.eye(N)[(t+j)%N]-rho**j*np.eye(N)[t%N]
    product=lambda t,j:np.outer(D(t,j),D(t,j))/v(j)
    Q=sum(product(t,1) for t in range(N))
    R=[Q+sum(product(t,b)-product(t+1,u) for t in range(r,N,b)) for r in range(b)]
    cov=np.linalg.inv(Q)
    assert np.allclose(D(1,u)@cov@D(1,u),v(u))
    assert np.allclose((R[0]-R[2])[:,1],rho**u*D(1,u)/v(u))
    assert min(np.linalg.eigvalsh(2*Q-R[0]))>0
    logdet=lambda x:np.linalg.slogdet(x)[1]
    for portion in (1.,.2):
        t=portion/b
        loss=(logdet((1-portion)*Q+t*sum(R))-(1-portion)*logdet(Q)-t*sum(map(logdet,R)))/2
        bound=b*t*(1-2*t)/32*(N/b)*rho**(2*u)/v(u)/np.linalg.norm(Q,2)
        print(u,portion, round(u*loss/t/N,5), round(u*bound/t/N,5))
        assert loss>bound>0
