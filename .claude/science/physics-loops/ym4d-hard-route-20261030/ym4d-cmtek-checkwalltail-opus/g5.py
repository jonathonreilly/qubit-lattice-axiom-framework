"""Row 2308 GUIDE check G5: Z_g <= Z_0 for the deformed height-two law. Floating point; not a proof step.
(a) Gauged ring (1D torus), Haar Monte Carlo with common random numbers.
(b) Gauged 3x3 2D torus with magnetic plaquettes, Metropolis under the undeformed law, estimate E_0 prod B_e.
Quaternions as 4-vectors with an explicit Hamilton product (checked against 2x2 matrices in g1_g4.py style below).
"""
import numpy as np
rng = np.random.default_rng(23082)

def qmul(a, b):
    a0, a1, a2, a3 = np.moveaxis(a, -1, 0); b0, b1, b2, b3 = np.moveaxis(b, -1, 0)
    return np.stack([a0*b0 - a1*b1 - a2*b2 - a3*b3,
                     a0*b1 + a1*b0 + a2*b3 - a3*b2,
                     a0*b2 - a1*b3 + a2*b0 + a3*b1,
                     a0*b3 + a1*b2 - a2*b1 + a3*b0], axis=-1)
conj = lambda a: a * np.array([1, -1, -1, -1])

def haar(*shape):
    x = rng.normal(size=shape + (4,)); return x / np.linalg.norm(x, axis=-1, keepdims=True)

# sanity: Hamilton product vs 2x2 matrices
def mat(x):
    a = x[0] + 1j*x[1]; b = x[2] + 1j*x[3]
    return np.array([[a, b], [-np.conj(b), np.conj(a)]])
x, y = haar(), haar()
assert np.abs(mat(qmul(x, y)) - mat(x) @ mat(y)).max() < 1e-12

def logB(vz, uz, qv, qu, s, beta, a):
    # q = A p_y ; F(p) = a . (v^-1 u) ; bond likelihood (3)
    Fp = np.sum(a * qmul(conj(vz), uz), -1); Fq = np.sum(a * qmul(conj(qv), qu), -1)
    pq = np.sum(vz*qv, -1) + np.sum(uz*qu, -1)
    return -4*np.log(np.cosh(s)) + beta*np.tanh(s)*(Fp - Fq) - beta*(1 - 1/np.cosh(s))*pq

def logK0(vz, uz, qv, qu, beta):
    return -0.5*beta*(np.sum((vz-qv)**2, -1) + np.sum((uz-qu)**2, -1))

out = []
# (a) ring
a = haar()
for n in (3, 4):
    for beta in (0.5, 1.0, 2.0):
        N = 400_000
        v, u, k = haar(N, n), haar(N, n), haar(N, n)
        qv = qmul(k, np.roll(v, -1, axis=1)); qu = qmul(k, np.roll(u, -1, axis=1))
        l0 = logK0(v, u, qv, qu, beta).sum(1)
        w0 = np.exp(l0)
        profiles = {"step": np.array([0, 0.8] + [0]*(n-2)), "ramp": np.linspace(0, 1.5, n),
                    "big": np.array([0, 2.0] + [-1.0]*(n-2))}
        for name, g in profiles.items():
            s = g - np.roll(g, -1)
            lb = logB(v, u, qv, qu, s[None, :], beta, a).sum(1)
            wg = w0 * np.exp(lb)
            r = wg.mean() / w0.mean()
            # delta-method standard error of the ratio
            d = (wg - r*w0) / w0.mean()
            se = d.std() / np.sqrt(N)
            out.append(f"G5a ring n={n} beta={beta} {name}: Z_g/Z_0 = {r:.5f} +- {se:.5f}  (excess/se = {(r-1)/se:+.1f})")

# (b) 3x3 2D torus, Metropolis
def run2d(beta, gprof, sweeps=40000, burn=2000, eps=0.5):
    n = 3
    v, u = haar(n, n), haar(n, n)
    A = haar(2, n, n)  # A[d,x,y]: link from (x,y) to (x,y)+e_d
    a = np.array([1.0, 0, 0, 0])
    sh = [(1, 0), (0, 1)]
    def site_energy_terms(V, U, Al):
        # total action (Wilson/beta): electric + magnetic
        S = 0.0
        for d in range(2):
            Vy = np.roll(V, -1, axis=d); Uy = np.roll(U, -1, axis=d)
            S += 0.5*np.sum((V - qmul(Al[d], Vy))**2) + 0.5*np.sum((U - qmul(Al[d], Uy))**2)
        # plaquette (x,y): A0(x) A1(x+e0) A0(x+e1)^-1 A1(x)^-1
        P = qmul(qmul(Al[0], np.roll(Al[1], -1, axis=0)), qmul(conj(np.roll(Al[0], -1, axis=1)), conj(Al[1])))
        S += np.sum(1 - P[..., 0])
        return S
    S = site_energy_terms(v, u, A)
    obs = []
    def logprodB(V, U, Al):
        t = 0.0
        for d in range(2):
            Vy = np.roll(V, -1, axis=d); Uy = np.roll(U, -1, axis=d)
            s = gprof - np.roll(gprof, -1, axis=d)
            t += np.sum(logB(V, U, qmul(Al[d], Vy), qmul(Al[d], Uy), s, beta, a))
        return t
    acc = 0; tot = 0
    for sw in range(sweeps):
        for kind in range(3):
            for i in range(n):
                for j in range(n):
                    for d in (range(2) if kind == 2 else range(1)):
                        dq = np.concatenate([[1.0], rng.normal(size=3)*eps]); dq /= np.linalg.norm(dq)
                        V2, U2, A2 = v, u, A
                        if kind == 0:
                            V2 = v.copy(); V2[i, j] = qmul(dq, v[i, j])
                        elif kind == 1:
                            U2 = u.copy(); U2[i, j] = qmul(dq, u[i, j])
                        else:
                            A2 = A.copy(); A2[d, i, j] = qmul(dq, A[d, i, j])
                        S2 = site_energy_terms(V2, U2, A2)
                        tot += 1
                        if np.log(rng.random()) < -beta*(S2 - S):
                            v, u, A, S = V2, U2, A2, S2; acc += 1
        if sw >= burn:
            obs.append(np.exp(logprodB(v, u, A)))
    obs = np.array(obs)
    nb = 50; bm = obs[: len(obs)//nb*nb].reshape(nb, -1).mean(1)
    return obs.mean(), bm.std()/np.sqrt(nb), acc/tot

for beta, gp in ((1.0, np.array([[0, 0, 0], [0, 0.4, 0], [0, 0, 0]])),
                 (1.0, np.array([[0, 0.3, 0.6], [0, 0.3, 0.6], [0, 0.3, 0.6]])),
                 (2.0, np.array([[0, 0, 0], [0, 0.3, 0], [0, 0, -0.3]]))):
    m, se, ac = run2d(beta, gp, sweeps=6000, burn=500)
    out.append(f"G5b 3x3 torus beta={beta} profile={gp.ravel().tolist()}: E_0 prod B = {m:.4f} +- {se:.4f} (excess/se = {(m-1)/se:+.1f}), acceptance {ac:.2f}")
print("\n".join(out))
