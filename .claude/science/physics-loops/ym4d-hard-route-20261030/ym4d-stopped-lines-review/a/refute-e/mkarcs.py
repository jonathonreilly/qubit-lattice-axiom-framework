"""Emit the arc table from geom.py, and compare it with the `board` used in the Lean files."""
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geom import *
links=[(tuple((j//4>>k)&1 for k in range(4)),j%4) for j in range(64)]
sel=[l for l in links if colour(*l) in SEL]; com=[l for l in links if colour(*l) not in SEL]
sid={l:i for i,l in enumerate(sel)}; cid={l:i for i,l in enumerate(com)}
def split(l):
    x,i=l
    return (tuple(a%2 for a in x),i),tuple(a//2 for a in x)
rows=[]
for v,l in enumerate(sel):
    for (p,t,c,k) in arcs(l):
        tt,td=split(t); c1,d1=split(c[0]); c2,d2=split(c[1])
        rows.append((v,sid[tt],td,cid[c1],d1,cid[c2],d2,0 if k[0]=='S' else 1))
W=(1,7,19,43)
def f(d): return sum(a*b for a,b in zip(W,d))
if __name__=='__main__':
    here=os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here,'arcs.txt'),'w') as fh:
        for r in rows: fh.write(' '.join(map(str,(r[0],r[1],*r[2],r[3],*r[4],r[5],*r[6],r[7])))+'\n')
    src=open(os.path.join(here,'../../record/ym4d-method-transfer-astra63/QheatMean.lean')).read()
    b=re.search(r'def board : Array Rule := #\[(.*?)\]',src).group(1)
    B=[tuple(map(int,t.split(','))) for t in re.findall(r'⟨([^⟩]*)⟩',b)]
    assert len(B)==192
    ok=True
    for v in range(32):
        mine=sorted((r[1],f(r[2]),tuple(sorted(((r[3],f(r[4])),(r[5],f(r[6])))))) for r in rows if r[0]==v)
        th=sorted((B[a][0]//6,B[a][1],tuple(sorted(((B[a][2],B[a][3]),(B[a][4],B[a][5]))))) for a in range(6*v,6*v+6))
        if mine!=th: ok=False; print('differs at node',v,mine,th)
    # reverse index check
    for a in range(192):
        r=B[a][0]
        assert B[r][0]==a and B[r][1]==-B[a][1]
    print('board in the Lean files equals my own arc table (targets, cell offsets, complementary types):',ok)
    tag=eval(re.search(r'def tag : Array Nat := #(\[.*?\])',src).group(1))
    open(os.path.join(here,'tag.txt'),'w').write(' '.join(map(str,tag))+'\n')
    # same board in all Lean files?
    import glob,hashlib
    hs=set()
    for fn in glob.glob(os.path.join(here,'../../record/ym4d-method-transfer-astra63/Qheat*.lean'))+[os.path.join(here,'../../record/ym4d-method-transfer-astra63/%s.lean'%n) for n in('RTrial','ResidueSix')]+[os.path.join(here,'../../record/ym4d-walk45-lean/Board.lean')]:
        s=open(fn).read(); m=re.search(r'def board : Array Rule := #\[(.*?)\]',s).group(1); hs.add(hashlib.sha256(m.encode()).hexdigest())
        t=re.search(r'def tag : Array Nat := #(\[.*?\])',s)
        if t and eval(t.group(1))!=tag: print('tag differs in',fn)
    print('number of distinct boards over all files:',len(hs))
