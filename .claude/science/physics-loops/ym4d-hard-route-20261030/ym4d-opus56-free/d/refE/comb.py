# Step 3(i): link-by-link chain of plaquettes. For every link: which plaquettes are used, are they exceptional, and the resulting bound in units of phi.
import itertools
def check(n,M3,M4,k):
    L=(n,n,M3,M4)
    def exc(x,mu,nu):
        if (mu,nu)==(0,1): return x[0]==n-1 and x[1]==n-1
        if (mu,nu)==(2,3) and k: return x[2]==M3-1 and x[3]==M4-1
        return False
    crossing=lambda x,mu: x[mu]==L[mu]-1
    # tree links = 1 exactly
    def tree(x,mu):
        if crossing(x,mu): return False
        return all(x[nu]==0 for nu in range(mu+1,4))
    bound={}  # distance to 1 (non-crossing) or to g_mu (crossing), in units of phi
    used=set()
    def plaq(x,mu,nu):
        a,b=min(mu,nu),max(mu,nu)
        assert not exc(x,a,b), ('exceptional used',x,a,b,(n,M3,M4,k))
        used.add((x,a,b))
    def sh(x,mu,d):
        y=list(x); y[mu]+=d; assert 0<=y[mu]<L[mu]; return tuple(y)
    import sys
    sys.setrecursionlimit(10000)
    def B(x,mu):
        if (x,mu) in bound: return bound[(x,mu)]
        if tree(x,mu): r=0
        elif crossing(x,mu) and all(x[nu]==0 for nu in range(4) if nu!=mu): r=0  # definition of g_mu
        else:
            # first go down in the higher directions nu>mu (from 4 down), whose transporting links are tree links
            r=None
            for nu in (3,2,1,0):
                if nu>mu and x[nu]>0:
                    y=sh(x,nu,-1); plaq(y,mu,nu)
                    # transporting links: nu-link at y and at y+mu ; they are non-crossing nu-links with coordinates above nu equal 0 -> tree
                    ymu=list(y); ymu[mu]=(ymu[mu]+1)%L[mu]; ymu=tuple(ymu)
                    assert tree(y,nu) and tree(ymu,nu), ('not tree',x,mu,nu)
                    r=B(y,mu)+1; break
            if r is None:
                # crossing link, all higher coordinates 0: move in lower directions nu<mu with non-crossing nu links
                assert crossing(x,mu)
                for nu in (2,1,0):
                    if nu<mu and x[nu]>0:
                        y=sh(x,nu,-1); plaq(y,mu,nu)
                        ymu=list(y); ymu[mu]=(ymu[mu]+1)%L[mu]; ymu=tuple(ymu)
                        assert not crossing(y,nu) and not crossing(ymu,nu)
                        r=B(y,mu)+1+B(y,nu)+B(ymu,nu); break
            assert r is not None,(x,mu)
        bound[(x,mu)]=r
        return r
    nc=0; cr=0; c1=0
    for x in itertools.product(*[range(l) for l in L]):
        for mu in range(4):
            r=B(x,mu)
            if not crossing(x,mu): nc=max(nc,r)
            elif mu==0: c1=max(c1,r)
            else: cr=max(cr,r)
    # final relations: plaquettes in which both links cross, at the origin of the other coordinates
    return nc,c1,cr
for (n,M3,M4) in [(1,1,1),(1,1,4),(1,4,1),(1,3,5),(2,1,1),(2,1,3),(2,3,1),(2,2,2),(3,2,4),(3,6,6),(4,8,8),(5,10,10)]:
    for k in (0,1):
        nc,c1,cr=check(n,M3,M4,k)
    R=max(M3,M4,n)/n
    print((n,M3,M4),'max bound non-crossing',nc,'(3Rn=%.0f)'%(3*R*n),' crossing 1-links',c1,' other crossing',cr,' /(R n^2)= %.2f'%(cr/(R*n*n)))
