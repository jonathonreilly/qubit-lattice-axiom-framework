"""R25 finite exact-sum diagnostics; not a Wilson proof."""
import itertools
import math
import numpy as np

T = np.array([[0.7, .2, .1], [.2,.6,.2], [.1,.2,.7]])
A = np.linalg.matrix_power(T, 2)
M = np.trace(A @ A)
C = A @ A / M
J = A * A / M
pairs = list(itertools.product(range(3),repeat=2))
for m in (2,3,4):
    pm = np.trace(np.linalg.matrix_power(C,m))
    e1=e2=ef=ef2=0.
    for z in itertools.product(pairs,repeat=m):
        x,y=zip(*z)
        p=math.prod(J[xi,yi] for xi,yi in z)
        for d in (-1,1):
            w=math.prod(A[x[i],y[(i+d)%m]]/A[x[i],y[i]] for i in range(m))
            f=2*w/(1+w*w)
            e1+=p*w/2
            e2+=p*w*w/2
            ef+=p*f/2
            ef2+=p*f*f/2
    assert abs(e1-pm)<2e-13 and abs(ef-pm)<2e-13 and abs(e2-1)<2e-13
    assert ef2<=pm+1e-14
    print('m',m,'trace',round(pm,12),'E W^2',round(e2,12),'E F',round(ef,12),
          'relative-var W',round(e2/e1**2-1,9),'relative-var F',round(ef2/ef**2-1,9))
    rho_next=np.trace(np.linalg.matrix_power(C,m+1))/pm
    cert=(pm/rho_next**m-1)**(1/m)
    c=np.linalg.eigvalsh(C)[::-1]
    assert c[1]/c[0] <= cert + 1e-12
    print('   true c1/c0',round(c[1]/c[0],9),'certificate bound',round(cert,9))

for e in (.1,.01,.001,.0001):
    T=np.array([[1-e,e],[e,1-e]])
    t=math.ceil(1/e)
    D=np.linalg.matrix_power(T,t)
    M=np.trace(T@D)
    term=(D[0,1]/M)**2*(1-e)**4/e**2
    print('unequal arc: e',e,'one contribution to E W²',round(term,6))

for B in (2,5,10):
    qp,q=.4,.7
    m=2
    while (m+1)*math.log1p((B-1)*qp**(m-1))>math.log1p(q**m/4):
        m+=1
    x=q**m
    delta=x/(16*(3*m+1))
    rhs=(1+x/4)*(1+delta)**(m+1)/(1-delta)**m
    assert rhs <= 1+x
    print('margin power: B',B,'m',m,'relative tolerance',format(delta,'.6g'))

for L in (10,100,1000):
    omega=2*math.pi/L
    rho=math.exp(-omega)
    p2=(1-rho)**2/(1-rho**2)
    rho_aspect=math.exp(-omega*L)
    p2_aspect=(1-rho_aspect)**2/(1-rho_aspect**2)
    print('massless L',L,'omega',round(omega,9),'fixed-time purity',round(p2,9),
          'fixed-aspect purity',round(p2_aspect,9))

for l in np.linspace(-20,20,401):
    f=1/math.cosh(l)
    assert 1-f <= min(1,l*l/2)+1e-14
    for shift in (-.1,.1):
        ratio=math.cosh(l)/math.cosh(l+shift)
        assert math.exp(-abs(shift))-1e-14 <= ratio <= math.exp(abs(shift))+1e-14
print('sech bounded relative stability and covariance target control pass')
