# Shared definitions. Lattice Z^4, links (x, mu). Plaquette in plane (mu,nu), mu<nu, base z:
# path L1=(z,mu), L2=(z+e_mu,nu), L3=(z+e_nu,mu)^-1, L4=(z,nu)^-1, signs s=(+1,+1,-1,-1).
# Order-g vertex (cubic_check.py): S_p = |F_p|^2/2 + g*vhat_p + O(g^2),
#   vhat_p = -(1/2) sum_{i<j<t} s_i s_j s_t det(a_i,a_j,a_t).
from fractions import Fraction as Fr
from itertools import combinations
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def E(mu):
    v=[0,0,0,0]; v[mu]=1; return tuple(v)
def plaq_links(z,mu,nu):
    return [((z),mu), (add(z,E(mu)),nu), (add(z,E(nu)),mu), (z,nu)]
S = [1,1,-1,-1]
def plaquettes_containing(link):
    x,mu = link
    out=[]
    for nu in range(4):
        if nu==mu: continue
        m,n = min(mu,nu),max(mu,nu)
        # link (x,mu) is L1 or L4 of plaquette based at x (if mu==m it is L1, else L4)
        out.append((x,m,n))
        # link (x,mu) is L2 or L3 of plaquette based at x-e_nu
        out.append((sub(x,E(nu)),m,n))
    return out
def Y_terms(link):
    """Terms (sigma, l_i, l_j) with vhat linear part in a_link = -(1/2) <a_link, sum sigma * (a_li x a_lj)>."""
    terms=[]
    for (z,m,n) in plaquettes_containing(link):
        L = plaq_links(z,m,n)
        assert link in L
        k = L.index(link)
        for tri in combinations(range(4),3):
            if k not in tri: continue
            sg = S[tri[0]]*S[tri[1]]*S[tri[2]]
            others = [t for t in tri if t!=k]
            pos = tri.index(k)
            # det(a_i,a_j,a_t) with a_link at position pos = perm_sign * <a_link, a_o1 x a_o2>
            ps = [1,-1,1][pos]
            terms.append((sg*ps, L[others[0]], L[others[1]]))
    return terms
def EYY(termsA, termsB, cov):
    """E[(sum_A s a_i x a_j).(sum_B s a_k x a_l)] for iid-colour Gaussian links with per-colour cov(link,link').
    E[(a_i x a_j).(a_k x a_l)] = 6 (C_ik C_jl - C_il C_jk) for su(2) (3 colours)."""
    tot = 0
    for s1,i,j in termsA:
        for s2,k,l in termsB:
            tot += s1*s2*6*(cov(i,k)*cov(j,l)-cov(i,l)*cov(j,k))
    return tot
