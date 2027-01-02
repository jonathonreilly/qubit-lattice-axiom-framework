# Referee L: end of the method of the sharper step for very large boxes (b -> infinity), as a flow.
# z = -(b/a) log x does not change when the time a grows (step (i)).  Growing the three sides b at fixed a:  dz/dlog b = z - T0(r,z),
# T0(r,z) = 3 r G_r(-z/r), r = b/a.  r may be lowered at will (a grows), it can rise at most like b.  So the best policy is:
# raise r as fast as possible up to r*, the r with the smallest fixed point, then stay there.  A start at aspect rho works iff z reaches z* = 6.804687.
from math import log,exp,log1p
def G(r,u):
    x=exp(u);q=exp(r*u)
    return (log1p(x)-u*q/(1+q))/(x/(1+x)-q/(1+q))
def T0(r,z): return 3*r*G(r,-z/r)
def fix(r):
    lo,hi=4.0,30.0
    for _ in range(200):
        m=(lo+hi)/2
        if T0(r,m)>m: lo=m
        else: hi=m
    return lo
lo,hi=1.6,1.95                      # golden section for min of fix(r)
g=(5**.5-1)/2
while hi-lo>1e-7:
    a=hi-g*(hi-lo); b=lo+g*(hi-lo)
    if fix(a)<fix(b): hi=b
    else: lo=a
rs=(lo+hi)/2; zs=fix(rs)
print('r* = %.5f, z* = %.6f'%(rs,zs))
def fold(rho,z):
    x=exp(-z/rho); return rho*(log1p(x)-log1p(x**rho)/rho), x
def back(rho,r_end,n=20000):        # integrate backwards from (r_end, z*) to r=rho along dz/dlog r = z - T0(r,z)
    z=zs; h=(log(rho)-log(r_end))/n; s=log(r_end)
    f=lambda s,z: z-T0(exp(s),z)
    for i in range(n):
        k1=f(s,z);k2=f(s+h/2,z+h*k1/2);k3=f(s+h/2,z+h*k2/2);k4=f(s+h,z+h*k3)
        z+=h*(k1+2*k2+2*k3+k4)/6; s+=h
    return z
for name,rho in (('4/3',4/3.),('3/2',1.5),('5/3',5/3.),('2',2.0),('3',3.0),('4',4.0)):
    z = zs if rho>=rs else back(rho,rs)
    F,x=fold(rho,z)
    print('b/a = %-4s: smallest z %.5f, two-level ratio x = %.6f, (b/a) log Z(a) - log Z(b) <= %.5f ; S alone: exp(fold a/b)-1 = %.5f'%(name,z,x,F,exp(F/rho)-1))
