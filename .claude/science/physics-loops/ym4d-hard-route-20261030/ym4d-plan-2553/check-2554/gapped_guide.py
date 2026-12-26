# GUIDE (floating point). Does the pair (A),(B) pass in the simplest gapped comparison law of the PLAN 5.10 type:
# one system of fixed intensity mu, seen through a shell at distance R? Criterion fixed before the run:
# sum of agreements bounded in m and R, largest agreement bounded away from one.
import importlib.util, sys
src=open(sys.argv[1]).read().split("print('(i) intensity")[0]
ns={}; exec(compile(src,'controls','exec'),ns)
for mu in (0.05,0.005):
    for R in (10,40,160):
        def comps(m,R=R,mu=mu):
            x=ns['rho'](mu,R); c=x/(1+x*x)
            return [(mu,[(-float(R),c),(float(R),c)])]
        ns['report'](f' mu={mu} R={R}',comps,(1024,2048))
