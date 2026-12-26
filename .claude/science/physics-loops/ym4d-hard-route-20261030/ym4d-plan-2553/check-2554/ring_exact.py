# Exact rational tests of (4)-(10) and (23)-(24) of PLAN 2553.1 on small positive nearest-neighbour laws.
# Everything is Fraction arithmetic. These are finite examples: guides, no proof step.
# Fixed before the first run: a violation of any inequality or identity below prints FAIL and exits 1.
import itertools, random, sys
from fractions import Fraction as Fr
random.seed(2554)

class Law:
    """spins 0/1 on n sites, weight = product over edges of a positive integer table"""
    def __init__(s, n, edges):
        s.n = n; s.edges = edges
        s.cfg = list(itertools.product((0,1), repeat=n))
        s.w = []
        for x in s.cfg:
            t = 1
            for (i,j,tab) in edges: t *= tab[x[i]][x[j]]
            s.w.append(t)
        s.Z = sum(s.w)
        s.idx = {x:k for k,x in enumerate(s.cfg)}
        s.nb = {i:set() for i in range(n)}
        for (i,j,_) in edges: s.nb[i].add(j); s.nb[j].add(i)
        s.cache = {}
    def groups(s, B):
        B = frozenset(B)
        if B not in s.cache:
            g = {}
            keep = [i for i in range(s.n) if i not in B]
            for k,x in enumerate(s.cfg):
                g.setdefault(tuple(x[i] for i in keep), []).append(k)
            s.cache[B] = list(g.values())
        return s.cache[B]
    def P(s, B, f):                       # conditional expectation given everything outside B
        out = [None]*len(f)
        for g in s.groups(B):
            W = sum(s.w[k] for k in g)
            v = sum(s.w[k]*f[k] for k in g)/Fr(W)
            for k in g: out[k] = v
        return out
    def ip(s, f, g): return sum(w*a*b for w,a,b in zip(s.w,f,g))/Fr(s.Z)
    def V(s, B, f):
        d = [a-b for a,b in zip(f, s.P(B,f))]
        return s.ip(d,d)

def bad(msg): print('FAIL', msg); sys.exit(1)

def rnd_table():
    return [[random.randint(1,9) for _ in range(2)] for _ in range(2)]

def interval(o, l, m): return frozenset((o+i) % m for i in range(l))

# ---------- (5): one colour sweep, noncommuting neighbours, inhomogeneous couplings ----------
def sweep_test(law, boxes, name, trials):
    def conflict(A,B):
        return bool(A & B) or any(law.nb[i] & B for i in A)
    N = len(boxes)
    nbr = [[k for k in range(N) if k!=i and conflict(boxes[i],boxes[k])] for i in range(N)]
    d = max(len(x) for x in nbr)
    col = []
    for i in range(N):
        used = {col[k] for k in nbr[i] if k < i}
        c = 0
        while c in used: c += 1
        col.append(c)
    order = sorted(range(N), key=lambda i:(col[i],i))
    worst = Fr(0)
    for _ in range(trials):
        f = [Fr(random.randint(-9,9)) for _ in law.cfg]
        mean = law.ip(f,[1]*len(f)); f = [a-mean for a in f]
        x = f; loss = Fr(0)
        for i in order:
            y = law.P(boxes[i], x)
            e = [a-b for a,b in zip(x,y)]; loss += law.ip(e,e); x = y
        h = x
        if loss != law.ip(f,f)-law.ip(h,h): bad('Pythagoras')
        lhs = sum(law.V(B,h) for B in boxes)
        if lhs > d*d*loss: bad('(5)')
        if loss: worst = max(worst, lhs/loss)
    print(f'(5) {name}: boxes {N}, d {d}, colours {max(col)+1}, largest sum/loss {float(worst):.4f} <= d^2 = {d*d}')

ring = Law(10, [(i,(i+1)%10,rnd_table()) for i in range(10)])
sweep_test(ring, [interval(o,2,10) for o in range(10)], 'inhomogeneous ring of 10, arcs of 2', 6)
# 3 x 4 torus, random couplings, 2 x 2 boxes at every origin
def s2(x,y): return (x%3)*4+(y%4)
edges = [(s2(x,y),s2(x+1,y),rnd_table()) for x in range(3) for y in range(4)]+[(s2(x,y),s2(x,y+1),rnd_table()) for x in range(3) for y in range(4)]
tor = Law(12, edges)
sweep_test(tor, [frozenset(s2(x+a,y+b) for a in (0,1) for b in (0,1)) for x in range(3) for y in range(4)], '3x4 torus, 2x2 boxes', 2)

# ---------- (6)-(8) and (10): translated split on a ring, all origins ----------
def split_levels(m, g):
    n = m; out = []
    while n > 3:
        l = (n+1)//2+g
        if l >= n: break
        out.append((n,l)); n = l
    return out, n

def level(law, m, n, l, h):
    v=S=c=ch=Fr(0); non=[]
    for o in range(m):
        D = interval(o,n,m)
        if n == m: A = interval(o,l,m); B = interval(o+m//2,l,m)
        else:      A = interval(o,l,m); B = interval(o+n-l,l,m)
        PD,PA,PB = law.P(D,h),law.P(A,h),law.P(B,h)
        z=[a-b for a,b in zip(h,PD)]; U=[a-b for a,b in zip(PB,PD)]; V=[a-b for a,b in zip(PA,PD)]
        v+=law.ip(z,z); S+=law.ip(U,U)+law.ip(V,V); c+=law.ip(U,V)
        VA=law.ip([a-b for a,b in zip(h,PA)],[a-b for a,b in zip(h,PA)])
        VB=law.ip([a-b for a,b in zip(h,PB)],[a-b for a,b in zip(h,PB)])
        ch+=VA+VB; non.append((D,A,B,law.ip(U,V),law.ip(z,z)-VA-VB))
    return v/m,S/m,c/m,ch/m,non

def hierarchy_test(law, m, g, h, supp, name):
    H = law.ip(h,h); lv,w = split_levels(m,g); rows=[]
    for (n,l) in lv:
        v,S,c,ch,non = level(law,m,n,l,h)
        if ch != 2*v-S: bad('(6) child sum')
        if S*S > v*(S+2*c): bad('(6) Cauchy')
        r = max(c,0)/v if v else Fr(0)
        if v and ch/v < (1-r)**2: bad('(7)')
        if v and 1-r < ch/(2*v): bad('margin 1-r >= v_{s+1}/v_s')
        rows.append((n,l,v,r,non))
    for k,(n,l,v,r,non) in enumerate(rows):
        nxt = rows[k+1][2] if k+1<len(rows) else sum(law.V(interval(o,w,m),h) for o in range(m))/m
        if sum(x[4] for x in non)/m != v-2*nxt: bad('translate average of the children')
        if r<1 and v/n > Fr(2*l,n)*(1-r)**-2*nxt/l: bad('(8)')
        # (10): J_s <= W_s-(2l/n)W_{s+1}+5 H e_s, and the count of origins where both children meet the support arc
        R = len(supp); exc = [x for x in non if x[1]&supp and x[2]&supp]
        if len(exc) > 2*l-n+2*R: bad('count of exceptional origins')
        for x in non:
            if not (x[1]&supp and x[2]&supp) and (x[3]!=x[4] or x[3]<0): bad('exact product at an ordinary origin')
        J = m*max(sum(x[3] for x in non)/m,0)/n
        if J > m*v/n-Fr(2*l,n)*m*nxt/l+5*H*Fr(len(exc),n): bad('(10)')
    print(f'(6)-(8),(10) {name}: levels {[(n,l) for n,l,*_ in rows]}, leaf {w}, r = {[round(float(r),4) for _,_,_,r,_ in rows]}')

for trial in range(3):
    m = 12
    q = random.randint(2,9)
    law = Law(m, [(i,(i+1)%m,[[q,1],[1,q]]) for i in range(m)] if trial<2 else [(i,(i+1)%m,rnd_table()) for i in range(m)])
    supp = frozenset({0,1})
    vals = {k:Fr(random.randint(-9,9)) for k in itertools.product((0,1),repeat=2)}
    h = [vals[x[0],x[1]] for x in law.cfg]
    mu = law.ip(h,[1]*len(h)); h=[a-mu for a in h]
    hierarchy_test(law,m,1,h,supp,f'ring of 12, trial {trial}')

# ---------- (23)-(24): two traces across a guard, exterior fixed ----------
# chain o1 - l1 - l0 - g1 - g2 - r0 - r1 - o2 with random positive edge tables; h any function of the six inner spins
for trial in range(20):
    T = [rnd_table() for _ in range(7)]
    o1,o2 = random.randint(0,1),random.randint(0,1)
    st = list(itertools.product((0,1),repeat=6))
    wt = lambda x:T[0][o1][x[0]]*T[1][x[0]][x[1]]*T[2][x[1]][x[2]]*T[3][x[2]][x[3]]*T[4][x[3]][x[4]]*T[5][x[4]][x[5]]*T[6][x[5]][o2]
    W = {x:wt(x) for x in st}; Z = sum(W.values())
    h = {x:Fr(random.randint(-9,9)) for x in st}; mu = sum(W[x]*h[x] for x in st)/Fr(Z)
    z = {x:h[x]-mu for x in st}
    def cond(key):
        num,den={},{}
        for x in st:
            k=key(x); num[k]=num.get(k,0)+W[x]*z[x]; den[k]=den.get(k,0)+W[x]
        return {k:num[k]/Fr(den[k]) for k in num}
    U,V = cond(lambda x:(x[0],x[1])),cond(lambda x:(x[4],x[5]))
    u,v = cond(lambda x:x[1]),cond(lambda x:x[4])
    lhs = sum(W[x]*U[x[0],x[1]]*V[x[4],x[5]] for x in st)/Fr(Z)
    mid = sum(W[x]*u[x[1]]*v[x[4]] for x in st)/Fr(Z)
    al = {l:sum(T[0][o1][a]*T[1][a][l] for a in (0,1)) for l in (0,1)}
    be = {r:sum(T[5][r][b]*T[6][b][o2] for b in (0,1)) for r in (0,1)}
    K = {(l,r):sum(T[2][l][a]*T[3][a][b]*T[4][b][r] for a in (0,1) for b in (0,1)) for l in (0,1) for r in (0,1)}
    ZZ = sum(K[l,r]*al[l]*be[r] for l in (0,1) for r in (0,1))
    if ZZ != Z: bad('Z')
    rhs = sum((u[l]-u[k])*(v[r]-v[s])*(K[l,r]*K[k,s]-K[l,s]*K[k,r])*al[l]*al[k]*be[r]*be[s]
              for l in (0,1) for k in (0,1) for r in (0,1) for s in (0,1))/Fr(4*ZZ*ZZ)
    if not lhs==mid==rhs: bad('(23)-(24)')
print('(23)-(24): 20 random chains, both identities exact')
print('ALL EXACT TESTS PASSED')
