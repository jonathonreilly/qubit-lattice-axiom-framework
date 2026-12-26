# G5 only (the first run stopped at a zero division when p0 rounded to 1).
import math, random
random.seed(1); viol=0; n=0; worst1=0; worst2=0
while n<200000:
    m=random.randint(1,6)
    p0=1-(random.random()**3)*0.006-1e-9
    rest=[random.random() for _ in range(m)]; sr=sum(rest); rest=[(1-p0)*x/sr for x in rest]
    P=p0*p0+sum(x*x for x in rest); a=-math.log(P)
    if a>0.01 or a<=0: continue
    n+=1; th=(1-p0)/p0
    worst1=max(worst1,th/a); worst2=max(worst2,a/th)
    if th>5000/9801*a*(1+1e-9) or a>2*th*(1+1e-9): viol+=1
print(f"G5 samples={n} violations={viol} max theta/a={worst1:.6f} (bound {5000/9801:.6f}) max a/theta={worst2:.6f} (bound 2)")
