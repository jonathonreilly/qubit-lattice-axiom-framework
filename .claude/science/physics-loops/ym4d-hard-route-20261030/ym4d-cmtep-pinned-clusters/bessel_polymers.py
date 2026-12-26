"""GUIDE (floating point). SU(2) Wilson character coefficients a_n(beta)=I_n(beta)/I_1(beta), n=2j+1.
Closed 3-cube polymer activity rho_c = sum_{n>=2} n^2 a_n^6 = h^{*6}(1)-1.
Open-box (5-face disk) boundary activity rho_b(theta) = sum_{n>=2} n a_n^5 sin(n theta)/sin(theta) = h^{*5}(P)-1.
KP with linear weights fails once rho_c > max_a a e^{-6a} = 1/(6e)."""
import numpy as np, math
from scipy.special import ive
from scipy.optimize import brentq
def a(n,b): return ive(n,b)/ive(1,b)
def rho_c(b, nmax=400):
    n=np.arange(2,nmax); return float(np.sum(n**2*a(n,b)**6))
def h5(theta,b,nmax=400):
    n=np.arange(1,nmax); 
    return float(np.sum(n*a(n,b)**5*np.sin(n*theta)/np.sin(theta))) if theta>1e-9 else float(np.sum(n**2*a(n,b)**5))
print("beta  a_2   rho_c(beta)")
for b in [0.816,1.0,1.8,2.0,2.2,2.5,3,4,5,6,8,10,20,40,80]:
    print(f"{b:6.3f} {a(2,b):.4f} {rho_c(b):.4e}")
bKP=brentq(lambda b: rho_c(b)-1/(6*math.e),0.5,10); b1=brentq(lambda b: rho_c(b)-1,0.5,40)
print(f"rho_c = 1/(6e) at beta = {bKP:.4f};  rho_c = 1 at beta = {b1:.4f}")
print("large-beta check rho_c*beta^-1.5:", [round(rho_c(b)*b**-1.5,4) for b in [20,80,320]])
# oscillation of h5 over plaquette angles of typical size: h5(0)-h5(theta) for theta^2 ~ 3/beta
for b in [3,5,10,20]:
    th=math.sqrt(3/b)
    print(f"beta={b}: h5(1)={h5(0,b):.3f}  h5(theta=sqrt(3/beta))={h5(th,b):.3f}  h5(2theta)={h5(2*th,b):.3f}")
# chain lower bound log10[ rho_c^(k-2) ] for k=4 d, d=3^N, with beta from a reference schedule beta_N = 2 + 0.3*N*log 3 (illustrative only)
for N in range(0,6):
    d=3**N; k=4*d; b=2.0+0.3*N*math.log(3)
    rc=rho_c(b)
    print(f"N={N} d={d} k={k} beta(illustrative)={b:.3f} rho_c={rc:.3e} log10 rho_c^(k-2)={(k-2)*math.log10(rc):.1f}")
