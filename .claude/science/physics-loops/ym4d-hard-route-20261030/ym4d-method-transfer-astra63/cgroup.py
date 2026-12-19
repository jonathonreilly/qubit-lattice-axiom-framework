from csupport import *
from itertools import permutations
def sym():
    lut={frozenset((x,y)):i for i,(x,y,_) in enumerate(edges)}
    maps=[]
    for perm in permutations(range(3)):
        for f in product(permutations(range(3)),repeat=3):
            xy=[sum(f[d][x//(3**d)%3]*3**perm[d] for d in range(3)) for x in range(27)]
            maps.append(tuple(1<<lut[frozenset((xy[x],xy[y]))] for x,y,_ in edges))
    return maps
def gen(k,symm):
    with (root/f'guide_c{k}.pkl').open('rb') as f:l=pickle.load(f)
    s=set(l)
    out=[]
    for x in l:
        if x not in s:continue
        ix=list(bits(x)); orb={sum(p[i] for i in ix) for p in symm}
        assert orb.issubset(s)
        out.append((x,len(orb)));s.difference_update(orb)
    print(k,len(out),sum(y for x,y in out))
    with (root/f'guide_co{k}.pkl').open('xb') as f:pickle.dump(out,f)
if __name__=='__main__':
    ms=sym()
    for k in [4,6,8,10]:gen(k,ms)
