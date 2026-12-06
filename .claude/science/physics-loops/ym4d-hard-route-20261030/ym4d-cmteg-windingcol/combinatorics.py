"""Exact combinatorial checks for row 2236 (guide + exact set computations).
(a) Which pairs of h-cells can share a fine link between their assigned faces.
(b) Iterated peeling of private-link plaquettes in a time column (periodic and open),
    compared with the open-cube complex on the base block Q={0..h-1}^3.
Coordinates: index 0 = time, 1..3 = space. Plaquette = (base, mu, nu) with mu<nu.
Link = (start, dir)."""
import itertools, sys

def e(mu):
    v=[0,0,0,0]; v[mu]=1; return tuple(v)
def add(a,b): return tuple(x+y for x,y in zip(a,b))

def plaq_links(base,mu,nu):
    return [(base,mu),(add(base,e(mu)),nu),(add(base,e(nu)),mu),(base,nu)]

def cell_of(x,h): return tuple(c//h for c in x)

def adjacency(h):
    # faces based in cell 0 (coords 0..h-1) and in neighbouring cells within sup-distance 2
    diffs=set()
    rng=range(-h,2*h)
    links0={}
    for x in itertools.product(range(h),repeat=4):
        for mu,nu in itertools.combinations(range(4),2):
            for l in plaq_links(x,mu,nu): links0[l]=1
    for x in itertools.product(range(-2*h,3*h),repeat=4):
        c=cell_of(x,h)
        if c==(0,0,0,0): continue
        for mu,nu in itertools.combinations(range(4),2):
            if any(l in links0 for l in plaq_links(x,mu,nu)): diffs.add(c)
    return diffs

def peel(active):
    inc={}
    for p in active:
        for l in plaq_links(*p): inc.setdefault(l,set()).add(p)
    act=set(active); changed=True; npeel=0
    while changed:
        changed=False
        for p in list(act):
            if any(len(inc[l])==1 for l in plaq_links(*p)):
                act.discard(p); npeel+=1; changed=True
                for l in plaq_links(*p): inc[l].discard(p)
    return act,npeel

def column(h,D,periodic):
    # time coordinate taken mod D if periodic; open run = base times 0..D-1, no wrap
    def norm(x):
        return ((x[0]%D),)+x[1:] if periodic else x
    act=set()
    for t in range(D):
        for s in itertools.product(range(h),repeat=3):
            for mu,nu in itertools.combinations(range(4),2):
                act.add(((t,)+s,mu,nu))
    # rebuild with normalized link coordinates
    def plinks(p):
        return [ (norm(a),d) for a,d in plaq_links(*p)]
    return act,plinks

def peel_col(h,D,periodic):
    act,plinks=column(h,D,periodic)
    inc={}
    for p in act:
        for l in plinks(p): inc.setdefault(l,set()).add(p)
    cur=set(act); changed=True
    while changed:
        changed=False
        for p in list(cur):
            if any(len(inc[l])==1 for l in plinks(p)):
                cur.discard(p); changed=True
                for l in plinks(p): inc[l].discard(p)
    # expected: all 4 vertices spatially in Q; for open runs temporal plaquettes at t=D-1 removed
    exp=set()
    for (b,mu,nu) in act:
        verts=[b,add(b,e(mu)),add(b,e(nu)),add(add(b,e(mu)),e(nu))]
        if all(all(0<=v[i]<=h-1 for i in (1,2,3)) for v in verts):
            if (not periodic) and mu==0 and b[0]==D-1: continue
            exp.add((b,mu,nu))
    return len(act),len(cur),cur==exp

if __name__=="__main__":
    for h in (2,3):
        d=adjacency(h)
        unit=set()
        for mu in range(4):
            unit.add(e(mu)); unit.add(tuple(-x for x in e(mu)))
            for nu in range(4):
                if nu!=mu: unit.add(tuple(a-b for a,b in zip(e(mu),e(nu))))
        print(f"h={h}: #link-adjacent cell differences={len(d)}; equals {{+-e_mu, e_mu-e_nu}}: {d==unit}")
    for h in (2,3,4):
        for D,per in ((3*h,True),(2*h,False),(3*h,False)):
            n,k,ok=peel_col(h,D,per)
            print(f"h={h} D={D} periodic={per}: active={n} after peeling={k} equals open-cube complex: {ok}")
