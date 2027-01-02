# Coarse sheet family with kappa copies per coarse sheet (kappa = D^2 kappa' is the fine unit-lattice model).
# For each kappa find the largest v with max_j theta_j <= 1/7688, report 5041*(theta3+A) there.
# Guide only (floating point, mpmath 50 digits); not a proof step.
import mpmath as mp
mp.mp.dps = 50
eps = mp.mpf(1)/7688
def E(M,u): return ((1+u)**M+(1-u)**M)/2
def O(M,u): return ((1+u)**M-(1-u)**M)/2
def thetas(k,v):
    # coarse shapes (1,1,1),(2,1,1),(2,2,1),(2,2,2), time 1 coarse; temporal sheets 0i: count k*l_j*l_k, weight v^{l_i}
    t0 = E(k,v)**3-1
    t1 = E(k,v**2)*E(2*k,v)**2-1
    t2 = E(2*k,v**2)**2*E(4*k,v)-1
    t3 = E(4*k,v**2)**3-1
    return t0,t1,t2,t3
def A(k,v):
    e,o = E(4*k,v**2),O(4*k,v**2)
    R = ((1-v**4)/(1+v**4))**(2*k)   # one magnetic bit: 2k spatial sheets of area 4 over coarse time 1
    return (e+R*o)**3-e**3
def worst(k):
    lo,hi = mp.mpf(0),mp.mpf('0.5')
    for _ in range(200):
        mid=(lo+hi)/2
        if max(thetas(k,mid))<=eps: lo=mid
        else: hi=mid
    v=lo; th=thetas(k,v); a=A(k,v)
    binding = max(range(4),key=lambda j: th[j])
    return v, binding, 5041*(th[3]+a), a/max(th)
print('kappa  v*  binding_j  sup 5041(theta3+A)  A/max theta')
for k in list(range(1,13))+[16,25,36,64,144]:
    v,b,s,r = worst(k)
    print('%5d  %.4e  %d  %.4f  %.4f' % (k, float(v), b, float(s), float(r)))
# also the bound using only theta0 (the brief's estimates): sup of 5041*((1+v^2)^{12M}-1) subject to 3C(M,2)v^2<=eps
for M in (16,64,144):
    v = mp.sqrt(2*eps/(3*M*(M-1)))
    print('M=%d only-theta0 envelope: 5041*((1+v^2)^(12M)-1) = %.4f' % (M, float(5041*((1+v*v)**(12*M)-1))))
