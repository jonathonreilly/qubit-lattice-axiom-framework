"""T5. Row 2055, input (F), in the free photon slab (exactly solvable, gapless).

Slab of half-length b, end slices x and z fixed up to gauge, middle slice w.
The mean curvature of the middle slice is G_b applied to the curvature of a pin, where G_b has the
Fourier multiplier 1/(2 cosh(omega b)) and 2 cosh(omega) = 2 + sum_i 4 sin^2(p_i/2).

(a) single-plaquette numbers of (16): |c_iP| <= |d theta_P / d x_i|, so the row sum, the column sum and the
    largest entry of that derivative bound (16) for EVERY pin pair. Budgets: 1/4, 1/4, 1/(4 b^3).
(b) response of the middle slice to a transverse plane wave on one pin: 1/(2 cosh(omega b)).
    (F) needs it to be at most the largest row or column sum of h, that is 1/16.
(c) check of the kernel: direct minimisation of the lattice action with a free gauge function on one pin.
"""
import numpy as np, itertools, math

def omega_mult(n, b):
    k = 2*np.pi*np.fft.fftfreq(n)
    s = 4*np.sin(k/2)**2
    p2 = s[:,None,None] + s[None,:,None] + s[None,None,:]
    om = np.arccosh(1 + p2/2)
    return 1/(2*np.cosh(om*b))

print("(a) single-plaquette response in the free photon slab, side n")
print("  b    n   sum G   row=col sum  (budget 0.25)  largest entry  budget 1/(4b^3)  entry/budget")
for b, n in [(1,48),(2,48),(3,48),(4,64),(5,64),(6,64),(8,96),(12,96),(16,128)]:
    G = np.fft.ifftn(omega_mult(n,b)).real
    d = np.abs(G - np.roll(G, -1, axis=0))
    row = 2*d.sum()
    ent = d.max()
    print(f"{b:3d} {n:4d}  {G.sum():.4f}   {row:.4f}   {'over ' if row>0.25 else 'under'}        {ent:.3e}      {1/(4*b**3):.3e}       {ent*4*b**3:.3f}")
print("  infinite volume, b = 1: row sum 4/sqrt(12) =", 4/math.sqrt(12)*1.0)

print("(b) long waves: response 1/(2 cosh(omega b)) against the largest value 1/16 that (F) allows")
print("  omega b below arccosh 8 =", math.acosh(8), " violates (F); wavelength above", 2*math.pi/math.acosh(8), "b")
for b in (1,4,16,64):
    n = 65536*b
    p = 2*math.pi/n
    om = math.acosh(1 + (4*math.sin(p/2)**2)/2)
    print(f"  b={b:3d}, longest wave on the prescribed cube n=65536 b: response {1/(2*math.cosh(om*b)):.6f}")

print("(c) direct check of the kernel on 4^3, b = 1, 2, 3")
def direct(n, b):
    sites = list(itertools.product(range(n), repeat=3)); idx = {s:i for i,s in enumerate(sites)}
    V = n**3
    def sh(s, mu, k=1):
        t = list(s); t[mu] = (t[mu]+k) % n; return idx[tuple(t)]
    L = lambda s, mu: 3*idx[s]+mu if isinstance(s, tuple) else 3*s+mu
    planes = [(0,1),(0,2),(1,2)]
    C = np.zeros((3*V, 3*V))                      # curl: plaquettes x links
    for s in sites:
        for a,(m,v) in enumerate(planes):
            r = 3*idx[s]+a
            C[r, L(s,m)] += 1; C[r, 3*sh(s,m)+v] += 1; C[r, 3*sh(s,v)+m] -= 1; C[r, L(s,v)] -= 1
    D = np.zeros((3*V, V))                        # gradient: links x sites
    for s in sites:
        for m in range(3):
            D[L(s,m), sh(s,m)] += 1; D[L(s,m), idx[s]] -= 1
    M = C.T @ C
    T = 2*b-1; N = 3*V*T                          # interior slices, then the gauge function on the right pin
    H = np.zeros((N+V, N+V)); J = np.zeros((N+V, 3*V))
    for t in range(T):
        sl = slice(3*V*t, 3*V*(t+1))
        H[sl, sl] += 2*np.eye(3*V) + M
        if t+1 < T:
            sr = slice(3*V*(t+1), 3*V*(t+2)); H[sl, sr] -= np.eye(3*V); H[sr, sl] -= np.eye(3*V)
    J[0:3*V] = np.eye(3*V)                        # left pin x enters the first interior slice; z = 0
    last = slice(3*V*(T-1), 3*V*T); g = slice(N, N+V)
    H[last, g] -= D; H[g, last] -= D.T; H[g, g] += D.T @ D
    A = np.linalg.pinv(H, rcond=1e-11, hermitian=True) @ J
    mid = slice(3*V*(b-1), 3*V*b)
    K = C @ A[mid]                                # d theta_mid / d x
    G = np.fft.ifftn(omega_mult(n,b)).real
    Gm = np.array([[G[tuple((np.array(s)-np.array(r)) % n)] for r in sites] for s in sites])
    K2 = np.kron(Gm, np.eye(3)) @ C
    return np.abs(K-K2).max(), np.abs(K).max()
for b in (1,2,3):
    print("  b =", b, " largest difference %.2e, largest entry %.4f" % direct(4,b))
