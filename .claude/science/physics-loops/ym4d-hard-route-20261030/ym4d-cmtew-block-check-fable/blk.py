"""Row 2428 (cmtew-block-check-fable): independent one-loop stiffness code.

Data path: exact quaternion words -> automatic differentiation of each local
energy term (no hand vertex tables) -> Bloch assembly on the ordered-tree
slice -> finite external momentum p.

Conventions (zero-based axes): the score wave lives on coarse links of axis 1
("direction 2" of the notes) and carries momentum p along axis 0 ("e_1").
Fine site v = 3x + r, r in {-1,0,1}^4; a fine link (v, mu) belongs to the cell
of its base v.  Ordered tree: path from the root 3x to 3x + r moves along axis
0 first, then 1, 2, 3.  A link (r, mu) is a tree link iff it is internal
(r_mu in {-1,0}) and r_nu = 0 for all nu > mu.

Floating point only: a guide, never a proof step.
"""
import itertools
import numpy as np
import torch

torch.set_default_dtype(torch.float64)

U_W = 13.0 / 25.0   # straight weight
D_W = 2.0 / 25.0    # detour weight

# ----------------------------------------------------------------- geometry
RES = list(itertools.product([-1, 0, 1], repeat=4))          # lexicographic
RES_INDEX = {r: i for i, r in enumerate(RES)}


def split(v):
    x = tuple((c + 1) // 3 for c in v)
    r = tuple(c - 3 * xx for c, xx in zip(v, x))
    return x, r


def is_tree(r, mu):
    if r[mu] == 1:
        return False
    return all(r[nu] == 0 for nu in range(mu + 1, 4))


ALL_TYPES = [(r, mu) for r in RES for mu in range(4)]          # 324
FREE_TYPES = [t for t in ALL_TYPES if not is_tree(*t)]         # 244
FREE_INDEX = {t: i for i, t in enumerate(FREE_TYPES)}
ALL_INDEX = {t: i for i, t in enumerate(ALL_TYPES)}
NF = len(FREE_TYPES)
assert NF == 244 and len(ALL_TYPES) == 324


def add(v, mu, n=1):
    w = list(v)
    w[mu] += n
    return tuple(w)


def locate(v, mu):
    """fine link (v, mu) -> (cell offset, free index or -1, all index)."""
    x, r = split(v)
    t = (r, mu)
    return x, FREE_INDEX.get(t, -1), ALL_INDEX[t]


def plaquette_slots(v, mu, nu):
    """oriented word U(v,mu) U(v+mu,nu) U(v+nu,mu)^-1 U(v,nu)^-1, mu<nu."""
    return [(v, mu, +1), (add(v, mu), nu, +1), (add(v, nu), mu, -1), (v, nu, -1)]


def pin_slots(nu, x=(0, 0, 0, 0)):
    """33 slots of the pin on coarse link (x, nu): straight path (3), then the
    six detours in the order +mu1, -mu1, +mu2, -mu2, +mu3, -mu3 (5 each)."""
    o = tuple(3 * c for c in x)
    sl = [(o, nu, +1), (add(o, nu), nu, +1), (add(o, nu, 2), nu, +1)]
    end = add(o, nu, 3)
    for mu in [m for m in range(4) if m != nu]:
        a = add(o, mu)
        sl += [(o, mu, +1), (a, nu, +1), (add(a, nu), nu, +1),
               (add(a, nu, 2), nu, +1), (end, mu, -1)]
        a = add(o, mu, -1)
        sl += [(a, mu, -1), (a, nu, +1), (add(a, nu), nu, +1),
               (add(a, nu, 2), nu, +1), (add(end, mu, -1), mu, +1)]
    return sl


PIN_SIGNS = [s for (_, _, s) in pin_slots(0)]
PIN_PATHS = [[0, 1, 2]] + [list(range(3 + 5 * j, 8 + 5 * j)) for j in range(6)]
PIN_WEIGHTS = [U_W] + [D_W] * 6


class Term:
    """a local energy term anchored in cell 0."""

    def __init__(self, kind, slots, label):
        self.kind = kind            # 'plaq' or 'pin'
        self.label = label
        self.slots = slots
        loc = [locate(v, mu) for (v, mu, s) in slots]
        self.cell = np.array([l[0] for l in loc], dtype=np.int64)   # [S,4]
        self.free = np.array([l[1] for l in loc], dtype=np.int64)   # [S]
        self.allidx = np.array([l[2] for l in loc], dtype=np.int64)
        self.sign = np.array([s for (_, _, s) in slots], dtype=np.int64)
        self.axis = np.array([mu for (_, mu, _) in slots], dtype=np.int64)


def build_terms():
    terms = []
    for r in RES:
        for mu in range(4):
            for nu in range(mu + 1, 4):
                terms.append(Term('plaq', plaquette_slots(r, mu, nu), (r, mu, nu)))
    for nu in range(4):
        terms.append(Term('pin', pin_slots(nu), nu))
    return terms


# -------------------------------------------------------------- quaternions
def qmul(a, b):
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return torch.stack([
        a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3,
        a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
        a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1,
        a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0], dim=-1)


_CONJ = torch.tensor([1.0, -1.0, -1.0, -1.0])


def qconj(a):
    return a * _CONJ


def qexp(X):
    """exp of an imaginary quaternion X in R^3; entire series in s = |X|^2
    (exact for all derivatives used here, which are of order <= 2 in X at 0
    for free slots; kept to order s^6 so finite tests are accurate too)."""
    s = (X * X).sum(-1)
    c = 1 - s / 2 + s**2 / 24 - s**3 / 720 + s**4 / 40320 - s**5 / 3628800 + s**6 / 479001600
    sn = 1 - s / 6 + s**2 / 120 - s**3 / 5040 + s**4 / 362880 - s**5 / 39916800 + s**6 / 6227020800
    return torch.cat([c.unsqueeze(-1), sn.unsqueeze(-1) * X], dim=-1)


def qexpT(A):
    """exp(A T) with T the first imaginary unit."""
    z = torch.zeros_like(A)
    return torch.stack([torch.cos(A), torch.sin(A), z, z], dim=-1)


def links(X, A, mask=None):
    """U_s = exp(X_s) exp(A_s T); mask[s]=0 freezes the fluctuation."""
    if mask is not None:
        X = X * mask.unsqueeze(-1)
    return qmul(qexp(X), qexpT(A))


def plaq_energy(X, A, mask=None):
    """X [4,3], A [4]; word U0 U1 U2^-1 U3^-1; q = 1 - Re."""
    U = links(X, A, mask)
    W = qmul(qmul(U[0], U[1]), qmul(qconj(U[2]), qconj(U[3])))
    return 1 - W[0]


def pin_paths(U):
    out = []
    for path in PIN_PATHS:
        P = None
        for s in path:
            g = U[s] if PIN_SIGNS[s] > 0 else qconj(U[s])
            P = g if P is None else qmul(P, g)
        out.append(P)
    return out


def pin_mean(U):
    Ps = pin_paths(U)
    Aq = PIN_WEIGHTS[0] * Ps[0]
    for wgt, P in zip(PIN_WEIGHTS[1:], Ps[1:]):
        Aq = Aq + wgt * P
    return Aq


def pin_energy(X, A, b, mask=None):
    """X [33,3], A [33], b scalar: q(M^-1 V), V = exp(b T), M = polar mean."""
    U = links(X, A, mask)
    Aq = pin_mean(U)
    nrm = torch.sqrt((Aq * Aq).sum())
    V = torch.stack([torch.cos(b), torch.sin(b), torch.zeros_like(b), torch.zeros_like(b)])
    return 1 - (Aq * V).sum() / nrm


def pin_energy_matched(X, A, mask=None):
    """pin centred at the polar image of the background: V = M(exp(A T))."""
    U = links(X, A, mask)
    Aq = pin_mean(U)
    nrm = torch.sqrt((Aq * Aq).sum())
    U0 = links(torch.zeros_like(X), A, None)
    A0 = pin_mean(U0)
    V = A0 / torch.sqrt((A0 * A0).sum())
    return 1 - (Aq * V).sum() / nrm
