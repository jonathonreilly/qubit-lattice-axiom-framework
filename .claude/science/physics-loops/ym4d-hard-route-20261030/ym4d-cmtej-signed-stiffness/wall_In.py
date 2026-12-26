# GUIDE (floating point). Pure-wall Gaussian piece I_n=(1/V) sum_{p!=0} sin^2 p1/u(p)^2,
# its low band |p|<=q, the proved bound (3pi/16)(q+pi/n), and op-norm of the wall insertion.
import numpy as np, sys
def In(n, qs=(0.05,0.1,0.2)):
    k = 2*np.pi*np.arange(n)/n
    kc = np.where(k>np.pi, k-2*np.pi, k)          # centred momenta
    ui = 4*np.sin(k/2)**2
    u23 = ui[:,None]+ui[None,:]
    k23 = kc[:,None]**2+kc[None,:]**2
    tot = 0.0; band = {q:0.0 for q in qs}
    for a in range(n):
        u = ui[a]+u23
        num = np.sin(k[a])**2
        if a==0:
            u = u.copy(); u[0,0]=np.inf
        f = num/u**2
        tot += f.sum()
        r = np.sqrt(kc[a]**2+k23)
        for q in qs:
            band[q] += f[(r<=q)].sum()
    V = n**3
    return tot/V, {q:band[q]/V for q in qs}
print("n, I_n, band(q):value/bound(3pi/16)(q+pi/n), opnorm cot(pi/n), (h/V)||Bwall||_HS^2/h = 4 I_n")
for n in [int(x) for x in sys.argv[1:]]:
    I, b = In(n)
    s = "  ".join(f"q={q}: {b[q]:.5f}/{3*np.pi/16*(q+np.pi/n):.5f}" for q in b)
    print(f"{n:4d}  I_n={I:.6f}  {s}  op={1/np.tan(np.pi/n):.2f}  4I_n={4*I:.5f}")
