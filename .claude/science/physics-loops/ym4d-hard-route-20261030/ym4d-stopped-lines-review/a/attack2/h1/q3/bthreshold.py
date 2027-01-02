# thresholds for |Phi(D)| <= 1/100 from (1416): sum over clusters through one retained link of
# |phi(X)| exp(b|E'(X)| + a0 F(X)) <= c-b
from math import exp
c,b,a0=0.00564,1e-5,1/20000
def simple(D): return 4*(c-b)*(16*D**3+2*(2*D)**3)*exp(-4*a0*D)          # one retained vertical link per layer, faces only
def mid(D):    return 4*(c-b)*(16*D**3+2*(2*D)**3)/2*exp(-4*a0*D)        # two retained vertical links
def best(D):   # Jensen over the four colour gauges: average retained vertical links (3D^3+D^2)/4, at least 2 per layer, rate 4a0+6b
    return 4*(c-b)*(16*(3*D**3+D**2)/4/2+2*(3*(2*D)**3+(2*D)**2)/4/2)*exp(-(4*a0+6*b)*D)
for name,f in (("simple",simple),("two links",mid),("best",best)):
    D=20000
    while f(D)>0.01: D+=2
    print(name,"smallest even D:",D,"value",f(D),"value two below",f(D-2))
print("simple at 204832, 204834:",simple(204832),simple(204834))
