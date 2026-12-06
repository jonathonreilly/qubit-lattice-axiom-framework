# Guide: free curvature covariance between the ridge plaquette and its translate by D = 2b
# (same parity colour, no common register). All fine levels n <= b/8 have range < D, so this is
# carried entirely by the coarse residual f_N(P)/(1-P).
from levels import plaq, total_cov
z=(2,2,0,0); p1=plaq(z,0,1)
for b in (16,32,64):
    D=2*b
    for name,sh in (("along e1 (in plane)",(D,0,0,0)),("along e3 (normal)",(0,0,D,0))):
        q=plaq(tuple(a+s for a,s in zip(z,sh)),0,1)
        c=total_cov(p1,q)
        print(f"b={b:3d} D={D:3d} {name:20s}: Cov = {c:+.3e}, D^4*Cov = {c*D**4:+.4f}")
