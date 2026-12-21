"""JN131. Independent checks of a shifted Z2 gauge strip. Run with Python and NumPy."""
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

def cap(k, end_state):
    t = n*k
    # Sum all exterior y, lower and upper time, and two crossing edges.
    z = signs(5*n).reshape(-1, 5, n)
    y, a, b, lo, hi = z.transpose(1,0,2)
    cross = lo*hi*y
    q_ext = y*np.roll(y,-1,1)*a*b
    labels = pack(np.column_stack((q_ext,a.prod(1))))
    ext = np.sqrt(weight(q_ext).prod(1))*end_state[labels]*np.sqrt(2**(n+1))
    al = lo*np.roll(lo,-1,1)*a
    ah = hi*np.roll(hi,-1,1)*b
    table = {}
    def block(u, v, w, end):
        key = tuple(u)+tuple(v)+tuple(w)+(end,)
        if key not in table:
            p = weight(cross*u)
            # At the join each block pays one half with its own closure.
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
# Same total width. First contract in ordinary time. All endpoint
# plaquettes and the y-edge signs at three interface planes are independent
# uniform coordinates before the weights. The unused rail gauge cancels.
L, R = 1, 2
d = L+2*R
T, _ = transfer(d, False)
U = np.linalg.matrix_power(T,n)
z = signs(2*d+3)
a,b = z[:,:d],z[:,d:2*d]
u,v,r = z[:,-3:].T

def replica(s,t,shift,broken=False):
    target = s.copy()
    target[:,R:R+L+shift] = t[:,R:R+L+shift]
    target[:,R-1] *= u
    if not broken:
        target[:,R+L+shift] *= (r if shift else v)
    return U[pack(s),pack(target)]

def law(j,broken=False):
    return replica(a,b,j,broken)*replica(b,a,j,broken)
before, after = law(0), law(1)
# Conditional expectation of exp(-J) given the displayed initial data.
rn = np.average(after/before,weights=before)
assert np.average(before/after,weights=before)>1>rn
assert abs(law(1,True).sum()/before.sum()-rn)>1e-5

# Second contract along x, with reflected but unequal exteriors.
left = cap(2,K@w)
right = cap(2,w)
for j, data, end in ((0,before,left),(1,after,right)):
    np.testing.assert_allclose((4**d)*data.mean(),
        left@np.linalg.matrix_power(D,L+j)@end,rtol=5e-12,atol=0)
np.testing.assert_allclose(rn, (left@D@D@right)/(left@D@left),rtol=1e-12)
assert abs((left@D@D@left)/(left@D@left)-rn)>1e-3

# Limiting normalized caps and the decreasing defect.
val, psi = np.linalg.eigh(K)
phi = psi[:,-1]
cap_inf = cap(2,phi*(phi@w))
M = D/np.exp(F2)
q = []
for i in range(1,9):
    amp = cap_inf@np.linalg.matrix_power(M,i)@cap_inf
    amp1 = cap_inf@np.linalg.matrix_power(M,i+1)@cap_inf
    q.append(2*F-F2+np.log(amp/amp1))
assert np.all(np.diff(q)<1e-12) and q[0]>q[-1]
assert q[-1]>=2*F-F2-1e-12
assert 2*F-F2>0
Qr = K/np.exp(F)
for j in (12,16):
    left = cap(2,np.linalg.matrix_power(Qr,j)@w)
    right = cap(2,np.linalg.matrix_power(Qr,j-1)@w)
    defect = 2*F-np.log((left@D@D@right)/(left@D@left))
    np.testing.assert_allclose(defect,q[0],atol=2e-7)
print('JN131: common geometry, unequal caps, wrong closure, power sign and slope passed')
