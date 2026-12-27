"""SL228. Count distinct plaquettes as sets of four lattice vertices."""
from collections import Counter
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def U(d): return tuple((1 if d>0 else -1) if a==abs(d) else 0 for a in range(1,5))
def square(d,e,x=(0,0,0,0)):
    p=[x,add(x,U(d)),add(x,U(e)),add(add(x,U(d)),U(e))]
    return tuple(sorted(p))
def cube(d,e,f,x=(0,0,0,0)):
    return {square(i,j,off) for i,j,k in ((d,e,f),(e,f,d),(f,d,e)) for off in (x,add(x,U(k)))}
center={square(1,i) for i in (-2,2,-3,3,-4,4)}
orig=set(center);ex=[]
for k in (3,-3,4,-4):
    for j in (2,-2):
        a=cube(1,j,k)-center
        assert len(a)==4 and not orig.intersection(a)
        orig|=a
        if j==2:
            for d,e,f,x in ((1,2,k,U(k)),(1,k,2,U(2)),(2,k,-1,U(0)),(2,k,1,U(1))):
                assert square(d,e,x) in a
                b=cube(d,e,f,x)-{square(d,e,x)}
                assert len(b)==5
                ex.append(b)
cnt=Counter(f for b in ex for f in b)
print('orig',len(orig),'extra',len(cnt),'hist',Counter(cnt.values()), 'overlap',orig.intersection(cnt))
print(max(sum(cnt[f] for f in b) for b in ex))
assert (len(orig),len(cnt),Counter(cnt.values()))==(38,71,Counter({1:68,4:3}))
assert not orig.intersection(cnt)
assert max(sum(cnt[f] for f in b) for b in ex)==8
