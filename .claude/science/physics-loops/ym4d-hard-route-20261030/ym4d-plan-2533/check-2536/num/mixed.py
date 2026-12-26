"""Exact rational toy for (3) with unequal heights and a train.  Guide for the bookkeeping only.
Time circle of 2L rows, reversible symmetric kernel P, cut X=(row 0,row L).  Q_r = train letter at row n times mark q at row r (r<n<L).
Criterion: E[ p_r p_s ] equals the reflected word with central marks at rows -r and s, and the train letters at -n and n, EXACTLY, for all r,s.
And with the train separation growing, ratios approach those of the state selected by the letter."""
from fractions import Fraction as Fr
import itertools
S=4
P=[[Fr(5),Fr(2),Fr(1),Fr(0)],[Fr(2),Fr(4),Fr(1),Fr(1)],[Fr(1),Fr(1),Fr(3),Fr(3)],[Fr(0),Fr(1),Fr(3),Fr(4)]]
P=[[x/8 for x in r] for r in P]
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(S)) for j in range(S)] for i in range(S)]
I=[[Fr(int(i==j)) for j in range(S)] for i in range(S)]
pw=[I]
for _ in range(20): pw.append(mm(pw[-1],P))
diag=lambda v:[[v[i] if i==j else Fr(0) for j in range(S)] for i in range(S)]
q=diag([Fr(1),Fr(-2),Fr(3),Fr(-1)]); w=diag([Fr(2),Fr(1),Fr(1),Fr(5)])
L,n=8,6
tr=lambda A:sum(A[i][i] for i in range(S))
Z=tr(pw[2*L]) if 2*L<=20 else None
ok=True
for r,s in itertools.product(range(1,n),repeat=2):
    def half(h):                               # unnormalized E[Q_h ; x0,xL]
        return mm(mm(mm(mm(pw[h],q),pw[n-h]),w),pw[L-n])
    A,B=half(r),half(s)
    # E[p_r p_s] = sum_{x0,xL} (A/P^L)(B/P^L) * (P^L)^2 / Z
    lhs=sum(A[i][j]*B[i][j] for i in range(S) for j in range(S))/Z
    # reflected word around the circle: -L ... -n(w) -r(q) 0 s(q) n(w) ... L
    word=pw[L-n]
    for M in (w,pw[n-r],q,pw[r+s],q,pw[n-s],w,pw[L-n]): word=mm(word,M)
    ok&=(lhs==tr(word)/Z)
print("mixed-height reflected word identity exact for all",(n-1)**2,"pairs:",ok)
