# Guide only (floating point): test inequality (1) of row 2245 sec.3 on random finite models.
# T = diag(r), r0=1 > r_i >= 0; B_W arbitrary complex; centering B = B_W - M T^w, M = Tr(B_W T^{n-w})/Z.
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
worst = 0.0; worst_noF4 = 0.0
for trial in range(20000):
    k = rng.integers(2, 7)
    r = np.concatenate([[1.0], rng.uniform(0, 1, k-1)**rng.uniform(0.2, 3)])
    w = int(rng.integers(1, 4)); g0 = int(rng.integers(2, 5)); j = int(rng.integers(0, 6)); h0 = int(rng.integers(1, 4))
    hp = int(rng.integers(1, 6)); g = g0 + j
    n = 4*w + 2*g + h0 + hp; gp = n - 2*w - g
    BW = (rng.normal(size=(k,k)) + 1j*rng.normal(size=(k,k))) * np.exp(rng.normal(size=(k,1))*2)
    T = lambda e: np.diag(r**e)
    S = np.sum(r[1:]**n); Z = 1 + S; theta = S/Z
    M = np.trace(BW @ T(n-w))/Z
    B = BW - M*T(w)
    F = lambda gg: np.real(np.trace(B.conj().T @ T(gg) @ B @ T(n-2*w-gg)))/Z
    Fg = F(g); R0 = F(g0)
    Q = B.conj().T @ T(g) @ B
    F4 = np.real(np.trace(Q @ T(h0) @ Q @ T(hp)))/Z
    rho = np.max(r[1:])
    rhs = rho**j*R0 + (1+S)*np.sqrt(theta)*np.sqrt(max(F4,0))
    if Fg < -1e-9*abs(R0): print("negative F", Fg); 
    ratio = Fg/rhs if rhs>0 else 0
    worst = max(worst, ratio)
print("worst F(g)/RHS(1) over 20000 models:", worst)
# two-state control of sec.3 (large fourth moment)
for E,a,P in [(1.0,0.1,5.0),(1.0,0.05,10.0),(2.0,0.05,10.0)]:
    q = np.exp(-E*a); n = int(round(P/a)); w = 3
    BW = np.diag([0.0, q**(w-n/2)]); T = lambda e: np.diag([1.0, q**e])
    Z = 1+q**n; M = np.trace(BW@T(n-w))/Z; B = BW - M*T(w)
    for g in [4, 20]:
        gp = n-2*w-g
        two = np.trace(BW.T@T(g)@BW@T(gp))/Z; conn = np.trace(B.T@T(g)@B@T(gp))/Z
        print(f"E={E} a={a} P={P} g={g}: raw2={two:.6f} (1/Z={1/Z:.6f}) connected={conn:.6f} (1/Z^2={1/Z**2:.6f}) theta={q**n/Z:.3e}")
