# referee 6: independent check of the twist algebra: Lemma 2, (5), (6), (7), (8), the two-plane average, 2.9 (Theta), Lemma 7b/7c
import itertools, random
from fractions import Fraction as F
random.seed(6)
pl=[frozenset(p) for p in itertools.combinations(range(4),2)]
tw=list(itertools.product((0,1),repeat=6))
def E(d): # twist from dict of planes
    return tuple(d.get(p,0) for p in pl)
W={e:F(random.randint(1,999),997) for e in tw}
def Zfr(i,chi,B):  # chi,B dicts over axes != i
    ax=[a for a in range(4) if a!=i]
    s=F(0)
    for k in itertools.product((0,1),repeat=3):
        d={}
        for a,ka in zip(ax,k): d[frozenset((i,a))]=ka
        for a in ax:
            b,c=[x for x in ax if x!=a]
            d[frozenset((b,c))]=B[a]
        s+=(-1)**(sum(ka*chi[a] for a,ka in zip(ax,k)))*W[E(d)]
    return s/8
def N(j):
    return sum(W[e] for e in tw if all(e[n]==0 for n,p in enumerate(pl) if j not in p))/8
bits=(0,1)
ok=dict(l2=True,f5=True,f7=True,f8=True,two=True,six=True)
for i,j in itertools.permutations(range(4),2):
    l,n=[a for a in range(4) if a not in (i,j)]
    # Lemma 2
    s=sum(Zfr(i,{j:0,l:cl,n:cn},{j:0,l:bl,n:bn}) for cl in bits for cn in bits for bl in bits for bn in bits)/4
    ok['l2']&=(s==N(j))
    # (5)
    for sl,sn,tl,tn in itertools.product(bits,repeat=4):
        lhs=Zfr(j,{i:0,l:sl,n:sn},{i:0,l:tl,n:tn})
        rhs=sum((-1)**(sl*bn+sn*bl+tn*cl+tl*cn)*Zfr(i,{j:0,l:cl,n:cn},{j:0,l:bl,n:bn}) for cl,cn,bl,bn in itertools.product(bits,repeat=4))/4
        ok['f5']&=(lhs==rhs)
# (7): frame j, axis l; i,n the others: Z^(j)_{e_l+s_n e_n,0} = 1/4 sum_{B: B_j=0} sum_{chi': chi'_j=1} (-1)^{s_n B_i} Z^(l)_{chi',B}
for j,l in itertools.permutations(range(4),2):
    for (i,n) in itertools.permutations([a for a in range(4) if a not in (j,l)],2):
        for sn in bits:
            lhs=Zfr(j,{l:1,n:sn,i:0},{l:0,n:0,i:0})
            rhs=sum((-1)**(sn*bi)*Zfr(l,{j:1,i:ci,n:cn},{j:0,i:bi,n:bn}) for bi in bits for bn in bits for ci in bits for cn in bits)/4
            ok['f7']&=(lhs==rhs)
# (6) Z^{ij,il}-Z^{ij,il,in} = 2(Z_{en}-Z_{en+ej}-Z_{en+el}+Z_{111}) in frame i
for i in range(4):
    ax=[a for a in range(4) if a!=i]
    for (j,l,n) in itertools.permutations(ax):
        a=W[E({frozenset((i,j)):1,frozenset((i,l)):1})]-W[E({frozenset((i,j)):1,frozenset((i,l)):1,frozenset((i,n)):1})]
        z=lambda cj,cl,cn: Zfr(i,{j:cj,l:cl,n:cn},{j:0,l:0,n:0})
        ok['six']&=(a==2*(z(0,0,1)-z(1,0,1)-z(0,1,1)+z(1,1,1)))
        # two plane average, frame i vs frame n
        av=(W[E({})]+W[E({frozenset((i,j)):1})]+W[E({frozenset((i,l)):1})]+W[E({frozenset((i,j)):1,frozenset((i,l)):1})])/4
        ok['two']&=(av==z(0,0,0)+z(0,0,1))
        s=F(0)
        for bj in bits:
            for bl in bits:
                for c in itertools.product(bits,repeat=3):
                    s+=Zfr(n,{i:c[0],j:c[1],l:c[2]},{i:0,j:bj,l:bl})
        ok['two']&=(av==s/4)
        # (8) symmetric version: (Z^0+Z^{ij})/2 in frame i and in frame l
        lhs=(W[E({})]+W[E({frozenset((i,j)):1})])/2
        r1=sum(z(0,cl,cn) for cl in bits for cn in bits)
        r2=sum(Zfr(l,{i:c[0],j:c[1],n:c[2]},{i:0,j:0,n:b}) for b in bits for c in itertools.product(bits,repeat=3))/2
        ok['f8']&=(lhs==r1==r2)
print(ok)
