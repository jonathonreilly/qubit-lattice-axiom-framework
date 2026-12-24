# Lemma NA in the form with any number h of copies (tau = h/d):
#   sum_{j<=[tau]}(1-w_{1,j}) + (tau-[tau]) (1-w_{1,[tau]+1}) <= 2 sum_{i<=h}(1-w_{rho,i})
# in particular (h = d+1)  1-w_{1,2} <= 2 d sum_{i<=d+1}(1-w_{rho,i}).
# Same chains and the same exact Z_2 theory as before; only the compared sums are changed.
import numpy as np, os, sys
here=os.path.dirname(os.path.abspath(__file__))
def left(loss,h,d):            # loss = increasing list 1-w on invariants, padded by 1
    f=h//d; a=list(loss[:f])+[1.0]*max(0,f-len(loss)); nxt=loss[f] if f<len(loss) else 1.0
    return sum(a)+(h/d-f)*nxt
src=open(os.path.join(here,'na_symmetry_test.py')).read()
old="""            for k in range(1,len(w1)+1):
                h=k*d
                wi=w[:h]; missing=h-len(wi)
                rhs=2*d*(np.sum(1-wi)+missing); lhs=np.sum(1-w1[:k])
"""
new="""            for h in range(1,len(w)+1):
                rhs=2*np.sum(1-w[:h]); lhs=left(1-w1,h,d)
"""
assert src.count(old)==1
print('--- random chains'); exec(compile(src.replace(old,new),'chains','exec'),{'__name__':'x','left':left}); sys.stdout.flush()
src=open(os.path.join(here,'z2_rest_test.py')).read()
old="""                for k in range(1,len(S)+1):
                    h=k*d; rhs=2*d*(W[:h].sum()+max(0,h-len(W))); lhs=S[:k].sum()
"""
new="""                for h in range(1,len(W)+1):
                    rhs=2*W[:h].sum(); lhs=left(S,h,d)
"""
assert src.count(old)==1
print('--- Z_2 theory'); exec(compile(src.replace(old,new),'z2','exec'),{'__name__':'x','left':left})
# sharpness of the count |G|: G acting freely on one orbit has only the constant invariant function,
# while all |G| levels can be arbitrarily low.
import itertools
G=list(itertools.permutations(range(3))); idx={g:i for i,g in enumerate(G)}; eps=1e-3
mul=lambda p,q: tuple(p[i] for i in q)
P=np.eye(6)*(1-3*eps)
for g in G:
    for s in [(1,0,2),(0,2,1),(2,1,0)]: P[idx[g],idx[mul(g,s)]]+=eps
print('--- one free orbit of S_3: losses',np.round(np.sort(1-np.linalg.eigvalsh(P)),6),'(6 = |G| low levels, one invariant)')
print('cube group: sum d^2 =',4*1+2*4+4*9,' max of 2d(d+1) =',max(2*d*(d+1) for d in (1,2,3)))
