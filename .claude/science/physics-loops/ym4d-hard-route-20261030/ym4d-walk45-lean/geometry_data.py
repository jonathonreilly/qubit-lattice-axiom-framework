"""Small affine witnesses and short closed words for the geometry checker."""
from collections import deque
from itertools import permutations, product
from pathlib import Path
from generate import arr, graph, g


def padded(p):
    return sum((x % 4 + 8) << (4*j) for j, x in enumerate(p))


def geometry_data(out):
    links, holes, arcs, rules = graph()
    sel = [p for p in links if g.colour(p) < 2]
    aid = {(g.residue(v), g.residue(f)): i for i, (v, f) in enumerate(arcs)}
    hid = {g.residue(h): i for i, h in enumerate(holes)}
    pair_ops, sym = {}, []
    for p, signs, t in product(permutations(range(4)), product((1,-1),repeat=4), product(range(2),repeat=4)):
        op = (p, signs, t)
        pair = tuple(sorted({g.colour(g.image(v,op)) for v in sel}))
        if len(pair) != 2:
            continue
        pair_ops.setdefault(pair, op)
        if pair == (0,1):
            sym.append(op)
    def maps(op):
        return ([aid[g.residue(g.image(v,op)),g.residue(g.image(f,op))] for v,f in arcs],
                [hid[g.residue(g.image(h,op))] for h in holes])
    def bfs(maps, starts):
        parents={a:(a,0,0,a) for a in starts}
        queue=deque(starts)
        while queue:
            a=queue.popleft()
            for k,mp in enumerate(maps):
                b=mp[a]
                if b not in parents:
                    parents[b]=(a,k,parents[a][2]+1,parents[a][3])
                    queue.append(b)
        return parents
    gens = []
    maps_a = []
    maps_l = []
    covered = (2, 1)
    for op in sym:
        ma, ml = maps(op)
        a = bfs(maps_a + [ma], [0, 4])
        h = bfs(maps_l + [ml], [0])
        if len(a) + len(h) > sum(covered):
            covered = len(a), len(h)
            gens.append(op)
            maps_a.append(ma)
            maps_l.append(ml)
        if covered == (192, 32):
            break
    assert covered == (192, 32)
    def op_text(op):
        p,s,t=op
        return arr([*p,sum((v<0)<<j for j,v in enumerate(s)),sum(v<<j for j,v in enumerate(t))])
    def parents_text(w):
        return arr(arr(w[i]) for i in range(len(w)))
    # The short words start in the translated cell where a complementary link is hole 0.
    words=[]
    marks4, marks6 = [], []
    for a,(_,_,u,su,v,sv) in enumerate(rules):
        if 0 not in (u,v):
            continue
        start=(-(su if u==0 else sv))%257
        def visit(arc,cell,code,depth,mark):
            rev,d,left,sl,right,sr=rules[arc]
            index = lambda h, shift: (32*((cell+shift)%257)+h)%127
            mark ^= (1 << index(left,sl)) ^ (1 << index(right,sr))
            nc=(cell+d)%257
            for slot in range(6):
                b=6*(rev//6)+slot
                if b == rev:
                    continue
                encoded=code*6+slot
                n=depth+1
                if n in (4,6) and b==a and nc==start:
                    words.append((n,a,encoded))
                    (marks4 if n==4 else marks6).append(mark)
                if n < 6:
                    visit(b,nc,encoded,n,mark)
        visit(a,start,0,0,0)
    words.sort()
    assert max(marks4.count(h) for h in marks4)==2 and not set(marks4).intersection(marks6)
    out.write_text("import Board\nnamespace Walk45\n"+
        "def selected : Array Nat := "+arr(map(padded,sel))+"\n"+
        "def otherLinks : Array Nat := "+arr(map(padded,holes))+"\n"+
        "def generators : Array (Array Nat) := "+arr(map(op_text,gens))+"\n"+
        "def pairMaps : Array (Array Nat) := "+arr(op_text(pair_ops[p]) for p in sorted(pair_ops))+"\n"+
        "def arcParents : Array (Array Nat) := "+parents_text(bfs(maps_a,[0,4]))+"\n"+
        "def linkParents : Array (Array Nat) := "+parents_text(bfs(maps_l,[0]))+"\n"+
        "def flatMarks : Array Nat := "+arr(sorted(set(marks4)))+"\n"+
        "def shortWords : Array (Nat × Nat × Nat) := "+arr("("+",".join(map(str,w))+")" for w in words)+"\nend Walk45\n")

if __name__ == "__main__":
    import sys
    geometry_data(Path(sys.argv[1]))
