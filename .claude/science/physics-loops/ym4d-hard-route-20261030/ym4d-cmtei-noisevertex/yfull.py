# Guide: E|Y_e|^2 with the full coarser-than-finest covariance C_< = G - I/16 (infinite lattice),
# and with level-2 only (exact value 20043/32768 from q2_exact.py) for comparison.
from common import *
from green import G
def covfull(l1,l2):
    (x,m),(y,n)=l1,l2
    if m!=n: return 0.0
    d=sub(x,y)
    return G(d) - (1/16 if d==(0,0,0,0) else 0.0)
e=((0,0,0,0),0)
T=Y_terms(e)
v=EYY(T,T,covfull)
print("E|Y_e|^2 (full C_<) = %.6f ; per-link ||h_e||^2 = E|Y|^2/64 = %.6f"%(v, v/64))
print("level-2 only: 20043/32768 = %.6f ; ratio full/level2 = %.3f"%(20043/32768, v/(20043/32768)))
