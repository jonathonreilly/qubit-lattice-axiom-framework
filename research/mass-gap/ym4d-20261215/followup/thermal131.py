"""TH131. Enumerated Z2 gauge strip and analytic controls. Run with Python and NumPy."""
from itertools import product
import numpy as np

beta = 0.69
n = 2  # Shorter toy period to enumerate both replica closures.
def signs(d):
    return np.array(list(product((1, -1), repeat=d)), dtype=int)

def pack(z):
    return ((1-z)//2) @ (2**np.arange(z.shape[1]-1, -1, -1))

def weight(z):
    return np.exp(beta*(z-1))

def transfer(d, circle):
    # y has two vertices. On a strip the independent invariants are d
    # plaquettes. On a cylinder add the winding of the lower rail.
    v = d if circle else d+1
    z = signs(v+2*d)
    y, a, b = z[:, :v], z[:, v:v+d], z[:, v+d:]
    q = y[:, :d]*np.roll(y, -1, axis=1)[:, :d]*a*b
    if circle:
        q = np.column_stack((q, a.prod(1)))
    w = np.bincount(pack(q), weights=weight(z).prod(1))/len(z)
    i = np.arange(len(w))
    u = np.sqrt(weight(signs(len(q[0]))[:, :d]).prod(1))
    return u[:, None]*w[i[:, None] ^ i]*u, u/np.sqrt(len(w))

def reduced(L):
    # Exterior rail edges and y edges are traced in each block. The two
    # endpoint y edges are kept. Fibres of each invariant list have equal size.
    T, _ = transfer(L+2, False)
    Z = np.linalg.matrix_power(T, n)
    p = signs(L+2)
    B = np.zeros_like(Z)
    for a, b in signs(2):
        j = pack(p*np.array([a]+[1]*L+[b]))
        B += Z[np.ix_(j,j)]/4
    np.testing.assert_allclose(np.trace(B), np.trace(Z), rtol=1e-12)
    return B

def cap(k, wrong=False):
    t = n*k
    # Sum all exterior y, lower and upper time, and two crossing edges.
    z = signs(5*n).reshape(-1, 5, n)
    y, a, b, lo, hi = z.transpose(1,0,2)
    cross = lo*hi*y
    ext = weight(y*np.roll(y,-1,1)*a*b).prod(1)
    al = lo*np.roll(lo,-1,1)*a
    ah = hi*np.roll(hi,-1,1)*b
    table = {}
    def block(u, v, w, end):
        key = tuple(u)+tuple(v)+tuple(w)+(end,)
        if key not in table:
            p = weight(cross*u)
            # At the join each block pays one half with its own closure.
            if not wrong:
                p[:, 0] = np.sqrt(p[:, 0]*weight(cross[:, 0]*end))
            table[key] = (ext*(p*weight(al*v)*weight(ah*w)).prod(1)).mean()
        return table[key]
    # Project onto invariant coordinates only after both half factors.
    Z = signs(3*t)
    Y, A, C = Z.reshape(-1,3,t).transpose(1,0,2)
    q = Y*np.roll(Y,-1,1)*A*C
    idx = pack(np.column_stack((q,A.prod(1))))
    u = np.sqrt(weight(q).prod(1))
    for i in range(0,t,n):
        sl = slice(i,i+n)
        u *= [block(y[sl],a[sl],b[sl],y[(i+n)%t]) for y,a,b in zip(Y,A,C)]
    return np.bincount(idx,weights=u)*np.sqrt(2**(t+1))/len(Z)

K, w = transfer(n, True)
D, _ = transfer(2*n, True)
F, F2 = [np.log(np.linalg.eigvalsh(x)[-1]) for x in (K,D)]
v, wrong = cap(2), cap(2, True)
W, H, amp = [], [], []
for L in (1, 2):
    B = reduced(L)
    Z = np.trace(B)
    r = np.trace(B@B)
    M = np.linalg.matrix_power(D,L)
    np.testing.assert_allclose(Z, w@np.linalg.matrix_power(K,L+2)@w, rtol=1e-11, atol=0)
    np.testing.assert_allclose(r, v@M@v, rtol=1e-11, atol=0)
    assert abs(wrong@M@wrong/r-1) > 1e-4
    W.append(np.log(Z))
    H.append(2*np.log(Z)-np.log(r))
    amp.append(np.log(v@M@v)-L*F2)
eps = F-(W[1]-W[0])
extra = amp[0]-amp[1]
assert eps > 0 and extra > 0
np.testing.assert_allclose(H[1]-H[0]+2*eps, 2*F-F2+extra, atol=1e-12)
assert abs(H[1]-H[0]-2*eps-(2*F-F2+extra)) > 1e-7
for t in (8,16,32,64):
    # Tensor-product min entropy difference and a hidden global factor.
    L = t
    rate = np.log1p(np.exp(-0.25*t))
    h = lambda s: (s+1)*rate+np.log1p(np.exp(-t/L**2))
    np.testing.assert_allclose(h(2*L)-h(L), L*rate, atol=1e-14)
    assert (2*t-t)**2*L*t**(-3) == 1
print('TH131: open gauge strip, replica caps, signed defect, bad join and controls passed')
