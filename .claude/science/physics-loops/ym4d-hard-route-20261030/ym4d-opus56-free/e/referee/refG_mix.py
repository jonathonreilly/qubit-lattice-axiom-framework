# exact law of (label of horizontals, label of bonds) at absorption for the period-three reflection process, one axis
from fractions import Fraction as F
import itertools
def step(al,be,i,j):
    k=3-i-j; a=list(al); b=list(be); a[k]=al[j]; b[j]=be[k]; return tuple(a),tuple(b)
# in the z-labelling of the text: horizontals of layer j carry label j, the bond opposite to layer z carries label z
start=((0,1,2),(0,1,2))
S=[start]; idx={start:0}
for s in S:
    for i,j in itertools.permutations(range(3),2):
        t=step(*s,i,j)
        if t not in idx: idx[t]=len(S); S.append(t)
absb=[s for s in S if len(set(s[0]))==1 and len(set(s[1]))==1]
print("states",len(S),"absorbing",len(absb))
# solve h = P h by exact Gaussian elimination for each absorbing (a,b)
n=len(S)
def solve(target):
    A=[[F(0)]*(n+1) for _ in range(n)]
    for r,s in enumerate(S):
        if s in absb: A[r][r]=F(1); A[r][n]=F(1 if s==target else 0); continue
        A[r][r]+=1
        for i,j in itertools.permutations(range(3),2): A[r][idx[step(*s,i,j)]]-=F(1,6)
    for c in range(n):
        p=next(r for r in range(c,n) if A[r][c]!=0); A[c],A[p]=A[p],A[c]
        iv=1/A[c][c]; A[c]=[x*iv for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]!=0:
                f=A[r][c]; A[r]=[x-f*y for x,y in zip(A[r],A[c])]
    return A[0][n]
q={}
for s in absb:
    q[(s[0][0],s[1][0])]=solve(s)
for k in sorted(q): print("P(horizontal label %d, bond label %d) = %s"%(k[0],k[1],q[k]))
print("marginals",[sum(q.get((a,b),0) for b in range(3)) for a in range(3)],[sum(q.get((a,b),0) for a in range(3)) for b in range(3)])
print("q0(delta=b-a):",[sum(q.get((a,(a+d)%3),0) for a in range(3)) for d in range(3)])
