# Simultaneous slow-band local erasure in the actual Wilson transfer

16 December 2026 UTC, R24 lead, same-lineage working derivation. This attacks the collective rather than one-link obstruction after BC23/VS22, using the period-power mark estimate of D19.1 (working input) and a common conditional cap. The relevant improvement is a single projection for a growing set of spatial links, uniform over the whole slow spectral band without squaring its dimension or multiplying a worst-case exp(C beta) per link. Neither an all-slice coercivity theorem nor a continuum claim.

## CP24.1. Spatial and crossing marks on the entire actual slow band

Use the actual temporal-gauge transfer of CF22, with Ttilde(x,y)=M(x) K(x,y) M(y), K(x,y)=prod_e exp(beta Re(x_e y_e^-1)), M the spatial half multiplier. Probability Haar; coupling scalar factors omitted in both numerator and denominator. Its simple Perron function psi is gauge and flat-sign invariant; top r is unchanged on that subspace, by positivity and simultaneous symmetry. Let P be its exact stationary Markov operator in L2(pi), pi=psi^2 dx (unit normalization), J=pi(dx)P_x(dy). We work with gauge invariant, flat neutral functions. The gauge-projected trace is the ordinary Wilson path law after integrating temporal holonomies, with an optional flat projection; for bounds use gauge projection only (neutral functions form a reducing subspace). At fixed finite n,beta the simple positive top of either trace is r. All spatial periods >=4, beta>=2.

Let p(t)=min(1,C beta^(3/4+9/(2*4)) exp[-(beta-1)t]); increase the absolute C from D19.1. For a fixed spatial face event B={h_p>=t}, multiplying each slice by its indicator yields the positive semidefinite compressed transfer 1_B T 1_B. On an even complete period P0>=4 its trace ratio to the ordinary projected trace is <=p(t)^P0 by the simultaneously marked action deletion D19.1 (one marked spacetime face per slice). Taking even P0->infinity at fixed n,beta yields ||R^(1/2) 1_B R^(1/2)||<=p(t) after Doob normalization R=P on the gauge invariant Hilbert space. The two positive products share the nonzero spectrum. Thus for any unit f in the spectral band [rho,1] of P, rho>0, ||1_B f||^2<=p(t)/rho by writing f=P^(1/2)g, ||g||^2<=1/rho. This is a slow-band estimate, not merely stationary probability.

For a prescribed temporal-gauge link e define C_e(x,y)={1-Re(x_e y_e^-1)>=t}. Multiply the kernel of Ttilde by this symmetric indicator. It commutes with simultaneous gauge and flat signs; restrict to gauge invariants. Its even-period trace is the usual full Wilson trace with the specified mixed plaquette marked at each crossing. Indeed one can average a temporal gauge variable between each consecutive pair, since the marked kernel is equivariant, and then glue; the mark becomes the ordinary mixed face trace in that gauge. Thus the same deletion bound gives ||P_Ce||<=p(t) by even trace roots, where P_Ce is the self-adjoint, positivity-preserving (not asserted PSD) marked kernel in L2(pi). For the symmetric union C over k prescribed crossing links, positivity domination by sum of these k kernels gives ||P_C||<=k p(t) on the invariant space (use |g| in the quadratic form). For any unit invariant f with e(f)=<f,(I-P)f>,

    E_J[1_C |f(X)|^2]
       = Re <f,P_C f> + (1/2) E_J[1_C |f(X)-f(Y)|^2]
       <= k p(t)+e(f).                                   (CP24.1)

This is exact even for complex f. No joint row independence. The even-period norm passage must precede the growing box limit.

## CP24.2. A common conditional cap projection, uniform rank one in selected coordinates

Let I be any deterministic k spatial links with no shared spatial plaquette (arbitrary placement, including disconnected sets). Write z=x_{-I}. Each of the four unit spatial staples around e in I depends only on z; their sum a_e(z) has length A_e<=4. Write u_e=a_e/A_e if A_e>0. For a chosen 0<b<=1 define G1 by A_e>=2 and |x_e-u_e|<=b for every e in I, using Euclidean chord distance in S^3. If G1 fails, a spatial sum of four incident face actions exceeds b^2: for A_e<2, sum is >=4-A_e>2; otherwise sum=4-A_e x_e dot u_e>=A_e |x_e-u_e|^2/2. Hence one of <=4k prescribed spatial faces has h>=b^2/4. For band unit f, the squared mass of the failure is <=4k p(b^2/4)/rho by CP24.1 spatial estimate.

For each z with all A_e>=2 define a common row region O_z={y: |y_e-u_e(z)|<=2b for every e in I}. Let

    G={x in G1: P_x(O_z)>=1/2}.

When x in G1, Y outside O_z requires some |Y_e-X_e|>b. Apply CP24.1 with crossing threshold b^2/2 and Markov's inequality on the row failure. The squared band mass outside G satisfies

    E_pi |f|^2 1_{G^c} <= 4k p(b^2/4)/rho + 2k p(b^2/2)+2e(f).  (CP24.2)

The region G is one measurable record determined by the true normalized row, independent of f. It is invariant under common gauge and flat-sign changes: these are simultaneous orthogonal maps of each link and of its staples and the row is equivariant. It need not be a product cap or have positive probability for every exterior.

Define Q_I, an orthogonal projection in L2(pi), by

    Q_I f(x)=1_G(x) E_pi[f(X)| X_-I=z, X in G],

with value zero on fibers where pi(G|z)=0. Its range is functions of z times the fixed indicator, one conditional dimension per z. It preserves the physical invariant subspace. For x,x' in G with same z, on O_z the log ratio of K(x',y) to K(x,y) is bounded in absolute value by (9/2) beta k b^2: both chord distances to y_e are <=3b and Re(x_e y_e^-1)=1-|x_e-y_e|^2/2. In the actual normalized row the spatial M(x)psi(x) factors cancel and

    P_x(dy)= K(x,y) M(y)psi(y) dy / integral K(x,w)M(w)psi(w)dw.

Consequently the two conditional rows on the common O_z have density ratio between exp(+-9 beta k b^2), even when exterior y coordinates have arbitrary correlations. Each row puts >=1/2 there. The common mass of the full rows is >=a=(1/2)exp[-9 beta k b^2]. For any f use the common min-row measure m_xy' and triangle inequality

    |f(x)-f(x')|^2 <= (2/a) integral (|f(x)-f(y)|^2+|f(x')-f(y)|^2) m_xy'(dy).

Integrate with the symmetric measure pi(dx)1_G(x) pi(dx'|z,G), whose marginals are pi 1_G; each min-row term bounded by own true row. Half of the resulting integral is E_z pi(G|z) Var(f|z,G) <=4 e(f)/a. Add the discarded-band mass from CP24.2. For all unit f in [rho,1],

    ||(I-Q_I)f||^2 <= 4k p(b^2/4)/rho + 2k p(b^2/2)
                      + [2+8 exp(9 beta k b^2)] e(f).     (CP24.3)

There is no factor for total box size or rank of band. The two rows are a comparison with a common intermediate y, not independent Wilson fields; each law/disintegration uses the actual Perron denominator. This removes the product of worst activation prices of BC23.4 for this *restricted* projection, not for full heatbath.

## CP24.3. Growing erasure and failure threshold

Fix d>0 and L>0. For beta sufficiently large set b^2=M log(beta)/beta with a fixed M large enough that p(b^2/4)<= beta^(-L-3) (absolute C and power above). Let I be any admissible set with k<=d beta/(18 M log beta), and rho=1-exp(-d beta)>0. Then CP24.3 gives ||(I-Q_I)Pi_rho||^2<=C beta^(-L-2)+C exp(-d beta/2). In particular every physical slow eigenvector with lattice energy O(exp(-d' beta)), d'>d, is approximately one conditional dimension across O(beta/log beta) simultaneous spatial links, including nonlocal subsets. Same shared Q for all vectors; this is an operator norm, so no cost of multiplying by the number of slow states. For any bounded multiplication F with E_pi[F|z,G]=0, Q_I F Q_I=0 and ||Pi_rho F Pi_rho||<=2||F|| ||(I-Q_I)Pi_rho||. Thus truly conditionally centered local innovations cannot distinguish slow states with bounded norm. This does not apply to arbitrary nonlinear collar; its norm can grow exponentially, and its conditional mean can retain all IR information. The projection depends on true Perron row and exterior and does not define a finite-dimensional global subspace. Erasure on exponentially many overlapping blocks cannot be charged by multiplying the displayed small error without a new joint estimate. At physical a~exp(-c beta), these are still microscopic sets, not an interacting matched block.

Concrete control: periodic massless regulated scalar Gaussian stationary chain has slow coherent Fourier eigenfunction spread across N sites and weak local innovations of order k/N, so even much larger simultaneous erasure holds without a positive physical edge (take regulator m=n^-2 and u/n fixed). For the actual discrete-time stationary scalar Gaussian let a_k=m^2+q(k), cosh E_k=1+a_k/2 and spatial precision Q_k=2 sinh E_k=sqrt(a_k(a_k+4)). Thus Q is at least Laplacian+m^2 as a quadratic form. For the unit constant mode f=sqrt(Q_0/N) sum_x X_x, conditional variance after erasing k sites in an independent set is (Q_0/N) 1_I^T Q_II^(-1) 1_I <= k sqrt(m^2(m^2+4))/[N*(6+m^2)], since Q_II>= (6+m^2)I. This tends to zero for k<=n while n E_0 tends to zero at m=n^-2. This is a control of microscopic conditional erasure, not a claim of Wilson equivalence. No nontrivial matched construction, unique continuum vacuum, or lower physical edge follows.

Read R23-REPLAY, D19.1, CF22, VS22, BC23 and response R3-R4. Uses the actual common restriction and spectral weight comparison motif from the OpenAI Euclidean/arithmetic/adelic/simultaneous/Dedekind readings, separately Alpöge's common-period normalization and lift multiplicity (saved primary records, see other R24 lanes for fresh retrieval); no arithmetic or automorphic implication. Finite diagnostics cap24.py check the spectral band mark/row identity, common-restricted-row ratio, symmetric resampling projection inequality and massless control. Next: obtain a homogeneous collective comparison on a physical rather than polynomial-size block by joint multiscale projection control, or use CP24.3 to remove conditionally centered UV components from a genuine reflected nonlinear readout, paying projection error against its actual norm. Same-lineage only.

Same-lineage adversarial reader R24-audit24 rederived the gauge-projected trace-root and crossing identity, common restricted-row ratio and CP24.3 factor; corrected the Gaussian stationary precision in the original draft before integration.
