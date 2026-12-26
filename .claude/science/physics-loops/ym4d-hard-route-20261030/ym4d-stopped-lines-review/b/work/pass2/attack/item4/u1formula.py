# Free (Villain without monopoles) compact U(1) on the symmetric 4-torus:
#   D(b) = log Z - f n^4 = const + (3/2) log b + 6 log theta(b),  theta(b) = sum_m exp(-2 pi^2 b m^2),
# up to O(n^-2) lattice corrections; so dPhi_2/db = 15 D'(b) for every side: the sign of the shift is the sign of D'.
import numpy as np
m=np.arange(-400,401)
def th(b): return np.exp(-2*np.pi**2*b*m**2).sum()
def dth(b): return (-2*np.pi**2*m**2*np.exp(-2*np.pi**2*b*m**2)).sum()
print("b      15*D'(b)    b*15*D'(b)   (45/2 = 22.5)")
for b in [0.05,0.1,0.15,1/(2*np.pi),0.17,0.2,0.25,0.3,0.4,0.5,1.0,2.0,5.0]:
    d=1.5/b+6*dth(b)/th(b); print("%.4f %11.5f %11.5f"%(b,15*d,15*d*b))
# exact lattice check of the free part: u_n = (1/2b) * (3(n^4-1)/(6 n^4)) => 96 n^4 (u_2n-u_n) = 22.5/b exactly for the Gaussian modes
for n in (2,3,4,8):
    b=1.0; u=lambda k: 3*(k**4-1)/(2*b*6*k**4)
    print(n, 96*n**4*(u(2*n)-u(n)))
