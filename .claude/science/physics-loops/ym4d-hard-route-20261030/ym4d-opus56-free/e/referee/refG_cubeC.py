import math
def I(n,x): return sum((x/2)**(2*k+n)/(math.factorial(k)*math.factorial(k+n)) for k in range(60))
def r(n,s): return I(n+1,s)/I(1,s)
s=1.7
L=sum((n+1)**2*r(n,s)**6 for n in range(0,30)); Y1=sum(r(n,s)**9 for n in range(0,30))**3
print("k_{1.7} on the six faces of a unit cube: Z = sum d_n^2 r_n^6 = %.9f"%L)
print("printed (1965): Y_1^(6/27) = %.9f  -> %s"%(Y1**(6/27),"holds" if L<=Y1**(6/27) else "VIOLATED"))
for y,e in ((1.41953,.0026),): print("corrected: Y_3^(8/216) Y_1^(24/216) = %.6f with Y_3 = %.5f(1 +- %.4f) from refG_ti"%(y**(1/27)*Y1**(1/9),y,e))
print("needed Y_3 >= %.5f"%((L/Y1**(1/9))**27))
# leading strong coupling terms of S(2;3^3) at .85
u=r(1,.85); print("leading terms 27u^6+81u^8+324u^10 = %.6f"%(27*u**6+81*u**8+324*u**10), " 27*r1^6 = %.6f"%(27*u**6))
# binomial / independent evaluation of the spatial numbers for one plaquette
