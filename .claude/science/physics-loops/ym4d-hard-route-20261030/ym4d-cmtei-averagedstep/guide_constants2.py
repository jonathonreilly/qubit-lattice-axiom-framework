# GUIDE only (floating point): Dobrushin coefficients and sup_n B1 for the two variance bounds.
import math
ae=lambda b: 6*b*math.sqrt(1-0.75*math.exp(-9*b*b))   # elementary
ag=lambda b: 3*b                                       # with single-spin GHS (cited)
lo,hi=0.0,0.5
for _ in range(60):
    m=(lo+hi)/2
    if ae(m)<1: lo=m
    else: hi=m
print("elementary threshold beta_e =",lo)
def B(b,a): return max(2*b*b*n*n*a**(n//2-1)/(1-a) for n in range(3,5000))
for b in [0.1,0.15,0.2,0.22]:
    a1=ae(b); a2=ag(b)
    print(f"beta={b}: alpha_elem={a1:.4f} supB1_elem={B(b,a1) if a1<1 else float('inf'):.4g} | alpha_GHS={a2:.3f} supB1_GHS={B(b,a2):.4g}")
