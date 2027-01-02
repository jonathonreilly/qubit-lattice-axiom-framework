# one-time: energies of the states with electric flux in Theorem 6 (b)
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
s=rd('anchor3/s1.md')
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("where Z^{tw}(N) is the partition function with this twist (C.1).\n",
    "where Z^{tw}(N) is the partition function with this twist (C.1). On the periodic slice of this torus orthogonal to direction μ, every state with one unit of electric flux in direction ν (odd under the operator C_1 of C.1) has at least the energy σ_{μν}N_ν above the vacuum: T_μ has only eigenvalues <= λ_0e^{-σ_{μν}N_ν} on the odd functions.\n")
rep("This is the statement in finite volume. For k → ∞",
    "This is the statement in finite volume. For the states with flux let λ_- be the largest eigenvalue of T_0 on the odd functions. By (Ca) λ_-^{N_0} <= O(N) = o(N)Z(N) = o(N)(1+S_0(N))λ_0^{N_0}, and 0.01(1+S_0(N)) <= 1. So λ_- <= λ_0q^{N_1/(2n_0n_1)}. For k → ∞")
rep("(c) hold for each l","(c) hold for each l") if s.count("(c) hold for each l")==1 else None
rep("and Z^{tw} stands for any of the Z^{(l)}. ∎","and Z^{tw} stands for any of the Z^{(l)}. The statement on the states with flux holds for every sector C_1 = ω ≠ 1. ∎")
wr('anchor3/s1.md',s)
l=rd('log18.md')
a="and the remark in C.0 (1) that the limits of infinite volume and of vanishing cutoff can be exchanged once the test holds along the cutoffs.\n"
assert l.count(a)==1
l=l.replace(a,"the remark in C.0 (1) that the limits of infinite volume and of vanishing cutoff can be exchanged once the test holds along the cutoffs, and the bound sigma * length for the energy of the states with electric flux on a periodic slice in (b), which is one line from Proposition C.4.\n")
wr('log18.md',l)
b=rd('brief_section.md')
a="and there a centre twist (a vortex) costs a free energy of at most 0.03 exp(-sigma * area)."
assert b.count(a)==1
b=b.replace(a,"and there a centre twist (a vortex) costs a free energy of at most 0.03 exp(-sigma * area), and a state with electric flux around the torus costs an energy of at least sigma * length.")
wr('brief_section.md',b)
print('ok')
