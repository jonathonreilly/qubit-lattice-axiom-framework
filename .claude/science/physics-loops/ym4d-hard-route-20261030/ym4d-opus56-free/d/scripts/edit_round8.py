import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def rep(f,old,new,cnt=1):
    p=os.path.join(D,f); s=open(p).read()
    assert s.count(old)==cnt,(f,s.count(old),old[:70])
    open(p,'w').write(s.replace(old,new))
# F18: the convexity route
rep('sec8.md',"It needs a multiscale analysis (Balaban's class of methods) on a twisted torus. Not attempted.",
"""It needs a multiscale analysis (Balaban's class of methods) on a twisted torus. Not attempted.
  For beta >= C (log n)^p, still far above the physical trajectory, a way without a renormalisation group may exist (GUESS, not carried out): in the Landau-type gauge D* a = 0 minus the logarithm of the Faddeev-Popov determinant is convex (in the continuum form the operator is linear in a), and the Hessian of the action is at least (1 - C delta) L_0
  as long as a is small, <= delta, in a scale-invariant norm. So the measure is log-concave there, and the Brascamp-Lieb inequality would give Gaussian bounds for all n. Missing: (i) that the rest of configuration space has small total weight, which is the problem of large fields at every scale; (ii) covariance bounds for plaquettes without a loss n^{C delta}. Even then the running coupling at the thin scale would tend to 0.""")
# F29: the static reduction
rep('sec8.md',"which I cannot extract from the O(4) papers. Not done.",
"""which I cannot extract from the O(4) papers.
  *A reduction (PROVED, elementary).* The dynamical problem can be replaced by a static one. Let H = exp(-(eps/2) sum_l E_l^2) be the slice operator of the heat-kernel action (E_l^2 = minus the Laplacian in the link l) and S the matter operator of (4.3). The Araki-Lieb-Thirring inequality Tr (B^{1/2} A B^{1/2})^n <= Tr B^{n/2} A^n B^{n/2} gives

    Z(n, w) = Tr_inv (H^{1/2} S H^{1/2})^n <= Tr_inv (S^{n/2} H^n S^{n/2}):

  all the noise of the gauge field may be moved to one time. If n is much larger than the correlation time of the matter, S_U^n is mu_1(U)^n times the projection on Omega_U, and what is left are expectations of exp(-(n eps/2) sum_l E_l^2) in the states F(U) Omega_U of the decoupled sheets. So the missing bound follows from this statement, which contains no dynamical gauge field:
  E exp(-(n eps/2) sum_l E_l^2) <= (1 + small) exp(-(n eps/2) sum_l E[E_l^2]) in these states, uniformly in the cutoff, for a width w of many correlation lengths and n eps w of order one (up to logarithms). By Gauss' law E_l is a matter charge plus a constant. The mean diverges like log^2 of the cutoff, the variance of (1/w) sum_l E_l^2 should be of order 1/(w M) (ARGUED).
  A proof needs an upper bound for the four-point function of the charge density at all scales, sharp up to a constant factor also at scales close to 1/M. The bounds of the O(4) papers that I know lose a factor exp(C (beta log beta)^{1/2}) in the scale, which is too much there. Not done.""")
# F30
rep('sec8.md',"With all sites at once the flux can sit at any of them, and the trace bounds lose the logarithm of their number, as in (F31). Not done; and it says nothing about the gap.",
"""With all sites at once the flux can sit at any of them, and the trace bounds lose the logarithm of their number, as in (F31).
  *What a second attempt showed.* (i) Freeze all fields on the layers u_1 in N Z. The slabs between them are then independent, and |E W(R x T)| is at most the product over the T/N slabs of the norm of the map X -> E[V(0) X V(R)* | layers], V(u_2) = the line of N links at (u_2, x_0) (Durhuus and Frohlich). So it is enough to have decay of V in one slab, for all values of the layers.
  (ii) The obvious next step is to show that V(u_2) is almost Haar distributed given everything else, and to run a percolation argument on cells (block of u_2, x). This cannot be enough, because the first half is true for U(1): in a cell of N heights and 2l columns with everything outside the cell and at the other sites frozen, turning the line by an angle th costs at most C th^2 (beta_12/(N l) + beta l/N) if the angle is spread over all heights,
  so V is almost uniform when N >> beta l and N l >> beta_12 (elementary; Gaussian check in `work/scripts/check_u1_cell.py`), and weakly coupled U(1) has no area law. The reason is that functions which are odd under the centre flips at a neighbour need not be functions of its V: the flux line may break up over the heights.
  (iii) For SU(2) a break point of the flux line carries colour charge of the matter, so Theorem 6 makes it unlikely. A proof has to use this at every step, together with the response of the matter to a rough gauge field to second order in beta_12^{-1/2}: a row has about beta_12/N bonds, each with a current whose mean is of order 1/beta_12 before cancellations. I see no short way to do that. Not done; and it says nothing about the gap.""")
print('ok')
