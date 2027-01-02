# p(r;beta) at fixed x = r a(beta) sqrt(sigma) for several r: is the curve universal, and what is the a^2 slope?
import sys; sys.path.insert(0,'scratch')
import numpy as np
from analyse import load,curve
# a sqrt(sigma): Lucini-Teper-Wenger hep-lat/0307017 Table 1 below 2.30, Athenodorou-Teper 2106.00364 Table 12 above
B=np.array([1.88,2.1768,2.2986,2.3714,2.427,2.452,2.509,2.60,2.65,2.70,2.75,2.80]); A=np.array([.773,.5149,.36590,.28779,.23750,.21791,.17857,.13279,.11342,.09698,.08375,.07242])
bet=lambda a: float(np.interp(np.log(a),np.log(A[::-1]),B[::-1]))
if __name__=="__main__":
    d=load(); X=(1.0,1.2,1.43,1.6,1.8,2.0)
    print("r | "+" | ".join("x=%.2f: beta p"%x for x in X))
    for r in (2,3,4,6,8):
        if (2,r) not in d or len(d[(2,r)])<5: continue
        b,p,e,f,ef=curve(d[(2,r)],r); row=[]
        for x in X:
            be=bet(x/r) if x/r<=.773 else np.nan
            row.append("%.3f %6.2f(%.2f)"%(be,np.interp(be,b,p),np.interp(be,b,e)) if be==be and b[0]<=be<=b[-1] else "      -        ")
        print(r,"|"," | ".join(row))
