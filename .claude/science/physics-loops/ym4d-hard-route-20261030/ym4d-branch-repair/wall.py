# Wall search: Neon's omega fixed on links whose base has x1 in a band, free near the seam.
import os,sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import itertools, sys
from selsearch2 import make, solve, rect
from neon import omega
def wall(L, free_base, pair=(0,1), limit=3_000_000):
    box,red=rect(L)
    nl,pl=make(box,red)
    sites=list(itertools.product(*[range(b) for b in box]))
    # domains
    import selsearch2
    dom=[]
    for s in sites:
        for i in range(4):
            if s[0] in free_base: dom.append({-1,0,1})
            else: dom.append({omega(i,s,pair)})
    # reuse solve's machinery with a custom initial domain
    inc=[[] for _ in range(nl)]
    for pi,p in enumerate(pl):
        for (e,_) in p: inc[e].append(pi)
    def sup_of(p,dom):
        doms=[dom[e] for e,_ in p]; sg=[s for _,s in p]
        sup=[set() for _ in range(4)]
        for a in range(4):
            for b in range(a+1,4):
                if not all(0 in doms[c] for c in range(4) if c not in (a,b)): continue
                for va in (-1,1):
                    vb=-va*sg[a]*sg[b]
                    if va in doms[a] and vb in doms[b]:
                        sup[a].add(va); sup[b].add(vb)
                        for c in range(4):
                            if c not in (a,b): sup[c].add(0)
        return sup
    def prop(dom,q):
        while q:
            p=pl[q.pop()]
            sup=sup_of(p,dom)
            for k,(e,_) in enumerate(p):
                nd=dom[e]&sup[k]
                if not nd: return False
                if nd!=dom[e]: dom[e]=nd; q.extend(inc[e])
        return True
    cnt=[0]
    def dfs(dom):
        cnt[0]+=1
        if cnt[0]>limit: raise RuntimeError
        best=None
        for e in range(nl):
            if len(dom[e])>1 and (best is None or len(dom[e])<len(dom[best])): best=e
        if best is None: return dom
        for v in sorted(dom[best],key=lambda v:v==0):
            nd=[set(x) for x in dom]; nd[best]={v}
            if prop(nd,list(inc[best])):
                r=dfs(nd)
                if r: return r
        return None
    if not prop(dom,list(range(len(pl)))): return None,cnt[0]
    return dfs(dom),cnt[0]
if __name__=='__main__':
    for L in [(7,2,2,2),(9,2,2,2),(9,4,4,4)]:
        n=L[0]
        for w in (1,2,3,4):
            free=set(list(range(n-w,n))+list(range(0,w)))
            try:
                r,c=wall(L,free)
                print(L,'wall halfwidth',w,'FOUND' if r else 'NONE','nodes',c,flush=True)
                if r: break
            except RuntimeError:
                print(L,w,'limit',flush=True)
