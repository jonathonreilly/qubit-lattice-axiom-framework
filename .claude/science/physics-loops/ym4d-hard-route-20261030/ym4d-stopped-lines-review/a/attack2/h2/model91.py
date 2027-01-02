# The scalar spectral model of plan-2569-P-astra63.md section 9.1 (atoms of weight 1/u_j at mass 1/u_j,
# u_{j+1} = u_j^{4/3} (log u_j)^2, plus ds above s=1), put into the October inequality MT (1796)
#   Z(v) = sum_{k>=0} 2^{-k-1} log( (2^k v)^4 / I_2(2^k v) ) <= A   for a gapless phase.
# All in logarithms, so that very large u_j can be reached.
import math
def logadd(xs):
    m=max(xs); return m+math.log(sum(math.exp(x-m) for x in xs))
L=[math.log(100.0)]
while len(L)<60 and L[-1]<1e9: L.append(4/3*L[-1]+2*math.log(L[-1]))
def logI2(lv):               # log I_2(v), v = e^{lv}: int_{s<=v^2} s d rho
    t=[-3*x for x in L if -x<=lv+1e-12]            # atoms with mass 1/u <= v
    if lv>0: t.append(math.log((math.exp(4*lv)-1)/2) if lv<150 else 4*lv-math.log(2))
    return logadd(t)
def z(lv): return 4*lv-logI2(lv)
def Z(lv):
    s=0.0
    for k in range(0,200): s+=2.0**(-k-1)*z(lv+k*math.log(2))
    return s
print(' j   log u_j      loglog u_j   largest Z(v) for 1/u_{j+1} < v < 1/u_j   at lambda=1/(v u_j)   min over the interval of t^10*curl-like D')
for j in range(0,len(L)-2):
    best=(-1e99,0); gap=L[j+1]-L[j]
    zmax=-1e99
    n=600
    for i in range(1,n):
        lam=gap*i/n if gap<60 else 60*i/n
        a=Z(-L[j]-lam)
        zz=z(-L[j]-lam)
        if zz>zmax: zmax=zz
        if a>best[0]: best=(a,lam)
    if j%4==0 or j>len(L)-6:
        print('%2d  %10.3e   %8.3f     %8.3f        lambda = %.3g     D_min = %.2e'%(j,L[j],math.log(L[j]),best[0],math.exp(best[1]),math.exp(-zmax)))
