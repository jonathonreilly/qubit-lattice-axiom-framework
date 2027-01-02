# one-time edit: log entry (j), two attempts at the missing input for a uniform Theorem 3
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
p='log18.md'; s=rd(p)
a="- **Versions 6 and 7: the area law from the box test (Theorem 6, Appendix C).**"
assert s.count(a)==1 and "(j) Two more attempts" not in s
new="""  (j) Two more attempts at the missing input for a uniform Theorem 3, "the twist stiffness b(l) of the O(4) model cannot drop from a large value to order one within one doubling of l". First, gluing of cluster crossings with the FKG inequality (A.5), as in planar percolation. It fails because the boundary conditions matter too much: with spins pinned to the axis of the clusters a closed circuit of absent bonds costs exp(-c b), with free boundary only a power of 1/b, because the whole block may turn until the component that defines the clusters vanishes.
  Second, charge distributions. On a circle of length L let t_m(j) be the trace of (T/lambda_0)^m over the states of charge j, and B_j(m) the ratio of this trace to the contribution of its largest eigenvalue. Then t_2m(j) >= (t_m(j)/B_j(m))^2, so doubling the time at most doubles the cost of a charge, up to 2 log B_j(m). Together with entry (g) for the doubling of the space this excludes a jump as soon as the number B of thermally active states at the scale l is bounded by a power of b(l). I have no such bound for l < r(beta). It is a statement on the finite size correction of the free energy (r(N) in 1.6) below the correlation length, and by the example in entry (g) it cannot follow from the symmetry and positivity alone.
"""
s=s.replace(a,new+a); wr(p,s); print('ok')
