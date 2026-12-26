import math
def bump(s): return math.exp(-1.0/s) if s>0 else 0.0
def step(s):
    a=bump(s);b=bump(1-s); return a/(a+b)
def dstep(s,h=1e-6): return (step(s+h)-step(s-h))/(2*h)
def prof(s,a,b): return 1-step((abs(s)-a)/(b-a))
def dprof(s,a,b): return -(1 if s>0 else -1)*dstep((abs(s)-a)/(b-a))/(b-a)
A1,B1=1.15,1.85
def g(m,z1,z2): return dprof(z1,A1,B1)*prof(z2,A1,B1) if m==1 else prof(z1,A1,B1)*dprof(z2,A1,B1)
def chi(z1,z2): return prof(z1,B1,1.99)*prof(z2,B1,1.99)*(1-prof(z1,1.01,A1)*prof(z2,1.01,A1))
def phi2(m,s,z1,z2): return 0.5*(chi(z1,z2)+s*g(m,z1,z2))
