# Search for a two-sided selection on a rectangular 4-torus:
# omega(link) in {-1,0,1}; every plaquette has exactly two nonzero links and
# oriented sum zero (opposite traversal). Exact backtracking with propagation.
import sys, itertools
def run(Ls, limit_nodes=2_000_000):
    D=len(Ls)
    sites=list(itertools.product(*[range(L) for L in Ls]))
    idx={s:i for i,s in enumerate(sites)}
    def sh(s,i,d=1):
        t=list(s); t[i]=(t[i]+d)%Ls[i]; return tuple(t)
    link=lambda s,i: idx[s]*D+i
    nl=len(sites)*D
    plaqs=[]
    for s in sites:
        for i in range(D):
            for j in range(i+1,D):
                # boundary: +link(s,i), +link(s+ei,j), -link(s+ej,i), -link(s,j)
                plaqs.append(((link(s,i),1),(link(sh(s,i),j),1),(link(sh(s,j),i),-1),(link(s,j),-1)))
    allowed=[]
    for v in itertools.product((-1,0,1),repeat=4):
        pass
    inc=[[] for _ in range(nl)]
    for pi,p in enumerate(plaqs):
        for (e,sg) in p: inc[e].append(pi)
    dom=[{-1,0,1} for _ in range(nl)]
    def ok_plaq(p,dom):
        # does an assignment exist?  exactly two nonzero, signed sum zero
        doms=[dom[e] for e,_ in p]; sg=[s for _,s in p]
        sup=[set() for _ in range(4)]
        for a in range(4):
            for b in range(a+1,4):
                for va in (-1,1):
                    vb=-va*sg[a]*sg[b]
                    if va in doms[a] and vb in doms[b] and all(0 in doms[c] for c in range(4) if c not in (a,b)):
                        sup[a].add(va); sup[b].add(vb)
                        for c in range(4):
                            if c not in (a,b): sup[c].add(0)
        return sup
    nodes=[0]
    def propagate(dom,queue):
        while queue:
            pi=queue.pop()
            p=plaqs[pi]
            sup=ok_plaq(p,dom)
            for k,(e,_) in enumerate(p):
                nd=dom[e]&sup[k]
                if not nd: return False
                if nd!=dom[e]:
                    dom[e]=nd; queue.extend(inc[e])
        return True
    sys.setrecursionlimit(100000)
    def dfs(dom):
        nodes[0]+=1
        if nodes[0]>limit_nodes: raise RuntimeError('limit')
        best=None
        for e in range(nl):
            if len(dom[e])>1 and (best is None or len(dom[e])<len(dom[best])): best=e
        if best is None: return dom
        for v in sorted(dom[best], key=lambda v: v==0):
            nd=[set(x) for x in dom]; nd[best]={v}
            if propagate(nd,list(inc[best])):
                r=dfs(nd)
                if r: return r
        return None
    d0=[set(x) for x in dom]; d0[0]={1}  # symmetry: global sign; link 0 selected or not
    res=None
    for first in ({1},{0}):
        d0=[set(x) for x in dom]; d0[0]=set(first)
        if propagate(d0,list(range(len(plaqs)))):
            res=dfs(d0)
            if res: break
    return res, nodes[0]
if __name__=='__main__':
    for Ls in [(2,2,2,2),(3,2,2,2),(5,2,2,2),(3,3,2,2),(3,3,3,2),(3,4,2,2),(4,4,4,4)]:
        try:
            r,n=run(Ls)
            print(Ls, 'FOUND' if r else 'NONE', 'nodes',n, flush=True)
        except RuntimeError:
            print(Ls,'node limit', flush=True)
