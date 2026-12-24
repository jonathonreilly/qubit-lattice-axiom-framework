import os
A=[int(x) for x in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"refK_count_weights.txt"))]
def pol(d):
    p=[1]
    for i in range(81):
        s=1 if i>=d else -1
        q=p+[0]
        for j in range(len(p)): q[j+1]+=s*p[j]
        p=q[:15]
    return p
N=[0]*15
for d,a in enumerate(A):
    if a:
        p=pol(d)
        for m in range(15): N[m]+=a*p[m]
assert all(x%2**29==0 for x in N)
N=[x//2**29 for x in N]
print("boundaries c with m links:",{m:N[m] for m in range(15) if N[m]})
print("4..10 links:",sum(N[1:11]))
