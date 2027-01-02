# Exact integer arithmetic for the iteration counts (row 2206). Guide plus exact checks.
from fractions import Fraction as Fr
def target(q): return Fr(q-1, 81*q**4)          # consumer: d_q <= (q-1)/(81 q^4)
def J_sharp(q):   # d_q(2^J D) <= (7/10)^(2^J)/1050 (telescope + s_J bound)
    J=0
    while not (Fr(7,10)**(2**J)/1050 <= target(q)): J+=1
    return J
def J_iter1(q):   # iterate (1) itself: 1200 d_{J+1} <= (1200 d_J)^2, 1200 d_0 <= 3/4
    J=0
    while not (Fr(3,4)**(2**J)/1200 <= target(q)): J+=1
    return J
def k_1a(q):      # iterate (1a): d <= (7/15)^k /1600
    k=0
    while not (Fr(7,15)**k/1600 <= target(q)): k+=1
    return k
def a_Lsteps(q,L): # direct: side L^a D, k=floor(log2 L^a), d <= (1/300)(7/10)^(2^k-1)
    a=0
    while True:
        k=(L**a).bit_length()-1
        if Fr(1,300)*Fr(7,10)**(2**k-1) <= target(q): return a,k
        a+=1
print("q=256: J_sharp",J_sharp(256),"J_iter(1)",J_iter1(256),"k_(1a)",k_1a(256))
# check J=5 fails, J=6 passes, sharp bound
for J in (5,6):
    print(" J",J,"bound/target =", float(Fr(7,10)**(2**J)/1050/target(256)))
print("q=256 L-steps (L=13,17,19,63,65):",[ (L,a_Lsteps(256,L)) for L in (13,17,19,63,65)])
rows=[]
prev=None
for L in range(13,100001,2):
    q=L**3
    js=J_sharp(q)
    if js!=prev:
        rows.append((L,js,J_iter1(q),k_1a(q),a_Lsteps(q,L))); prev=js
for r in rows: print("q=L^3 from L=%d: J_sharp=%d J_iter(1)=%d k_(1a)=%d (a,k)_Lsteps=%s"%r)
for L in (13,15,17,19,21,101,1001):
    q=L**3; print(" L",L,"J_sharp",J_sharp(q),"J_iter1",J_iter1(q),"k_1a",k_1a(q),"Lsteps",a_Lsteps(q,L))
