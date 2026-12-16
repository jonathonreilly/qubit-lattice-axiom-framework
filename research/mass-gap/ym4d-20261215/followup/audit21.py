"""Small disjoint-square code diagnostic for the audit21 negative control."""
import itertools
import math
import numpy as np

m = 2
b = 2**m
wt = lambda x: 4 * int(x).bit_count()
a = 0.2
t = 2*a
eta = 0.8
u = 20000
eps = u ** -2
A = np.array([[1., eps], [eps, 1.]])
L = [A.T @ np.diag([a**wt(x), float(x==0)]) @ A for x in range(b)]
C = np.block([[L[x^y] for y in range(b)] for x in range(b)])
assert np.min(C)>0
# Character positivity is checked directly, not via tiny full-matrix eigenvalues.
for q in range(b):
    Bq = sum((-1)**((q&x).bit_count()) * L[x] for x in range(b))
    assert np.min(np.linalg.eigvalsh(Bq)) > 0
cmin, cmax = np.min(C), np.max(C)
R = cmax/cmin
L0 = max(1., R*a**(-max(map(wt,range(b)))))
# Conservative h as in the note.
K=b*np.linalg.norm(C,2)
h=min(1/(2*(b-1)*R**2*(L0**2-1)), (12*2*b*u*u*K)**-2, 1.)
assert 1+h*(b-1)*R**2*(L0**2-1)<=2
W=np.diag([1.,1.]+[math.sqrt(h)]*(2*b-2))
S=[W@np.block([[L[x^y^w] for y in range(b)] for x in range(b)])@W for w in range(b)]
assert min(np.min(X) for X in S)>0
for w,x,y,i,j in itertools.product(range(1,b),range(b),range(b),range(2),range(2)):
    assert L[x^y^w][i,j]/L[x^y][i,j] <= a**wt(w)*L0**((x!=0)+(y!=0))*(1+1e-10)
# Exhaust the word histories of P=3,4. No stationarity estimate enters.
for P in [3,4]:
    den=np.trace(np.linalg.matrix_power(S[0],P))
    for ws in itertools.product(range(b),repeat=P):
        prod=np.eye(2*b)
        for w in ws: prod=prod@S[w]
        assert np.trace(prod)/den<=t**sum(map(wt,ws))*(1+1e-10)
# True top normalization independent at each eta. Matrix powers not needed.
def heat(mat):
    ev=np.linalg.eigvalsh(mat)
    assert np.min(ev)>-1e-10
    ev=np.maximum(ev,0.)
    return sum((ev/max(ev))**u)
G=sum((a*eta)**wt(w) for w in range(b))
H0=S[0]
H1=sum(eta**wt(w)*S[w] for w in range(b))
assert heat(H0) > 1.999
assert heat(H1) < 1.001
assert G >= (1+(a*eta)**4)**m-1e-12
# The sign-trivial slow factor cancels in signed-history ratios but its
# normalized heat survives. Choose massless-style energy 1/u.
Rslow=np.diag([1.,math.exp(-1/u)])
slowheat=heat(Rslow)
assert abs(slowheat-(1+math.exp(-1)))<1e-10
assert abs(heat(np.kron(H1,Rslow))-heat(H1)*slowheat)<1e-9
for w in range(b):
    ratio=np.trace(S[w]@S[0]@S[0])/np.trace(S[0]@S[0]@S[0])
    T0=np.kron(S[0],Rslow)
    Tw=np.kron(S[w],Rslow)
    ratio_tensor=np.trace(Tw@T0@T0)/np.trace(T0@T0@T0)
    assert abs(ratio-ratio_tensor)<1e-12
print("AU21 exact group Fourier positivity, arbitrary short signed histories and strict pin: pass")
print("AU21 actual top-normalized heat crossover, trivial slow factor: pass")
