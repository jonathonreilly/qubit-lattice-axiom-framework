import math
def I(m,t):
    h=t/2.0; s=0.0
    for k in range(60): s+=h**(m+2*k)/(math.factorial(k)*math.factorial(m+k))
    return s
def Phi(t): return 2*I(1,t)/t
def r(n,t): return I(n+1,t)/I(1,t)
