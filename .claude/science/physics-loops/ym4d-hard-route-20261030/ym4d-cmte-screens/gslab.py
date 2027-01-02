# Row 2207 check of row 2064 eq (1),(4),(7a),(7b). c_H=1, d=4 (and d=5 for (4)).
# g_b(p) from (1) by 1D reductions: G_D=(al-be)/den, G_N=(al+be)/den,
# al=cosh(K(b-|r|)), be=cosh(K(b-s)), den=2K sinh(Kb); r=t-v, s=t+v.
import numpy as np
from scipy.integrate import quad
def F(k,p,b,d=4):
    K=np.hypot(k,p)
    E=lambda x: np.exp(x)
    # al/sinh(Kb) and be/sinh(Kb), computed stably
    q=1-np.exp(-2*K*b)
    A=lambda r:(E(-K*abs(r))+E(-2*K*b+K*abs(r)))/q      # 2*al/ (e^{Kb}) /q ... ratio al/sinh = A
    B=lambda s:(E(-K*s)+E(-2*K*b+K*s))/q
    # al/sinh(Kb) = (e^{K(b-|r|)}+e^{-K(b-|r|)})/(e^{Kb}-e^{-Kb}) = A(r)
    c=1.0/(2*K)**2
    o=dict(limit=200)
    Ia2  =quad(lambda r:A(r)**2*(b-abs(r)),-b,b,points=[0],**o)[0]
    Ir2a2=quad(lambda r:r*r*A(r)**2*(b-abs(r)),-b,b,points=[0],**o)[0]
    m=lambda s:min(s,2*b-s)
    Ib2  =quad(lambda s:B(s)**2*m(s),0,2*b,points=[b],**o)[0]
    Ir2b2=quad(lambda s:B(s)**2*m(s)**3/3,0,2*b,points=[b],**o)[0]
    spin=4*c*(Ia2-Ib2)
    # (d-3)G_D^2+G_N^2 = c[(d-2)(al^2+be^2) + 2(4-d)... ] general:
    # G_D^2=c(a-b)^2, G_N^2=c(a+b)^2 -> (d-3)(a^2-2ab+b^2)+(a^2+2ab+b^2) = (d-2)(a^2+b^2)+(4-d)*2ab
    if d!=4: raise NotImplementedError
    orb=-k*k*c*2*(Ir2a2+Ir2b2)
    return spin+orb
def g(p,b,d=4):
    val=quad(lambda k:F(k,p,b,d),0,np.inf,limit=400)[0]
    return 2*val/(2*np.pi)/b
ginf=lambda p:(1-2/24)/(np.pi*p*p)
if __name__=="__main__":
    p=1.0
    print("b*|p|   g_b       g_inf     (ginf-g_b)*b*p^3   bound 3/8   asym 15/64=%.5f"%(15/64))
    for b in [0.25,0.5,1,2,3,4,5,6,8,12,16,24,32,48]:
        gb=g(p,b); print("%6.2f  %.6f  %.6f  %.6f"%(b,gb,ginf(p),(ginf(p)-gb)*b*p**3))
    # scaling check (2): g_b(p)=b^2 g_1(bp)
    print("scaling", g(0.7,3.0), 9*g(2.1,1.0))
