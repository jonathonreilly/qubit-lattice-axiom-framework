"""Referee K: exact absorption probabilities of the copying process of the Lemma (one axis), with fractions.
State: labels (h_0,h_1,h_2; b_01,b_12,b_20).  Step: choose a centre i (1/3 each) and copy j->k or k->j (1/2 each):
   h_k:=h_j, b_ik:=b_ij  or  h_j:=h_k, b_ij:=b_ik ; b_jk stays."""
from fractions import Fraction as F
from collections import defaultdict
bond={frozenset((0,1)):0,frozenset((1,2)):1,frozenset((0,2)):2}
def moves(st):
    h,b=st
    for i in range(3):
        j,k=[x for x in range(3) if x!=i]
        for (s,d) in ((j,k),(k,j)):
            h2=list(h);b2=list(b)
            h2[d]=h[s]; b2[bond[frozenset((i,d))]]=b[bond[frozenset((i,s))]]
            yield (tuple(h2),tuple(b2)),F(1,6)
start=((0,1,2),('01','12','20'))
# collect reachable states
S={start};st=[start]
while st:
    x=st.pop()
    for y,_ in moves(x):
        if y not in S:S.add(y);st.append(y)
S=list(S);idx={s:i for i,s in enumerate(S)}
absb=[s for s in S if len(set(s[0]))==1 and len(set(s[1]))==1]
print("reachable states",len(S),"absorbing",len(absb))
# solve linear system for absorption probabilities from start: expected visits via Gaussian elimination
tr=[s for s in S if s not in absb];ti={s:i for i,s in enumerate(tr)};n=len(tr)
# solve P_abs(s)=sum p P_abs(s')
res={}
A=[[F(0)]*(n+len(absb)) for _ in range(n)]
for s in tr:
    r=ti[s];A[r][r]+=1
    for y,p in moves(s):
        if y in ti:A[r][ti[y]]-=p
        else:A[r][n+absb.index(y)]+=p
for c in range(n):
    p=next(r for r in range(c,n) if A[r][c]!=0);A[c],A[p]=A[p],A[c]
    q=A[c][c];A[c]=[v/q for v in A[c]]
    for r in range(n):
        if r!=c and A[r][c]!=0:
            q=A[r][c];A[r]=[x-q*y for x,y in zip(A[r],A[c])]
row=A[ti[start]]
for a,s in enumerate(absb): print("all layers =",s[0][0]," all bonds =",s[1][0]," probability",row[n+a])
print("sum",sum(row[n:]))
# conditional on the first step copying 1->2 (centre 0)
s1=((0,1,1),('01','12','01'))
print("after the first step (centre 0, copy 1 onto 2):",{(s[0][0],s[1][0]):str(A[ti[s1]][n+a]) for a,s in enumerate(absb) if A[ti[s1]][n+a]!=0})
