# Floating-point guide only (row 2347). Not a proof step.
import math
from fractions import Fraction as Fr
# 1. Independent vs repeated: f(u)=1+eps*c, c=Re tr u/2 ~ semicircle on [-1,1]; E c^(2j)=Cat_j/4^j.
def cat(j): return math.comb(2*j,j)//(j+1)
for eps in (Fr(1,2), Fr(1,10)):
    rep = sum(math.comb(16,2*j)*eps**(2*j)*Fr(cat(j),4**j) for j in range(9))
    print("eps",eps,"repeated int f^16 =",rep,"=",float(rep),"; independent (int f)^16 = 1")
# quadrature cross-check of E c^2, E c^4 with density (2/pi) sin^2 t on [0,pi], c=cos t
N=200000; h=math.pi/N
m2=sum((2/math.pi)*math.sin((k+.5)*h)**2*math.cos((k+.5)*h)**2 for k in range(N))*h
m4=sum((2/math.pi)*math.sin((k+.5)*h)**2*math.cos((k+.5)*h)**4 for k in range(N))*h
print("E c^2 quad",m2,"exact 1/4; E c^4 quad",m4,"exact 2/16")
# 2. Lebesgue sum at 1 for nodes i*tau/d vs (2e/tau)^d
for tau in (0.05, 0.01):
  for d in (1,2,5,10,20):
    xs=[i*tau/d for i in range(d+1)]
    S=0.0
    for i in range(d+1):
      p=1.0
      for j in range(d+1):
        if j!=i: p*= (1-xs[j])/(xs[i]-xs[j])
      S+=abs(p)
    print(f"tau={tau} d={d} Lebesgue@1={S:.4e} bound (2e/tau)^d={(2*math.e/tau)**d:.4e} ok={S<=(2*math.e/tau)**d}")
# 3. Interpolation inequality on a test function g(z)=eps0*cos(Kz)-type entire, real on R:
# g(z)=A*sin(w z)/..., check |g(1)| <= 2 M^(1-theta) eps^theta with M=sup_{|Im z|<=2}|g|, eps=sup_[0,tau]|g|
tau=0.05; P=2*math.e/tau; th=math.log(2)/math.log(2*P)
for w in (1.0,3.0,10.0):
  g=lambda x: math.sin(w*x)  # entire, real
  eps=max(abs(g(k*tau/1000)) for k in range(1001))
  M=math.cosh(2*w)  # |sin(w z)|<=cosh(w Im z)
  print(f"w={w} |g(1)|={abs(g(1)):.3e} bound={2*M**(1-th)*eps**th:.3e} ok={abs(g(1))<=2*M**(1-th)*eps**th}")
