from fractions import Fraction as F
from itertools import product
eta=F(1,3); Q=range(8)
wt=lambda w:w.bit_count()
chi=lambda x,y:(-1)**wt(x&y)
rho=[sum(eta**wt(w)*chi(i,w) for w in Q)/8 for i in Q]
raw=[eta**wt(w)*F(1,10)**wt(w) for w in Q]; Z=sum(raw); p=[x/Z for x in raw]
nu=[rho[i]*sum(p[w]*eta**(-wt(w))*chi(i,w) for w in Q) for i in Q]
assert sum(nu)==1 and min(nu)>=0
assert sum(nu[i]**2/rho[i] for i in Q)==sum(p[w]*p[v]*eta**(-2*wt(w&v)) for w,v in product(Q,repeat=2))
for i,j in product(Q,repeat=2):
    c=sum(eta**wt(w^v)*chi(i,w)*chi(j,v) for w,v in product(Q,repeat=2))
    assert c==(8*sum(eta**wt(w)*chi(i,w) for w in Q) if i==j else 0) and c>=0
for t,h in product([F(1,20),F(1,5)],[F(1,40),F(1,10),F(3,4)]):
    for w,v in product(Q,repeat=2):
        assert h**wt(w^v)*t**(wt(w)+wt(v))<=max(t*t,h*t)**wt(w|v)
print('Exact independent replica chi-square identity, joint PSD Fourier factor and colored union weight: pass.')
