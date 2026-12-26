"""Small nonflat transport check for HS203 (2), seeded, no sampling claim."""
from itertools import combinations, product
import numpy as np

basis = np.eye(4)[1:]


def multiply(a, b):
    w, x, y, z = a
    p, q, r, s = b
    return np.array([w*p - x*q - y*r - z*s, w*q + x*p + y*s - z*r,
                     w*r + y*p + z*q - x*s, w*s + z*p + x*r - y*q])


def conjugate(a):
    return a * np.array([1., -1., -1., -1.])


def rotation(a):
    return np.column_stack([multiply(multiply(a, b), conjugate(a))[1:] for b in basis])


def holonomy(rows):
    return multiply(multiply(*rows[:2]), multiply(*rows[2:]))


def step(x, i):
    return tuple(v + int(i == j) for j, v in enumerate(x))


def check(side):
    rng = np.random.default_rng(4107 + side)
    sites = list(product(range(side + 1), repeat=4))
    edges = [(x, i) for x in sites for i in range(4) if x[i] < side]
    varied = [e for e in edges if all(0 < t < side for k,t in enumerate(e[0]) if k != e[1])]
    interior = [x for x in sites if all(0 < t < side for t in x)]
    blocks = {e: slice(3*j, 3*j+3) for j, e in enumerate(varied)}
    n = 3 * len(varied)
    identity = np.eye(3)
    gauges = {x: (lambda z: z/np.linalg.norm(z))(rng.normal(size=4)) for x in sites}
    directions = {e: rng.normal(size=3) for e in edges}

    def field(t):
        U = {}
        for x,i in edges:
            a = directions[x,i]
            angle = np.linalg.norm(a)*t
            perturb = np.r_[np.cos(angle), np.sin(angle)*a/np.linalg.norm(a)]
            U[x,i] = multiply(multiply(conjugate(gauges[x]), perturb), gauges[step(x,i)])
        return U

    def matrices(U):
        G = np.zeros((n, 3*len(interior)))
        L = np.zeros((n,n))
        for (x,i), b in blocks.items():
            y = step(x,i)
            for z, C in ((x, identity), (y, -rotation(U[x,i]))):
                if z in interior:
                    j = 3*interior.index(z)
                    G[b, j:j+3] = C
            L[b,b] = (8 - (x[i] in (0, side-1)))*identity
            for k in range(4):
                c = blocks.get((step(x,k),i))
                if c is not None:
                    L[b,c] = -rotation(U[x,k])
                    L[c,b] = L[b,c].T
        return G, L

    def force(U, second):
        F = np.zeros(n)
        H = np.zeros((n,n))
        d = np.zeros(n)
        for x in sites:
            for i,j in combinations(range(4),2):
                if max(x[i],x[j]) >= side:
                    continue
                face = [(x,i), (step(x,i),j), (step(x,j),i), (x,j)]
                V = [U[e] if k < 2 else conjugate(U[e]) for k,e in enumerate(face)]
                chord = np.linalg.norm(holonomy(V) - [1,0,0,0])
                terms = []
                for k,e in enumerate(face):
                    if e in blocks:
                        b = blocks[e]
                        d[b] += chord
                        for s,a in enumerate(basis):
                            deriv = multiply(a,V[k]) if k<2 else -multiply(V[k],a)
                            terms.append((b.start+s,k,a,deriv))
                for p,k,a,deriv in terms:
                    B = V.copy()
                    B[k] = deriv
                    F[p] -= holonomy(B)[0]
                    if second:
                        for q,r,_,second_deriv in terms:
                            C = B.copy()
                            if r == k:
                                C[k] = (multiply(a,second_deriv) if k<2
                                        else -multiply(second_deriv,a))
                            else:
                                C[r] = second_deriv
                            H[p,q] -= holonomy(C)[0]
        return F,H,d

    for t in (0., 1.e-5, .13):
        U = field(t)
        G, L = matrices(U)
        F, H, d = force(U, True)
        S = (H+H.T)/2
        residual = S + G @ G.T - L
        if t == 0.:
            assert np.max(np.abs(residual)) < 2.e-13
            assert np.max(np.abs(F)) < 2.e-13
            assert np.max(np.abs(S + G@G.T - matrices({e: np.eye(4)[0] for e in edges})[1])) > .1
        else:
            scale = 1 / np.sqrt(d)
            defect = np.linalg.eigvalsh(residual*scale[:,None]*scale[None,:])
            assert np.max(np.abs(defect)) < 16
            assert np.linalg.eigvalsh(S+16*np.diag(d))[0] > -1.e-10
            assert np.max(np.abs(H-H.T)) > t / 100
        if t == .13:
            # Check D_q F_p and D_q A using left increments at one link.
            e = varied[0]  # longitudinal neighbour exists
            q = blocks[e].start+1
            test = []
            for h in (-1.e-5, 1.e-5):
                U1 = dict(U)
                U1[e] = multiply(np.array([np.cos(h),0.,np.sin(h),0.]),U[e])
                L1 = matrices(U1)[1]
                test.append((force(U1, False)[0], L1, np.linalg.inv(L1+.1*np.eye(n))))
            dF,dL,dA = ((y-x)/2.e-5 for x,y in zip(*test))
            A = np.linalg.inv(L+.1*np.eye(n))
            assert np.max(np.abs(dF-H[:,q])) < 2.e-8
            assert np.max(np.abs(dA + A@dL@A)) < 2.e-8
            assert np.max(np.abs(dL)) > .01
        print(side, t, 'maximum entry of Hs + GG^t - L', '%.6g' % np.max(np.abs(residual)))


if __name__ == "__main__":
    for length in (2,3):
        check(length)
