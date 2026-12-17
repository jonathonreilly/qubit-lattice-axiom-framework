"""SC56. Exact seam, bisection and Haar moment diagnostics."""
from itertools import product, combinations
from fractions import Fraction as F
from math import ceil, comb

# Independent open-arc proposals of probabilities 1/3, 2/3.
prob=[F(1,3),F(2,3)]
w=[[F(1,2),F(1,8)],[F(1,5),F(2,5)]]
mass=[sum(prob[i]*w[i][j] for i in (0,1))/2 for j in (0,1)]
posterior=mass[0]/sum(mass)
wrong=sum(prob[i]*w[i][0]/sum(w[i]) for i in (0,1))
assert posterior!=wrong
expectation=(2*posterior-1)**2
assert 2*posterior-1!=0 and expectation<1
print("posterior plus, reuse error, fresh product, copied",
      posterior,wrong-posterior,expectation,1)
# Truncate two independent rejection loops, output +1 on timeout.
p=sum(mass)
for N in [2,8,32]:
    done=sum((i-1)*p*p*(1-p)**(i-2) for i in range(2,N+1))
    upper=done*expectation+1-done
    assert expectation <= upper <= expectation+4/(p*N)
    print("trials, stopped mean",N,format(float(upper),".8g"))

# Q8 encoding: signs +/-1,2,3,4 for 1,i,j,k.
group=[1,-1,2,-2,3,-3,4,-4]
table=[[1,2,3,4],[2,-1,4,-3],[3,-4,-1,2],[4,3,-2,-1]]
def mul(a,b):
    return (1 if a*b>0 else -1)*table[abs(a)-1][abs(b)-1]


def inv(a):
    return a if abs(a)==1 else -a


def weight(q):
    return F(1) if q==1 else (F(1,9) if q==-1 else F(1,3))


z=sum(map(weight,group))/len(group)
for left,right in [(2,-3),(-4,1),(1,1)]:
    total=F(0)
    for a,b,c in product(group,repeat=3):
        u=mul(mul(a,left),mul(inv(b),right))
        v=mul(mul(b,right),mul(inv(c),left))
        total+=weight(u)*weight(v)
    assert total/len(group)**3==z*z
print("three translated Q8 trees have mass",z*z)

# Each link-base face assigned at the first separating split only.
sizes=(4,5,6,7)
faces=[]
def step(x,i):
    return tuple((v+(j==i))%sizes[j] for j,v in enumerate(x))
for x in product(*map(range,sizes)):
    for i,j in combinations(range(4),2):
        faces.append((x,step(x,i),step(x,j)))


def split(box,indices,price):
    side=max(hi-lo for lo,hi in box)
    if side==1:
        assert not indices
        return 0,price
    mid=[lo+(hi-lo)//2 for lo,hi in box]
    keys=lambda x:tuple(t>=u for t,u in zip(x,mid))
    local={}
    count=0
    for i in indices:
        a,b,c=map(keys,faces[i])
        if a==b==c:
            local.setdefault(a,[]).append(i)
        else:
            count+=1
    assert count<=24*side**3
    price+=side**3
    longest=price
    for key,sub in local.items():
        small=[(m,hi) if k else (lo,m) for k,(lo,hi),m in zip(key,box,mid)]
        tmp,more=split(small,sub,price)
        count+=tmp
        longest=max(longest,more)
    return count,longest


n,c=split([(0,s) for s in sizes],range(len(faces)),0)
assert n==len(faces) and 19*c<=27*max(sizes)**3
for i in range(2,10001):
    assert 3*ceil(i/2)<=2*i
assert F(48*27,19)+24<94
# One-coordinate even moments have the semicircle Catalan formula.
q=F(1)
for i in range(20):
    assert q==F(comb(2*i,i),4**i*(i+1))
    q*=F(2*i+1,2*(i+2))
print("assigned faces, largest path price, Haar moments",n,c,20)
