# ARGUED only — floating point reconnaissance of sufficient bounds. No value used as a theorem.
from math import log, exp, sqrt
def check(q, n=20000, mode='fixed', lower=2, upper=4):
    y=0
    for i in range(n):
        r=lower+(upper-lower)*(i+.5)/n
        p=(q+(q if mode=='fixed' else y)/16)*r**3/8
        if p>0.5: return float('inf')
        b=sqrt(2*exp(-p)-1)
        R=(1-b)/(1+b)
        y+=4*(upper/r)**4/r*R**r*(1+r*log(1/R))*(upper-lower)/n
    return y
for q in [.001,.005,.01,.0145,.015,.016,.017,.018,.019,.020,.021,.022,.023,.024,.025,.026,.030,.035,.04]:
    print(q, check(q)/q, check(q,mode='ode')/q)

