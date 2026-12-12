# Guide check: third-order (order g) term of the SU(2) Wilson plaquette action in exp coordinates.
# U_e = exp(g a_e . T), T_k = i sigma_k / 2; U_p = U1 U2 U3^{-1} U4^{-1}; S_p = (4/g^2)(1 - tr U_p / 2).
# Claim: S_p = |F|^2/2 + g*c*sum_{i<j<t} s_i s_j s_t det(a_i,a_j,a_t) + O(g^2), F = a1+a2-a3-a4, s=(+,+,-,-).
import numpy as np
from scipy.linalg import expm
rng = np.random.default_rng(1)
sig = [np.array([[0,1],[1,0]],complex), np.array([[0,-1j],[1j,0]]), np.array([[1,0],[0,-1]],complex)]
T = [1j*s/2 for s in sig]
def U(v,g): return expm(g*sum(v[k]*T[k] for k in range(3)))
def S(a,g):
    Up = U(a[0],g)@U(a[1],g)@np.linalg.inv(U(a[2],g))@np.linalg.inv(U(a[3],g))
    return (4/g**2)*(1-np.trace(Up).real/2)
s = [1,1,-1,-1]
from itertools import combinations
for trial in range(3):
    a = rng.normal(size=(4,3))
    F = a[0]+a[1]-a[2]-a[3]
    D = sum(s[i]*s[j]*s[t]*np.linalg.det(np.array([a[i],a[j],a[t]])) for i,j,t in combinations(range(4),3))
    # odd part in g isolates the order-g term (order g^0 and g^2 are even in g? no: use finite difference)
    g1, g2 = 1e-3, 2e-3
    # S(g) = c0 + c1 g + c2 g^2 + ...; c1 ~ (4 S(g1) - S(g2) - 3 c0)/(2 g1) with c0=|F|^2/2
    c0 = F@F/2
    c1 = (4*(S(a,g1)-c0) - (S(a,g2)-c0))/(2*g1)
    print(f"trial {trial}: c1 = {c1:.6f}, D = {D:.6f}, ratio c1/D = {c1/D:.6f}")
