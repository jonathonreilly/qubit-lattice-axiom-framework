# doubling inequality p(2m) <= 42.8 p(m)^2 (if p(m)<=1/46) in exactly solvable arrays with (Z),(T):
# product of free lattice scalars (any masses, multiplicities) times a sum of "vacua" exp(-V f_a)
import numpy as np, random, math
def g_scalar(n,w,M2):
    ks=[4*np.sin(np.pi*np.arange(L)/L)**2 for L in w]
    k3=ks[0][:,None,None]+ks[1][None,:,None]+ks[2][None,None,:]
    om=np.arccosh(1+(M2+k3)/2)
    return -np.log1p(-np.exp(-n*om)).sum()
def g(n,w,model):
    s=sum(c*g_scalar(n,w,M2) for M2,c in model['s'])
    V=n*w[0]*w[1]*w[2]
    s+=math.log1p(sum(math.exp(-V*d) for d in model['v']))
    return s
def p(m,model):
    w=(2*m,)*3
    return 2*g(m,w,model)-g(2*m,w,model)
random.seed(3); worst=0; cnt=0; tried=0
while cnt<400 and tried<6000:
    tried+=1
    m=random.choice([1,2,3,4,5,6])
    model={'s':[(10**random.uniform(-1.3,1.2),random.choice([1,1,2,3,8])) for _ in range(random.choice([1,2,3]))],
           'v':[10**random.uniform(-3,0.5) for _ in range(random.choice([0,0,1,2]))]}
    a=p(m,model)
    if a>1/46 or a<1e-7: continue
    b=p(2*m,model); cnt+=1
    r=b/a**2
    if r>worst: worst=r; wm=(m,model,a,b)
print('cold boxes tested',cnt,' worst p(2m)/p(m)^2 =',worst,' bound 42.8;',wm)
