# Gauss-Legendre nodes for the slice integrals: mode 0 on (0,1.7) 8 nodes, modes 1 and 2 (and 0 at the same nodes) on (0,0.85) 6 nodes
from math import cos,pi
def gl(n,a,b):
    xs=[]
    for i in range(1,n+1):
        x=cos(pi*(i-0.25)/(n+0.5))
        for _ in range(100):
            p0,p1=1.0,x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            d=n*(x*p1-p0)/(x*x-1); dx=p1/d; x-=dx
            if abs(dx)<1e-15: break
        xs.append((0.5*(b-a)*x+0.5*(a+b),(b-a)/((1-x*x)*d*d)))
    return sorted(xs)
if __name__=="__main__":
    print("#!/bin/zsh\ncd \"$(dirname \"$0\")\"")
    print("nice ./slice 0 0.85 100000 50 300 >> slice.out")
    s=301
    for x,w in gl(8,0,1.7): print(f"nice ./slice 0 {x:.10f} 100000 50 {s} >> slice.out"); s+=1
    for x,w in gl(6,0,0.85):
        for m in (0,1,2): print(f"nice ./slice {m} {x:.10f} 100000 50 {s} >> slice.out"); s+=1
    print("nice ./slice 3 0.85 100000 50 399 >> slice.out\necho done >> slice.out")
