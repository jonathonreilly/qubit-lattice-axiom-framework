import itertools, sys
DIM=int(sys.argv[1])
def add(p,v): return tuple(a+b for a,b in zip(p,v))
def e(i,s=1): return tuple(s if k==i else 0 for k in range(DIM))
def cube_faces(c):
    base,axes=c; out=set()
    for f in axes:
        rest=tuple(a for a in axes if a!=f)
        out.add((base,rest)); out.add((add(base,e(f)),rest))
    return frozenset(out)
def plaq_links(pl):
    base,(i,j)=pl
    return {(base,i),(add(base,e(j)),i),(base,j),(add(base,e(i)),j)}
FC={};LC={}
def F(c):
    if c not in FC: FC[c]=cube_faces(c)
    return FC[c]
def Lk(c):
    if c not in LC:
        s=set()
        for f in F(c): s|=plaq_links(f)
        LC[c]=frozenset(s)
    return LC[c]
def cubes_at_plaq(pl):
    base,(i,j)=pl; out=[]
    for k in range(DIM):
        if k in (i,j): continue
        ax=tuple(sorted((i,j,k)))
        out.append((base,ax)); out.append((add(base,e(k,-1)),ax))
    return out
def cubes_at_link(l):
    base,i=l; out=set()
    for j in range(DIM):
        if j==i: continue
        for sj in (0,-1):
            pl=(add(base,e(j,sj)),tuple(sorted((i,j))))
            out.update(cubes_at_plaq(pl))
    return out
def link_nbrs(c):
    s=set()
    for l in Lk(c): s|=cubes_at_link(l)
    return s
def face_nbrs(c):
    s=set()
    for f in F(c): s.update(cubes_at_plaq(f))
    return s
def cen(c):
    base,ax=c; return tuple(2*b+(1 if k in ax else 0) for k,b in enumerate(base))
O=tuple([0]*DIM); C0=(O,tuple(range(3)))
res={}
# ---------- face-cumulant gas ----------
fn0=face_nbrs(C0); res['face nbrs incl self']=len(fn0)
def shell_faces(p): a,b=p; return F(a)^F(b)
def shells_touching_faces(faces):
    out=set()
    for f in faces:
        for X in cubes_at_plaq(f):
            for Y in face_nbrs(X)-{X}:
                p=frozenset((X,Y))
                if shell_faces(p)&faces: out.add(p)
    return out
def face_touch_cubes(faces):
    s=set()
    for f in faces: s.update(cubes_at_plaq(f))
    return s
def pos_shell(p):
    cs=sorted(cen(c) for c in face_touch_cubes(shell_faces(p)))
    n=len(cs); assert n%2==0
    return tuple(a+b for a,b in zip(cs[n//2-1],cs[n//2]))
S0=shells_touching_faces(F(C0)); res['shells touching cube']=len(S0)
c2=tuple(2*x for x in cen(C0))
res['cube root: earlier face cubes']=sum(cen(c)<cen(C0) for c in fn0)
res['cube root: earlier shells']=sum(pos_shell(p)<c2 for p in S0)
Ks=set();sh_sh=[];er=[]
for Y in face_nbrs(C0)-{C0}:
    p=frozenset((C0,Y)); fs=shell_faces(p)
    K=len(face_touch_cubes(fs)); Ks.add(K)
    T=shells_touching_faces(fs); sh_sh.append(len(T))
    pp=pos_shell(p)
    ec=sum(tuple(2*x for x in cen(c))<pp for c in face_touch_cubes(fs))
    es=sum(pos_shell(q)<pp for q in T)
    er.append((K,ec,es))
res['shell K values']=sorted(Ks); res['min shells touching shell']=min(sh_sh)
res['shell root (K, earlier cubes, earlier shells) min']=sorted(set(er))
if DIM==4:
    # ---------- link gas pairs ----------
    N0=link_nbrs(C0); res['cube link nbrs incl self']=len(N0)
    D=set();E=set()
    for X in N0:
        for Y in link_nbrs(X)-{X}:
            p=frozenset((X,Y))
            (D if F(X)&F(Y) else E).add(p)
    # sanity: E pairs share exactly one link
    assert all(len(Lk(a)&Lk(b))==1 for a,b in map(tuple,E))
    res['D touching cube']=len(D); res['E touching cube']=len(E)
    def Kp(p):
        a,b=tuple(p); return link_nbrs(a)|link_nbrs(b)
    def pos(p):
        cs=sorted(cen(c) for c in Kp(p)); n=len(cs); assert n%2==0
        return tuple(a+b for a,b in zip(cs[n//2-1],cs[n//2]))
    res['K_D values']=sorted({len(Kp(p)) for p in D}); res['K_E values']=sorted({len(Kp(p)) for p in E})
    res['cube root earlier cubes']=sum(cen(c)<cen(C0) for c in N0)
    res['cube root earlier D']=sum(pos(p)<c2 for p in D); res['cube root earlier E']=sum(pos(p)<c2 for p in E)
    res['ties']=sum(pos(p)==c2 for p in D|E)
    mins=[]
    for p in D|E:
        pp=pos(p); mins.append((p in D,sum(tuple(2*x for x in cen(c))<pp for c in Kp(p)),len(Kp(p))))
    res['pair root earlier cubes (isD, earlier, K)']=sorted(set(mins))
    # distinct supports among D,E touching
    sup=lambda p: (lambda a,b: (F(a)^F(b)) if F(a)&F(b) else (F(a)|F(b)))(*tuple(p))
    res['distinct supports']=len({sup(p) for p in D|E})==len(D|E)
for k,v in res.items(): print(k,':',v)
