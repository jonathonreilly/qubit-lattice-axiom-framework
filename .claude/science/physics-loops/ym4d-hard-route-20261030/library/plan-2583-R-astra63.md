> **Expert prompt (my reconstruction for Tadeusz Balaban, not a quotation).** Build a gauge-invariant comparison of the transfer spectrum at two nearby couplings, with the vacuum contribution cancelled before estimating anything. Test it on an exactly soluble cold crossing first. A bulk action variance loses the volume, a bound on every slope pays for empty levels, and a continuum scaling prediction assumes the flow we need to prove. Find the first estimate that uses the Wilson law, keep every loss in the occupied window, and show what the doubling budget can actually buy.

# R on the periodic Wilson crossing · row 2585

**ARGUED — choice of question.** I would keep the Clay goal. Its shorthand needs the construction and nontriviality requirements of a quantum field theory, including a physical scale. A gap for a sequence of lattice operators by itself would leave those requirements open. My first question here is whether one can pay for the change of *relative* energies by a comparison which only sees the low-energy states at the moving coupling. I will test the proposed quadratic norm as a sufficient intermediate estimate and distinguish its cost from what a proof of a continuum gap would need. I see no need for an account or expenditure.

**CITED — target and notation.** I use the precise formulation in PLAN:19–21 for orientation only. No existence or identification input enters. Here LANE is the staged .claude/science/physics-loops/ym4d-hard-route-20261030, and references to the library are inside LANE. Take PLAN:31–63 with \(D=D_0 2^k\), even \(D_0\ge6\), time \(D\), space \((2D)^3\), and weight \(e^{-\beta(1-\operatorname{ReTr}U_p/2)}\) per face. Write \(T\) for the physical transfer, \(\lambda_0\) for its Perron eigenvalue and \(\lambda_i\) for its positive eigenvalues, counted with multiplicity. Set \(r_i=\lambda_i/\lambda_0,\ x_i=-D\log r_i,\ s=S_D=\sum_{i>0}r_i^D=e^{-w}\). In each repeated eigenspace diagonalize the compression of \(T'\), and put \(k_i=D\langle i,T'i\rangle/\lambda_i\). The question is whether
\[
 V_D(h)^2=\sum_{0<x_i\le h} e^{-x_i}(k_i-k_0)^2
       \ \le K^2 w^2 s,\qquad h=b\log D
\]
with a fixed finite \(K\) in \(u\le w\le\gamma u\). All uses of a repeated level below sum its full block in this convention. The basic positivity and simple top used here are PLAN:278–293, checked at check 0:39. The proofs below are by the author and await the independent check. The numerical guides are never premises.

## 1. Preregistration, before calculation

**CITED.** I use PLAN = library/next-plan-2583-astra63.md:31–69,91–99,232–242,278–308,348–415,418–458,564–646, check 0 = next-plan-2583-astra63-check.md:30–104,248–258,348ff, Theorem S = gap-crux-restate.md:192–203, and the R footer. PLAN, check 0 and the R text have staged SHA-256 prefixes 2e5d5a95, 6bec4b3a and 14c2fb7d. The standing guide and check rules are FINISH.md:69–71,2599. W counts as the first ordinary round. This is the second, including the reserved continuation. I use no unchecked addition as a premise.

**GUESSED — guide registered before running it.** Split the derivative of the log transfer eigenvalue into a temporal convolution part and the two spatial multipliers together. Center *each* at its own vacuum expectation. Can the resulting electric and magnetic changes be charged separately? Test the sufficient upper estimator obtained by taking the sum of their absolute values in each state, then the weighted quadratic norm divided by \(w\sqrt{S_D}\). Compare it with the cost retaining signs before squaring. Also test the more ambitious charge of the separate costs to \(x_i/\beta\). A single direction exceeding a proposed cap is a lower bound on the needed supremum for that estimator. For this guide flag separate cost above \(1/\kappa\), exceeding the per-state test \(2x_i/\beta\), and a factor above two lost to absolute values. Small readings give no upper bound. The cap \(1/\kappa\) is a scale for comparison, not a necessary condition on R.

Use the exact Wilson convolution on one SU(2) holonomy in class functions, spatial factors from half of \(\beta c(1-\cos\theta)\) at each end. Compare the free rotor \(c=0\), the defining weight \(c=(6/D)^2\), and a two-well diagnostic with cost \(1-\cos^2\theta\), \(c=1\). Hold \(D,c\) fixed when differentiating. Tune the first crossing found by bracketing from low coupling to \(w=21\) for \(D=12,24,48,96\), \(b=16\), \(u=18,\gamma=3/2\). Count the whole singlet spectrum of the truncation. Use two resolutions to flag numerical instability (change above \(10^{-4}\) in a cost or the coupling). This tests the estimate on pieces of the law and a change of potential. Neither this smaller spatial graph nor the changed potential is the four-dimensional Wilson experiment. Test directions can suggest a failure of an extrapolation to those models only. No floating result, including a crossing or a multiplicity, will be used as proof.

**CHECKED by me as a numerical guide only.** Files in ym4d-R-2585/ are guide.py and guide.log. The machine already assigned nice 10. An attempt to increase niceness further during an import check reported setpriority denied. The guide checked positive niceness itself, used one BLAS thread, and reported 77,660,160 B peak RSS. The sine transform with \(N=40,80\) nodes represents the Weyl class basis after multiplication by \(\sin\theta\). I used \(I_n(\beta)/I_1(\beta)\), \(n\ge1\), for the normalized temporal eigenvalues, differentiated by the adjacent-order recurrence, and differentiated the two diagonal multipliers. The total heat sum uses positive numerical eigenvalues, and the cutoff applies only to the numerator. There was no resolution flag. Rounded results at \(N=80\) follow. The last column takes the largest ratio of separate charges times \(\beta/x_i\).

|potential|D|tuned \(\beta\)|states retained|cost with signs|separate cost|max ratio|
|---|---:|---:|---:|---:|---:|---:|
|free|12|0.70953|1|0.77294|0.77294|0.5484|
|free|24|1.90182|2|0.46238|0.46238|0.8794|
|free|48|3.83647|2|0.27706|0.27706|1.0629|
|free|96|7.32991|2|0.14499|0.14499|1.0627|
|defining|12|0.71418|1|0.75530|0.77533|0.5537|
|defining|24|1.91529|2|0.44829|0.46117|0.8833|
|defining|48|3.86007|2|0.26852|0.27523|1.0624|
|defining|96|7.37182|2|0.14075|0.14401|1.0616|
|two wells|12|0.60685|1|1.05381|1.05381|0.6395|
|two wells|24|1.30234|1|1.01424|1.01424|1.3209|
|two wells|48|1.92838|1|1.22537|1.22537|2.3630|
|two wells|96|2.44316|1|1.47034|1.47034|3.5923|

**ARGUED.** The \(2x_i/\beta\) test flags the last two rows. In those rows the spatial term helps close the gap. A magnetic term of the favorable sign is unsafe to assume. Neither the factor-of-two loss nor the separate \(1/\kappa\) test is refuted by the tested directions. This guide cannot decide any asymptotic claim.

## 2. A Wilson strip estimate that does not shorten the period

**PROVED (written proof, new here).** Use the unit quaternion representation and chord in \(\mathbb R^4\), so that each plaquette cost is \(\frac12|1-U_p|^2\). Write \(\mathbb E\) for the ordinary periodic law, with arbitrary periods at least three. Choose *any* coordinate as time, of period \(N\). In temporal gauge over an interval of \(l<N\) steps, let \(X_0,X_l\) be the same one transverse link at its two ends. Equivalently \(|X_l-X_0|\) is the chord of the holonomy of the width-one rectangle of length \(l\). There is no temporal seam inside this interval. For every integer \(p\ge1\) and temporal coefficient \(\beta_t>0\),
\[
 \mathbb E|X_l-X_0|^{2p}
 \le 4^p C_{2p}(2p)!\left(\frac{e l}{2p\beta_t}\right)^p,
 \qquad C_m=\left(\sum_{j=0}^m(j+1)^2\right)^2.                    \tag{A}
\]
The other plaquettes in the spatial slice can have their usual Wilson weights. The bound is independent of their coefficient. Neither a shorter-time trace nor a power of the spatial volume appears. This is a statement about all thermal paths, including contributions from states above the cutoff.

*Proof.* Denote by \(B\) the unprojected one-step transfer, with two spatial multipliers as at PLAN:280–286, and by \(P\) the gauge projection. The transfer in that section is \(BP=PB\). Gauge fixing on an open interval leaves unprojected factors \(B\) there and \(BP\) on the other steps. This follows also by successive Haar changes of variables on the slices, absorbing the time links, with the terminal gauge carried by a time link outside the interval. The denominator is \(Z=\operatorname{Tr} PB^N\). On a slice use \(f(x)=a\cdot x_e\) for a real unit four-vector \(a\) and the chosen link \(e\). Define \(B_z=e^{zf}B e^{-zf}\).

Let \(Q\) be the gauge projection to singlets at all vertices except the ends of \(e\), and at each end retain the isotypic spaces of degrees \(0,\ldots,m\) (spin \(j/2\) at degree \(j\)). It commutes with \(B\). Its Haar integral kernel in the gauge variables uses at each exceptional vertex the sum \(\sum_{j=0}^m(j+1)\overline{\chi_j(g)}\). Thus its absolute gauge weight is at most \(C_m\). For clarity, these facts follow from averaging matrix coefficients of unitary irreducibles against the gauge representation. Averaging a matrix intertwiner gives zero between inequivalent irreducibles and the normalized trace times identity within one irreducible, proving the projection formula by orthogonality. The degree \(j\) representations on binary forms of degree \(j\) have dimension \(j+1\) and are irreducible by the distinct torus weights and adjacent raising and lowering operations. Tensoring with the defining representation gives degrees \(j+1,j-1\) by symmetrization and contraction with the invariant alternating form (omit \(-1\)). The dual defining representation is equivalent by this same form. Consequently multiplication by \(f\) increases the largest possible degree at either endpoint by at most one. Only tensor powers generated from singlets are needed.

Take \(m=2p\). Through order \(m\) at zero,
\[
 L(z)=Z^{-1}\operatorname{Tr}\big[(Q B_z Q)^l (BP)^{N-l}\big]
\]
has exactly the coefficients of \(\mathbb E\exp(z(f(X_0)-f(X_l)))\). Indeed expand the endpoint multipliers at every step, starting from \(P\). No intermediate charge outside \(Q\) can be reached with at most \(m\) multiplications. Removing those projections telescopes the phases on the open interval. No claim of equality at nonzero \(z\) is required.

Here is the norm estimate for this entire function. Write \(z=u+iv\) and \(U=e^{ivf}\). The temporal kernel is a product of Gaussians \(\exp(-\beta_t |x_e-y_e|^2/2)\) **restricted** to the spheres. Fourier representation by a centered real Gaussian of covariance \(\beta_t I\) on each link, including the spatial multipliers in the feature map, gives \(B=A^*A\). Completing the square in the chord gives
\[
 B_z=e^{u^2/(2\beta_t)}\, U A^* W A U^*
\]
where \(W\) is multiplication by a unit-modulus phase, from translating the Gaussian kernel by \(u a/\beta_t\) in the selected link. Both \(A\) and \(AU^*Q\) are Hilbert–Schmidt. Schatten Hölder with two factors of index \(2N\) gives
\[
 \|Q B_z Q\|_N
 \le e^{u^2/(2\beta_t)}\|Q U B U^* Q\|_N .
\]
Taking the \(N\)-th power of the last norm, scalar Jensen in an eigenbasis of the compression bounds it by \(\operatorname{Tr}(Q U B^N U^*)\). Inserting the gauge integral for \(Q\), taking absolute values and using the positive *kernel* of \(B^N\) bounds this by \(C_m\operatorname{Tr} PB^N\). This step works even for an imaginary tilt that does not preserve the charge cutoff. The trace identity with gauges follows by splitting the power into two Hilbert–Schmidt kernels. Hölder on all \(N\) steps therefore gives
\[
 |L(z)|\le C_m^{l/N}\exp(l u^2/(2\beta_t)).
\]
All differentiations are valid in trace products by boundedness of \(f\) and the factorization above. Cauchy's formula on the circle \(|z|=\sqrt{2p\beta_t/l}\) proves the scalar moment bound. Sum over four coordinate vectors using \((\sum y_i^2)^p\le4^{p-1}\sum |y_i|^{2p}\). This proves (A). In particular a straight tree path made of thin strips has a much better bound than one obtained by adding the norms of all its individual plaquettes. The gain is a square root of the strip length.


### 2.1 Both sides of the rectangle may grow

**PROVED.** From now on use the isotropic law. Constants denoted by \(C\) are absolute and \(C_q\) in bounds below may depend on a fixed moment order. For \(1\le k,l\le R\), \(R^4\le\beta\), with the rectangle inside a coordinate chart of the lattice (no wrap in its own coordinates),
\[
 \big\|\,|1-U_{k\times l}|\,\big\|_{L^q(\mathbb E)}
             \le C_q\sqrt{kl/\beta}\quad(1\le q<\infty).             \tag{B}
\]
Here is the extra argument required for noncommuting links. In the proof of (A) replace \(X\) by an ordered product of \(k\) successive spatial links and \(f\) by one real coordinate of that product. It is still defining at only two ends, and invariant at internal vertices. The charge argument, including all Taylor coefficients through order \(m\), goes through unchanged. Completing the square for a single linear coordinate is no longer valid.

Factor \(B=A^* A\) instead by inserting a real four-vector per spatial link. In each link \(A(z,x)\) is a constant times \(\exp(-\beta|z-x|^2)\), with the spatial multiplier on the slice, normalized to reproduce the temporal weight. Given \(x,y\), the inserted vectors are independent Gaussians with means \((x_e+y_e)/2\) and covariance \(I/(4\beta)\). Let \(g(z)\) be the same coordinate of the ordered product of \(h(z_e)=2z_e/(1+|z_e|^2)\) on this path. Thus \(|h|\le1\), \(h\) is the identity on the unit sphere, and its first two derivatives are bounded. For \(z\) in this conditional Gaussian law,
\[
 \operatorname{Lip}(g)\le C\sqrt k,\qquad
 \big|2\mathbb E_{x,y}g-f(x)-f(y)\big|
       \le C\Big(k/\beta+k\sum_{e\ {\rm on\ path}} |x_e-y_e|^2\Big).
\]
For the first estimate telescope the product. For the second, independence replaces each factor by its mean. Taylor's theorem costs \(C/\beta\) per factor at the midpoint. The Hessian of the product on a segment in any direction \(v\) costs at most \(C(\sum |v_e|)^2\le C k\sum |v_e|^2\), proving the remaining estimate. The centered Gaussian exponential moment at real \(t\) is at most \(\exp(C t^2 k/\beta)\). For a direct proof take a second independent Gaussian, use Jensen to replace the mean by this copy, and write the difference as the integral of the derivative along a quarter-circle rotation of the two centered Gaussians about their mean. Jensen in the angle bounds the exponential by the angle average with derivative multiplied by \(\pi/2\). At every angle the velocity is an independent centered Gaussian of the same covariance, proving the assertion by the gradient bound.

Write the complex parameter now as \(\zeta=u+iv\). Put \(A_u=e^{-ug}A e^{uf}\). The two factors in \(B_\zeta\) are \(U A_u^*\) and \(A_{-u}U^*\), where \(U=e^{ivf}\). The nonnegative kernel of \(A_u^* A_u\), for either sign, is at most
\[
 e^{C (u^2+|u|)k/\beta}\ B_{\rm weak}(x,y),
\]
where only the \(k\) indicated temporal coefficients are decreased, to \(\beta'=\beta-C |u|k\) with a sufficiently large absolute \(C\). Take \(\beta'\ge\beta/2\). Jensen for compression and the gauge trace estimate from (A) bound
\[
 \|A_{\pm u} U^* Q\|_{2N}^{2N}
 \le C_m e^{C N(u^2+|u|)k/\beta}\operatorname{Tr}(P B_{\rm weak}^N).
\]
This uses pointwise domination *inside* the integral for the trace after removing the compression. The new kernel is gauge equivariant. As quadratic forms \(0\le B_{\rm weak}\le(\beta/\beta')^{2k}B\), by comparing the Fourier Gaussian densities in the \(k\) four-dimensional factors before restricting to the spheres. On the invariant space, ordered eigenvalue comparison by the Rayleigh principle then bounds the last trace by \((\beta/\beta')^{2kN}Z\). No operator monotonicity of taking powers is needed.

Using these bounds in Hölder as before gives
\[
 |L(\zeta)|\le C_m^{l/N}
     \exp\!\left(C l (|u|^2 k+|u| k^2)/\beta\right).
\]
Choose the radius \(c\sqrt{\beta/(kl)}\) with a sufficiently small absolute \(c>0\). The weakened coefficient is admissible and the extra exponent is bounded because \(k^3 l\le\beta\). Cauchy's coefficient bound, summing coordinates and increasing the even moment if necessary prove (B). The loss \(k^2\) in the term linear in \(|u|\) has been paid. This proof uses the actual weight on each link, including when that link belongs to a very long time slice.


## 3. A local frame and the bulk subtraction

**PROVED.** Take a four-dimensional cube with vertices \(\{0,\ldots,R\}^4\), \(R=2^j\), large enough to contain the cutoffs used below, \(R^4\le\beta\). Use all edges and faces contained in the cube, with one orientation per cell. Put \(J=1+\log R\). The following \(L^q\) bounds refer to the unconditioned Wilson torus, for fixed finite \(q\), uniformly in the position of the cube. Frame variables \(G_v\) are averages of products of links along paths from the origin to \(v\), with inverse on reverse edges. Each path has length at most \(C R\) and visits any individual edge at most \(C J\) times. They satisfy
\[
 |G_v|\le1,\qquad
 \|G_v U_{vw}-G_w\|_q\le C_q J/\sqrt\beta,\qquad
 \|1-|G_v|^2\|_q\le C_q R^2/\beta.                                \tag{C}
\]
Quaternion norms inside probability norms are Euclidean. No division by \(G_v\) occurs.

*Construction and proof.* At the corners take the product along the coordinate-ordered path from the origin. Neighboring corner discrepancies have norm at most \(C_q R/\sqrt\beta\) by (B), interchanging coordinate segments. On refining a mesh \(r\) to \(r/2\), express a new vertex \(v\) as the center of the smallest old face containing it (including edges, cubes, and points). Select an old corner \(a\) of that face uniformly, append a coordinate-ordered path from \(a\) to \(v\) to its old paths, and average. Equivalently, independently round every midpoint coordinate to either endpoint. The summable length and edge visit bounds follow from the dyadic construction.

Let \(b_r\) be the largest \(L^q\) discrepancy across one mesh \(r\) edge, using the straight product along it. Couple the parent corners for neighbors at mesh \(r/2\) by identical rounding in their common coordinates. In their varying coordinate one is fixed and the other at a midpoint, so half the time the parents agree and half the time they are old neighbors. The cost of aligning the appended paths is at most \(C_q r/\sqrt\beta\). Indeed move the segment in the varying coordinate past each common segment by a rectangle interchange, combining or cancelling collinear pieces. All rectangles have sides at most \(r\), and multiplication on either side by unit quaternions preserves chord. Thus
\[
 b_{r/2}\le b_r/2+C_q r/\sqrt\beta,\qquad
 b_r\le C_q(1+\log(R/r))r/\sqrt\beta .
\]
For two possible parents of the *same* vertex, move between them along at most four old edges, then align the paths by the same interchanges. Thus in \(L^{2q}\) the difference of any two transported parent averages is bounded by \(C_q(1+\log(R/r))r/\sqrt\beta\), using the recurrence at \(2q\). The loss of squared norm of an average, beyond the average of the losses, is half the mean squared pair difference. Summing over refinements costs at most \(C_q R^2/\beta\) by geometric summability, proving (C).

Two further bounds will be used for derivatives. Take any elementary axial tree in the cube given by coordinate-ordered paths from its origin. In those frames the transformed links \(U^0_e\) obey
\[
 \|1-U^0_e\|_q\le C_q\sqrt{R/\beta}.
\]
To see this, commute the extra unit step past at most three later segments, now using (A). All the individual paths in (C), and any prefix or suffix of one, differ in axial coordinates from the identity by at most \(C_q R^{3/2}/\sqrt\beta\) in \(L^q\), by telescoping. The same holds for the averages. This coarser bound will only be used where the trace in the three color directions cancels the leading term. An axial frame used for a derivative estimate is frozen at the configuration being evaluated. Gauge covariance allows evaluating the differential at that transformed configuration.

### 3.1 Turning a local error into the requested spectral norm

**PROVED.** Let \(Y\) be a real path observable on an interval of \(l\) transfer steps, \(2l\le D\), and \(T_Y\) the corresponding integrated kernel on that interval. For a real orthonormal eigenbasis write
\[
 y_i=\lambda_i^{-l}\langle i,T_Y i\rangle .
\]
It suffices to use gauge-invariant insertions and the actual periodic path integral, leaving the time links inside. Two opposite intervals, one reversed, give
\[
 \sum_i r_i^D |y_i|^2
 \ \le\ \lambda_0^{-D}
   \operatorname{Tr}\!\left(T^{D/2-l}T_Y T^{D/2-l}T_Y^*\right)
 \ \le\ (1+S_D)\,\mathbb E_D |Y|^2 .                                \tag{D}
\]
Expand the trace and keep only the diagonal for the first inequality, then apply Cauchy–Schwarz and reflection symmetry in the path integral. One can take \(Y\) strictly inside the interval by adding steps. The normalization of each diagonal entry is unchanged by adding unmarked steps. For \(s=S_D\), subtraction of the vacuum has norm at most \(\sqrt{1+s}\) as a map from the full weighted square norm to the excited one. Indeed a vector of excited values of norm \(a\) and a vacuum value of modulus \(b\) gives at most \(a+\sqrt s\,b\). Hence the relative norm is at most \((1+s)\|Y\|_2\). This remains true on any subset in the definition of R.

Use a basis diagonalizing each compression of \(T'\) and resolving the spatial translations when useful (alternatively average the insertions over spatial translates). If \(Y\) is the sum of the six plaquette costs based at one vertex, averaged over spatial translates, then
\[
 k_i=-\mathcal V y_i,\qquad \mathcal V=D(2D)^3 .
\]
A spatial plaquette can be taken at either end of a step, by the eigen-equation. Temporal translation inside a longer insertion works by the same equation. A local Haar divergence of the form \(\operatorname{div}V-\beta\,\delta_V H\), for the full action cost \(H\), has **zero** diagonal when all varied links and the support are strictly inside the marked interval. This follows by integration by parts at each fixed pair of endpoint slices. Neither an eigenfunction derivative nor a factor \(r_i^{-l}\) is paid for this zero. This fact will be used before taking the square norm.


### 3.2 An interior test field

**PROVED.** The following deterministic operators use real oriented cochains on the cube with counting measure. Write \(d\) for exterior difference (forward differences on faces), \(d^*\) for its transpose and \(L=d^\dagger\) for the Moore–Penrose inverse from two- to one-cochains. In formulas involving gradients \(d\) carries the relevant degree. Thus \(dL\) projects orthogonally onto the curls, \(Ld\) projects onto the orthogonal complement of closed one-cochains, and \(d^* L=0\) with \(d^*\) from edges to vertices. Set \(n=R^4\). We use
\[
 \|L\|_{\rm op}\le CR,\qquad \|L\|_{\rm HS}^2\le C n.               \tag{E}
\]
For a proof, in one dimension the vertex Laplacian on the path of \(R+1\) vertices has the cosine basis \(\cos(\pi k(x+1/2)/(R+1))\), \(0\le k\le R\), with eigenvalues \(4\sin^2(\pi k/(2(R+1)))\) by the difference equation including the end vertices. The nonconstant gradients give the edge basis with the same positive eigenvalues. On the tensor product, the Hodge Laplacian \(d^*d+dd^*\) is the sum of these one-dimensional operators, taking the edge version on coordinates present in the cell direction. Mixed terms cancel by the alternating incidence signs. On the orthogonal complement of the kernel of curl only \(d^*d\) contributes. Its inverse trace there is bounded by \(C\sum_{0<|k|\le 2R} R^2/|k|^2\le C R^4\) in dimension four by summing dyadic shells, and its smallest positive eigenvalue is bounded below by \(c/R^2\). This proves (E).

Choose a fixed smooth nonnegative bump in the middle half of the unit cube, positive on a smaller open cube, bounded by one. Write \(\phi(x)\) for its value at \(x/R\), applied to the *base* of each cell. First and second differences cost \(C/R,C/R^2\), respectively, and \(c n\le W=\sum_x\phi(x)\le Cn\) for large \(R\). All incidence calculations involving \(\phi\) are in the interior.

Here is a discrete localization estimate for a co-closed one-cochain \(B_1\), extended by zero beyond the cube. It remains co-closed on the whole lattice, since the adjoint on the cube sums exactly the incident edges. In this paragraph use the infinite lattice for sums, except where explicitly restricted. Writing \(B_i\) for its components, \(\nabla_i=\tau_i-1\) and \(\nabla_i^*=\tau_{-i}-1\) with \(\tau_i\) forward shift,
\[
 \left|\langle dB_1,d(\phi B_1)\rangle
                   -\sum_p\phi(p)|dB_1(p)|^2\right|
 \le C R^{-2}\|B_1\|^2+C R^{-1}\|d B_1\|_{\rm cube}^2 .            \tag{F}
\]
To justify the **interior** norm on the right, first use the scalar Laplacian identity \(d^*d B_1=\sum_j\nabla_j^*\nabla_j B_1\). In the pairing with \(\phi B_1\), expanding the product gives the sum of \(\phi|\nabla_j B_i|^2\) plus
\[
 \tfrac12\sum_{i,j,x}\nabla_j\phi\,[\nabla_j |B_i|^2+|\nabla_j B_i|^2] .
\]
The first term in brackets costs \(C R^{-2}\|B_1\|^2\) by summation by parts. The difference between the sum of the localized gradient squares and the localized curl squares is the cross sum
\(\sum\phi\,\nabla_j B_i\cdot\nabla_i B_j\).
Move \(\nabla_j\) off \(B_i\) by the adjoint product rule. The term with \(\phi\,\nabla_j^*\nabla_i B_j\) vanishes after summing \(j\). What remains is
\(\sum B_i\cdot(\nabla_j^*\phi)\tau_{-j}\nabla_i B_j\).
Move \(\nabla_i\) off \(\tau_{-j}B_j\). The term with \((\nabla_i^* B_i)(\nabla_j^*\phi)\) vanishes after summing \(i\), leaving only a second difference of \(\phi\), as required. Finally the sum of gradient squares on the support of \(\nabla\phi\) is at most \(C(\|dB_1\|_{\rm cube}^2+R^{-2}\|B_1\|^2)\). Multiply \(B_1\) by a larger cutoff equal to one on that support and its neighbors, still in the interior. The full gradient square sum of the product equals its curl square sum plus its divergence square sum, by the scalar Laplacian identity with both terms. The product rule and co-closedness give the asserted bound. This proves (F) without charging a boundary curl of the zero extension.

Return to quaternions, identifying imaginary quaternions with orthonormal \(\mathbb R^3\). For an edge \(e=vw\) and face \(p\) based at \(v\), put
\[
 A_e=\Im(G_v U_e\overline G_w),\qquad
 F_p=\Im(G_v U_p\overline G_v),\qquad B_1=L F .
\]
Here \(A\) is a local one-cochain, distinct from PLAN's normalized transfer. Use the norm
\[
 [Z]_q=\left\|\left(n^{-1}\sum_a |Z_a|^2\right)^{1/2}\right\|_q .
\]
In particular a pointwise-in-cell \(L^q\) bound implies the corresponding bracket bound for \(q\ge2\), up to absolute cell counts. Put \(a=J/\sqrt\beta\). Then
\[
 [A]_q\le C_q a,\quad [F]_q\le C_q/\sqrt\beta,\quad
 [F-dA]_q+[F-dB_1]_q\le C_q a^2,\quad [B_1]_q\le C_q a.           \tag{G}
\]
Indeed each framed edge differs from 1 by \(O_q(a)\) by (C), including the squared norm loss since \(R^4\le\beta\). Multiply the four framed edges, conjugating reverse ones. Their imaginary part is \(dA\) plus terms containing at least two deviations, of norm \(O_q(a^2)\) by Hölder. It is also \(F_p\) times the product of the three intermediate squared frame norms. The error here costs \(C_q R^2/\beta^{3/2}\) by (A),(C). Orthogonal projection gives the other curl bound. Finally \(B_1=L dA+L(F-dA)\), and (E) gives \(C_q(a+R a^2)\le C_q' a\). All \(O_q\) in this proof are bounds in probability norm, with finite absolute constants for each fixed \(q\).


### 3.3 The Ward estimate, including the derivative of the frame

**PROVED.** Use the link variation \(\dot U_e=V_e U_e\), where
\[
 V_e=\overline G_v\,(\phi B_1)_e\,G_v
\]
is imaginary at the start \(v\) of the oriented edge, zero outside the support of \(\phi\). All expressions are smooth, including at zero frame. Under a vertex gauge transformation \(G_v\) transforms as a path from the common root and \(V_e\) by conjugation at \(v\). Let \(H_p=1-\operatorname{Re} U_p\), with \(\operatorname{Re}\) the scalar quaternion part. For each fixed finite \(q\ge2\),
\[
\begin{split}
 n^{-1}\left\|\delta_V H-2\sum_p\phi(p) H_p\right\|_q
     &\le {C_q\over\beta}
       \left({J^2\over R^2}+{J^2\over\sqrt\beta}\right),              \tag{I}\\
 n^{-1}\left\|\operatorname{div} V-
       3\sum_e\phi(e)(Ld)_{ee}\right\|_q
     &\le C_q\left({J^2\over\sqrt\beta}\right).                       \tag{II}
\end{split}
\]
The constants in (I),(II) do not depend on the torus or the window.

*Action.* The derivative of a face cost for one forward occurrence is the dot product of its imaginary holonomy with the variation at the start of that edge transported to the base. For a reverse occurrence use the negative of the variation transported from the positive edge's start, i.e. along the prefix including that reverse edge. This follows by differentiating the inverse and cyclically taking the real part. For any such prefix \(P_{pv}\) from the base \(z\) to \(v\), \(\|G_z P_{pv}-G_v\|_{2q}\le C_q a\) by (C), including reversed steps. Thus replacing the transported variation by one in the common frame gives
\[
 n^{-1}\|\delta_V H-\langle F,d(\phi B_1)\rangle\|_q
           \le C_q a^2/\sqrt\beta .
\]
In detail the coefficient multiplying \((\phi B_1)_e\) differs from the signed \(F_p\) by at most \(2|\Im U_p|\,|G_z P_{pv}-G_v|\). Apply Cauchy–Schwarz over incidences, bounded incidence counts, then Hölder in the law and (G). The product rule gives \([d(\phi B_1)]_{2q}\le C_q(\beta^{-1/2}+a/R)\). Here and below \(J/R\) is bounded. Replacing \(F\) by \(dB_1\) therefore costs at most \(C_q a^2/\sqrt\beta\) per \(n\). Apply (F),(G), at cost \(C_q(a^2/R^2+1/(\beta R))\), then replace the two curls in the localized squares back by \(F\), at cost \(C_q a^2/\sqrt\beta\). **At this stage the \(1/(\beta R)\) term would exceed (I).** The next refinement is needed.

For (I),(II) take, from the outset in \(V\) and in the deterministic constant in (II), the edge weight \(\phi_i=M_i\phi\) and in (I) the face weight \(\phi_{ij}=M_iM_j\phi\), where \(M_i=(1+\tau_i)/2\). Thus each orientation still has weight sum \(W\). The product rule estimates above are unchanged. Here is the sharpened (F). The scalar Laplacian calculation gives exactly \(\sum (M_j\phi_i)|\nabla_j B_i|^2\) plus the term with \(\nabla_j |B_i|^2\), which costs \(C R^{-2}\|B_1\|^2\). In the cross sum with weight \(\phi_{ij}\), move \(\nabla_j\) as before. The coefficient of \(\nabla_j^*\nabla_i B_j\) can be taken to be \(\phi_i\) by expanding the two face weights at the center of edge \(i\). More explicitly
\[
 \nabla_j^*(\phi_{ij} C)
   =\phi_i\nabla_j^* C-(M_i\partial_j\phi) M_j^* C
           + O(R^{-2})(|C|+|\tau_{-j}C|),
 \qquad \partial_j=(\tau_j-\tau_{-j})/2 .
\]
This is just addition and subtraction of the two neighboring weights. Apply it to \(C=\nabla_i B_j\). The first term cancels by co-closedness. The second pairs \(B_i(M_i\partial_j\phi)\) with \(\nabla_i M_j^* B_j\). Moving \(\nabla_i\) gives a leading term \((\partial_j\phi)\nabla_i^*B_i\), vanishing after summing \(i\), and only second differences times shifted \(B_i\) besides it. The error costs \(C R^{-2}\|B_1\|^2\) since first differences are bounded on the full square norm. Thus the centered version drops the \(R^{-1}\) term altogether, even with zero extension. This gives the error \(C_q a^2/R^2+C_q/(\beta R^2)\). Finally
\[
 |F_p|^2=|G_z|^4(2H_p-H_p^2).
\]
The replacement by \(2H_p\) costs \(C_q(\beta^{-2}+R^2/\beta^2)\) by (A),(C), as permitted in (I).


*Divergence.* In the left variation coordinates \(\delta U_e=\xi U_e\) the three constant directions are divergence free by Haar invariance. Take the trace of the derivative of each \(V_e\) in \(\xi\). There are three kinds of derivative.

1. Hit the holonomy in \(F_p\), holding all frames fixed. Only incidences \(p\ni e\) occur. Transport of \(\xi\) to the base of the plaquette has the incidence sign of \(d_{pe}\), for the same prefix as above. The linear map \(\Im(\xi U_p)\) differs from \(\xi\) by at most \(|1-U_p|\,|\xi|\). Composing the two frame maps changes the remaining identity by \(O_q(a)\), since \(\overline G_v G_z P_{pv}\) differs from one by \(O_q(a)\) by (C). The trace is therefore \(3d_{pe}+O_q(a)\). The sum against \(\phi_i(e)L_{ep}\) costs \(C_q n a\) beyond the stated constant, by (E) and bounded incidence.
2. Hit either copy of the outer \(G_v\) in \(V_e\). Each visit to \(e\) in a path gives derivative of norm at most one, hence the two terms together cost \(C J |(B_1)_e|\) per edge. Summed and divided by \(n\) this costs \(C_q J a\).
3. Hit the frame at the base \(z\) of a face \(p\) inside \(F_p\). Denote by \(m_{ze}\) the mean unsigned number of occurrences of \(e\) in the paths to \(z\). Thus \(\sum_e m_{ze}\le CR\), \(\max_e m_{ze}\le C J\). The relevant expression to differentiate is \(G_z(\Im U_p)\overline G_z\), since the real part gives a real scalar even upon differentiating the frame. For this calculation put the configuration in the **frozen** axial coordinates used after (C). The derivative of \(G_z\) is a sum of path terms, each of which acts as \(\xi\mapsto\pm P_1\xi P_2\) for unitary segments (including the differentiated link on the appropriate side). Replacing those segments and the other frame factors, including the outer maps, by identities gives a multiple of
\[
                       \xi\longmapsto [\xi,\Im U_p] .
\]
Its real trace on the three imaginary coordinates is zero. The norm in \(L^q\) of the actual trace is at most \(C_q m_{ze}R^{3/2}/\beta\). Indeed each replacement costs \(C_{2q} R^{3/2}/\sqrt\beta\) by the path estimate, multiplied by \(\|\Im U_p\|_{2q}\le C_q/\sqrt\beta\). For fixed \(p\), \(\sum_e m_{ze}^2\le C R J\). Thus Cauchy–Schwarz with (E) gives, per \(n\), at most \(C_q R^2\sqrt J/\beta\), allowed by \(R^4\le\beta\).

This proves (II). Keeping the color trace here matters. Even a loss of \(\sqrt R\) on the uncentered frame derivative would alter the estimate. The proof uses quaternion multiplication, dimension three for the tangent space, the trace of its adjoint bracket, and the Gaussian chord form of the defining Wilson law. These are actual properties of this nonabelian law. They have not been shown to produce a spectral separation from an abelian theory.

### 3.4 Consequence on the moving crossing

**PROVED.** Take \(R=2^j\) sufficiently large, \(R^4\le\beta\) and \(2(R+2)\le D\). Insert the Ward identity divided by \(2\beta W\) and average the cube over spatial translations. On every diagonal this replaces the sum of the six costs per site by a scalar independent of the state plus an error of \(L^2\) norm at most
\[
     {C\over\beta}\left({J^2\over R^2}+{J^2\over\sqrt\beta}\right).
\]
Indeed every orientation has weight sum \(W\), and time placement does not affect its diagonal entry. The errors are exactly (I) divided by \(2W\) and (II) divided by \(2\beta W\). The scalar is \(3\sum_e\phi_i(e)(Ld)_{ee}/(2\beta W)\), which need not be approximated. The varied links lie in the interior and an interval of length \(R+2\) fits. Apply (D) *after* dropping the scalar. With \(s=S_D=e^{-w}\) we get
\[
 \boxed{\quad
 {V_D(\infty)\over w\sqrt s}
 \le {C(1+s)\over w\sqrt s}\,{\mathcal V\over\beta}
       J^2\left(R^{-2}+\beta^{-1/2}\right).\quad}                    \tag{J}
\]
In particular at \(\beta\to\infty\) with \(\beta^{1/4}\le (D-4)/2\) take the largest dyadic \(R\le\beta^{1/4}\). The power of \(\beta\) in the denominator is now \(3/2\), with loss \((1+\log\beta)^2\). There is no \(b\), charge multiplicity cutoff, half-time count, eigenvalue spacing, isolation of an excited state or implicit tail assumption in (J). It bounds the *whole* sum. For still larger \(\beta\) choose the largest admissible dyadic \(R\). On a fixed window the front factor is bounded by \(C(1+e^{-u})e^{\gamma u/2}/u\). It is very expensive on a cold box. The constant \(C\) in (J) is an absolute existence constant from the displayed moment and cutoff estimates, not a computed budget constant.


## 4. Locating an actual band coupling and pricing the two signs

**PROVED.** Let \(L_s=2D\), \(E=3 L_s^3\) (spatial links, also spatial faces per slice), and let
\[
 \mu(\beta)=\frac{\int(1-\operatorname{Re}g)e^{-\beta(1-\operatorname{Re}g)}\,dg}
                    {\int e^{-\beta(1-\operatorname{Re}g)}\,dg}.
\]
On any of the periodic rectangles with independently positive coefficients per plaquette orientation, the mean of each face cost of coefficient \(\beta\) is bounded by
\[
                      \mu(\beta)\le\min(1,3/(2\beta)).              \tag{K}
\]
Here coefficients do not vary with position. For a proof take a time direction inside the face and unproject the transfer. The one-link central convolution at degree \(j\) has eigenvalue \(2e^{-\beta}I_{j+1}(\beta)/\beta\), where \(I_n=\pi^{-1}\int_0^\pi e^{\beta\cos\theta}\cos(n\theta)\,d\theta\). Indeed averaging the character \(\sin((j+1)\theta)/\sin\theta\) against the class density \(2\sin^2\theta/\pi\), dividing by \(j+1\), and integrating by parts gives this value. The coefficients span densely by polynomial approximation in quaternion entries and the tensor decomposition in §2. The ratios \(I_{j+1}/I_1\) are increasing for \(j>0\). To see this for consecutive indices, the power series obtained by multiplying the two exponential series on the unit circle has terms \((\beta/2)^{2a+n}/(a!(a+n)!)\), \(a\ge0\). It gives \(I_n''+I_n'/\beta=(1+n^2/\beta^2)I_n\). Thus \(\beta(I_{n+1}' I_n-I_{n+1}I_n')\) starts at zero and has derivative \((2n+1)I_{n+1}I_n/\beta>0\). Multiply consecutive ratios. This also gives a direct verification of the normalized multiplier used in the guide.

Consequently minus the one-link kernel derivative is bounded **as a form** by \(\mu\) times that kernel, although the derivative can have either spectral sign. Tensor with the other nonnegative factors, multiply on both sides by the spatial factors, project and trace with the remaining positive power. This proves the first bound for the marked temporal face. Rotation covers every face. The bound by 1 follows from the Haar mean and differentiation. For the other bound the scalar cost \(t\) has density proportional to \(e^{-\beta t} t^{1/2}(2-t)^{1/2}\) on \([0,2]\). The decreasing factor \((2-t)_+^{1/2}\) lowers the mean for the gamma density of shape \(3/2\), by pairing independent copies. This proves (K). In particular for \(F=\log\lambda_0\),
\[
 0\le-F'\le 2E\mu(\beta).
\]
Each separate derivative (simultaneous temporal coefficients, or simultaneous spatial ones) costs at most \(E\mu\) of its own coefficient. Take the infinite-time limit in (K) at fixed space using simplicity and the spectral expansion. This applies also when the two coefficients differ.

### 4.1 A center-odd trial vector on the given torus

**PROVED.** For \(D\ge6\), the window implies
\[
                  \beta\le {12D\over 1-e^{-w/D}} .                     \tag{L}
\]
Moreover for each fixed \(w_*>0\), the first hit
\[
     \beta_D(w_*)=\min\{\beta>0:S_D(\beta)=e^{-w_*}\}
\]
exists, and (L) holds there with \(w=w_*\). There is no assumption about further hits.

Here are details of the periodic seam. In the physical vacuum use the function \(f(x)=\operatorname{Re} U_C(x)\), where \(C\) winds straight once around a spatial axis of length \(L_s\). The flip of one whole transverse cut by the central element \(-1\) preserves the transfer under simultaneous action on the two slices. Its simple positive top vector \(\Omega\) is invariant and \(f\Omega\perp\Omega\). Also \(\|f\Omega\|^2\ge1/4\). On a finite torus \(4 f^2=1+\chi_2(U_C)\). Using \(C\)'s direction for transfer, integrate time links away except for the terminal gauge at the seam. The character insertion on that gauge gives \(1/3\) times the orthogonal projection onto degree 2 at that vertex and singlets at the others. Its trace against the positive power of the unprojected transfer is nonnegative. Take the long-time limit in the original time direction.

Consider the width-one rectangle between \(C\) at two consecutive times, including the time link joining their starting points. The real trace of its holonomy, normalized as throughout, is the quaternion inner product of the two winding holonomies after parallel transport. Its expected cost is at most \(L_s\mu(\beta)\). For the proof, still on the finite torus, view the winding direction as time of length \(N=L_s\). The expected real part at length \(k\) for \(0\le k\le N\) is
\[
 a_k=Z^{-1}\sum_{\alpha=1}^4
             \operatorname{Tr}(P B^{N-k} X_\alpha B^k X_\alpha),
\]
where \(X_\alpha\) is multiplication by the corresponding coordinate of the transverse link. For \(k=N\) the projection remains at the seam, acting between the two endpoint coordinates. The formula follows by transporting in temporal gauge as in (A), leaving the seam gauge integral even when no unmarked step remains. Equivalently write the boundary variable as a gauge transform of the initial one. By simultaneous diagonalization of \(P,B\), the terms are nonnegative multiples of \(b_i^{N-k}b_j^k\) for nonnegative eigenvalues. Each is convex on the integer interval, including zero eigenvalues by continuity from above. Hence \(1-a_N\le N(1-a_1)\le N\mu\), since \(a_0=1\). This argument is valid also for a rectangle closing around the torus.

The squared difference of the two values of \(f\) is bounded by the squared quaternion chord just estimated. In the original infinite-time limit, the Dirichlet energy
\(\langle f\Omega,(1-T/\lambda_0) f\Omega\rangle\)
is half the mean squared difference. Thus
\[
 1-r_1\le4L_s\mu(\beta)\le 6 L_s/\beta .
\]
With \(L_s=2D\) this last expression is \(12D/\beta\). But \(r_1\le e^{-w/D}\) by the full excitation sum. This proves (L). At zero coupling the transfer has rank one, the heat sum is continuous by the bounded integral and continuity of the simple top, and at fixed \(D\), \(r_1^D\to1\) as \(\beta\to\infty\) by the trial. The intermediate value theorem gives the stated first hit. In particular at \(\beta_D(21)\) and throughout the admitted window the upper scale is \(O_u(D^2)\), so the growing-\(\beta\) choice in (J) always fits at large \(D\). This argument uses the nontrivial center for the trial only.


### 4.2 Explicit separate prices at all positive couplings

**PROVED.** Here is a bound without unspecified constants. Normalize the one-step path measure with boundary values \(i(x)i(y)\) by \(\lambda_0\). Its mass is \(r=r_i\) and its total variation is at most one by the Rayleigh principle applied to \(|i|\). Thus its negative mass is at most \((1-r)/2\). For a chosen half of the action (temporal, or the spatial half-sum) let \(H_a\ge0\) be the corresponding slab cost and \(M_a=\langle\Omega,T_{H_a}\Omega\rangle/\lambda_0\in[0,E\mu]\). Let \(P_a,N_a\) be the integrals of that cost against the positive and negative parts of this signed measure. For any \(0<t<\beta\) put
\[
 c(t)=E\int_{\beta-t}^{\beta}\mu(z)\,dz
 \le E\min\{t,\tfrac32\log(\beta/(\beta-t))\},\qquad
 J_t(p)={p\over t}\,[c(t)+\log(1/p)],\quad J_t(0)=0 .
\]
A subset of either part of mass \(p\) pays at most \(J_t(p)\) for that integral. Indeed its \(e^{tH_a}\) integral is at most the Rayleigh bound \(\lambda_0(\beta_a-t)/\lambda_0\) with the other coefficient fixed, bounded by \(e^{c(t)}\) by (K). Apply scalar Jensen. Define
\[
 P^*(r)=\min\{2E,\inf_{0<t<\beta}\max_{r\le p\le(1+r)/2}J_t(p)\},
 \quad
 N^*(r)=\min\{E(1-r),\inf_{0<t<\beta}J_t((1-r)/2)\}
\]
for \(r\ge1/2\). The maximum for the negative part is at its allowed right endpoint since \(p\le1/4\). For each separate derivative, the centered speed before multiplying by \(D\) lies in
\[
        [\,M_a-P^*(r)/r,\ M_a+N^*(r)/r\,].
\]
For the temporal part the left endpoint can also be raised to \(M_a-E\mu\) by the form bound used in (K). This is exactly the split in the guide. No magnetic sign assumption enters. At a collision resolve the *total* compression, then take the two expectations in each of those basis vectors. The form bounds hold for every unit vector there, whether the two separate compressions commute or not.

For the best use of the same argument on the signed sum replace \(E\) by \(2E\) in \(c,P^*,N^*\), use the actual total \(M_0=-F'\), and put
\[
 B(r)=\max\{P^*_{\rm tot}(r)/r-M_0,\ M_0+N^*_{\rm tot}(r)/r\}.
\]
This gives the explicit price \(D\,(\sum_{0<x_i\le h}e^{-x_i} B(r_i)^2/s)^{1/2}/w\), or \(D\sup_{r\ge e^{-h/D}}B(r)/w\) with \(r\le1\), for \(h/D\le\log2\). Intersect the signed interval with the sum of the two separate intervals if that improves it. A version requiring no computed \(M_0\) follows by maximizing over \(0\le M_0\le 2E\mu\).

For clarity the last version costs at most
\[
 {D\over w}\left( 2E\min(1,3/(2\beta))+
   {C\over\beta}(\sqrt{E h/D}+E h/D+(1+h/D))\right)                 \tag{M}
\]
when \(\beta\ge3/2\). Indeed take \(t=\beta\sqrt{(h/D)/E}\) for sufficiently large \(D\). For the positive part \(p\log(1/p)\le 1-p\le h/D\). For the negative part \(p\log(1/p)\le C\sqrt p\) would lose \(\sqrt E\) here. Instead for \(h=b\log D\) use \(p\log(1/p)\le C(h/D)\log(2D/h)\). Its divided cost is at most \(C\sqrt{E h/D}\log(2D/h)/\beta\), absorbed by \(C E h/(D\beta)\) at fixed \(b>0\) for large \(D\). Use \(-\log(1-y)\le y+2y^2\) for small \(y\). For smaller \(\beta\) the bounded slab costs already give a finite price \(4ED e^{h/D}/w\) since both signed expectations lie between \(-2E(1-r)/r\) and \(4E(1+r)/(2r)\) before centering, and the vacuum is between 0 and \(4E\). The sharper direct bound for the distance of the two values is \(2E(1+r)/r\). The symbolic expression preceding (M) avoids these asymptotic simplifications. These bounds cover every fixed positive \(b\). Equation (J) has the better large-\(\beta\) order.


## 5. Costs on a traversal

**PROVED — two refinements.** First, the loss \(s^{-1/2}\) in (J) can be reduced unconditionally, even with the full spectrum. For a fixed power of two \(m\ge2\) dividing \(D\), take \(m(R+2)\le D\). Replace (D) by
\[
              \sum_i r_i^D |y_i|^m\le(1+s)\mathbb E_D |Y|^m .       \tag{N}
\]
In fact, take \(C=T^{(D/m-l)/2} T_Y T^{(D/m-l)/2}\). The sum of diagonal absolute \(m\)-th powers is bounded by \(\operatorname{Tr}(C^*C)^{m/2}\) by scalar Jensen on \(C^*C\) and Cauchy–Schwarz. In the cyclic product only nonnegative integer gaps \(D/m-l\) occur. Hölder for the \(m\) equally spaced insertions, alternately reversed, proves (N) after division by \(\lambda_0^D\). Hölder over the excited levels and the vacuum term now give the replacement
\[
 {C(1+s)\over w\sqrt s}
    \quad\rightsquigarrow\quad
 {C_m (1+s)^{1/m}\over w}(s^{-1/m}+1)                               \tag{N1}
\]
in (J). Here \(C_m\) includes the order \(m\) moment constants of the Ward calculation. This \(C_m\) need not be small and is unrelated to the representation count in (A). One can take a fixed dyadic \(m\ge\gamma u\) at all sufficiently large sizes since (L) makes the block side at most \(O_u(\sqrt D)\). No limit in \(u\) is taken.

Second, write \(f_D(\beta)=\log Z_D(\beta)\), \(A_{\rm tot}=\sum_p H_p\), \(P_D=-f_D'/\mathcal V\). The full positive cost obeys
\[
 {V_D(\infty)^2\over(1+s)^2}
          \le f_D''(\beta)=\operatorname{Var}_{D}(A_{\rm tot}).      \tag{P}
\]
To verify this define \(B_j\) to be the negative slab cost including the two spatial halves. Their sum is \(-A_{\rm tot}\). For any two distinct times, the covariance of the \(B_j\) is at least the contribution of the diagonal entries, namely \(\operatorname{Var}_{p}(k)/D^2\) for \(p_i=r_i^D/(1+s)\). Insert the two centered derivatives and expand in the transfer eigenbasis. All omitted terms are squares times nonnegative powers. The same lower bound holds at equal times by Cauchy–Schwarz at distinct times. Sum over all ordered pairs. Finally the vacuum–excitation pairs in \(\frac12\sum p_i p_j(k_i-k_j)^2\) give \(V_D(\infty)^2/(1+s)^2\). This derivation avoids a sign inference about second derivatives of individual levels.

Let \(I=[a_0,a_1]\) lie in the window, \(l=a_1-a_0>0\), and set
\[
 C_{u,\gamma}=\max_{u\le z\le\gamma u}{(1+e^{-z})^2 e^z\over z^2}.
\]
Then the following explicit squared root-mean-square rate suffices on \(I\) (the expression gives the square of the rate):
\[
 K_I^2={C_{u,\gamma}\mathcal V\over l}\,[P_D(a_0)-P_D(a_1)]
      \ \le\ {6 C_{u,\gamma}\mathcal V\over l}\,\mu(a_0).             \tag{Q}
\]
For the measurement in (10), take the unweighted inequality (5) on \(I\), bound the larger cutoff by the full sum, and bound the reciprocal denominator by its maximum. More explicitly one may replace \(C_{u,\gamma}\) by \((1+e^{-u})^2\max_{u\le z\le\gamma u}e^z/z^2\) for this use, with additive \(O_{u,\gamma}((1+l)D^{-a})\) on the *integral*, \(a>0\) fixed. Direct use of (P) needs no such replacement. This is a proved upper price, not a lower bound on the true speed.

There is a further saving in (Q) at either end of a high-coupling traversal. The mean version of (I),(II), by periodic integration by parts, gives for a common admissible \(R\)
\[
 \left|P_D(\beta)-{c_R\over\beta}\right|
 \le {C\over\beta} J^2(R^{-2}+\beta^{-1/2}),\qquad
 c_R={3\over2W}\sum_e\phi_i(e)(Ld)_{ee},\quad 0\le c_R\le 6.         \tag{Q1}
\]
The projection has diagonal between zero and one and there are four edge orientations. Taking the same \(R\) at both endpoints matters. For large \(a_0\) and a box admitting that traversal, (L) allows \(R\) the largest dyadic at most \(a_0^{1/4}\). We obtain
\[
 K_I^2\le C_{u,\gamma}\mathcal V\left[
           {6\over a_0 a_1}
          + {C(1+\log a_0)^2\over l\,a_0^{3/2}}\right].              \tag{Q2}
\]
Take the minimum with the pointwise bound squared, and with (Q). This improves the earlier \(D^4\) root cost to order \(D^2\) on fixed-length intervals, with the indicated coupling gains. On arbitrarily short traversals the second term has the displayed \(1/l\) loss. There is no inference of (10) at constant \(K\) from shrinking the interval. In particular \(\log\gamma\le l K_I\) on a complete traversal by (13) with the full sum. This gives only a vanishing guaranteed traversal width at the logarithmic tunings.


## 6. A stronger size exclusion by averaging winding loops

**PROVED — a Gaussian identity with all derivative orders.** The estimate (L) left open a crossing as far as order \(D^2\). One can exclude a larger part of the coupling axis. The useful cancellation is in *differences* of slice observables. Linearizing a long product one link at a time and adding absolute values loses this cancellation.

Let \(f\) be any real polynomial of the real ambient link coordinates on a slice. For a multi-index \(\alpha\), write \(\alpha!\) for the product of factorials. The following is a quadratic-form inequality of kernels, with \(B\) the unprojected transfer,
\[
 B(x,y)(f(x)-f(y))^2\ \preceq\
 B(x,y)\sum_{|\alpha|\ge1}
 {(\partial^\alpha f)(x)(\partial^\alpha f)(y)\over
                          \alpha!\,\beta^{|\alpha|}} .              \tag{R1}
\]
All sums terminate. To prove it, take a Gaussian \(p\) with covariance \(\beta I\) on all four real coordinates per link. Write \(\Delta\) for the ambient Laplacian and \(g=e^{\Delta/(2\beta)} f\) as a finite polynomial. Use the Gram kernel of the features
\[
           V(x)e^{ip\cdot x}\,[g(x+ip/\beta)-f(x)] ,
\]
where \(V\) is the spatial multiplier. In the product with the conjugate \(y\) feature, the oscillation changes the Gaussian mean to \(i\beta(x-y)\), supplying the temporal Gaussian factor. This shift follows by differentiating the Gaussian characteristic function on polynomials. The two polynomial arguments become \(y+ip/\beta,x-ip/\beta\). Averaging acts on the two arguments by
\(\exp((-\Delta_1-\Delta_2+2\nabla_1\cdot\nabla_2)/(2\beta))\),
again by the Gaussian generating function. The two Laplacians cancel those defining \(g\). The cross derivatives give the sum on the right, including order zero. The remaining three products after the two subtractions make the net zeroth order \(-(f(x)-f(y))^2\). Thus right minus left is exactly the Gram kernel. Restricting it to unit quaternions preserves this conclusion. For a multilinear path polynomial \(g=f\).

For gauge-invariant \(f\) we may test on the vacuum of \(B\), the same positive invariant \(\Omega\) as before. The left side divided by \(\lambda_0\) is twice the physical Dirichlet energy. The right side is bounded by
\[
 \int |\Omega(x)|^2\sum_{|\alpha|\ge1}
        {|\partial^\alpha f(x)|^2\over\alpha!\,\beta^{|\alpha|}}\,dx
\]
by the operator norm of \(B\). This has no lost spatial volume factor. In particular take the average of the real traces of \(n_0\) straight parallel spatial winding lines of length \(L_s\) with disjoint links. At order \(k\ge1\) different lines have disjoint nonzero derivatives. Each derivative of one line replaces \(k\) distinct links by unit quaternion basis elements, so all its moduli are at most one. There are \(\binom{L_s}{k}4^k\) possible multi-indices per line. Consequently the squared difference costs at most
\[
                    ((1+4/\beta)^{L_s}-1)/n_0 .                    \tag{R2}
\]
The mixed terms in the square of the average are accounted for by (R1). Independence between lines would be an unjustified shortcut.

**PROVED — retain the variance.** Arrange the lines on an \(r\times r\) square of transverse sites at a common third transverse coordinate (time), \(1\le r\le L_s\). Their mean is center odd. For any two lines displaced along a single transverse axis by \(j\) steps, the squared \(L^2(\Omega^2)\) distance of their real traces is at most \(2 L_s j\mu(\beta)\). Indeed in the argument for \(a_k\) in §4.1 replace \(X\) by the ordered transverse product of length \(j\), still of unit norm. At \(k=1\) use convexity in the other direction for the width-one rectangle, which costs at most \(j\mu\). This proves the bound at \(k=L_s\), including its seam. The two coordinates of a displacement may be taken in succession by the triangle inequality. Hence the average is within \(2\sqrt{2 L_s(r-1)\mu}\) of the corner trace in root mean square. The latter has norm at least \(1/2\). For any choice with positive denominator this gives
\[
 1-e^{-w/D}\ \le\ 1-r_1\ \le\
 { (1+4/\beta)^{L_s}-1\over
  2r^2(1/2-2\sqrt{2 L_s(r-1)\mu})^2},                              \tag{R3}
\]
where positivity is required *before* squaring the parenthesis. Equivalently this bounds the allowed \(\beta\) by optimizing \(r\). At \(\beta\ge L_s\), take \(r=\min\{L_s,1+\lfloor\beta/(192 L_s)\rfloor\}\), making the parenthesis at least \(1/4\). Since \(e^y-1\le y e^y\) for \(y\ge0\),
\[
 1-e^{-w/D}\le {32 e^4 L_s\over\beta}
              \max\{L_s^{-2},(192 L_s/\beta)^2\}.                  \tag{R4}
\]
The first alternative cannot pay \(1-e^{-u/D}\) for large \(D\) and \(\beta\ge L_s\). Thus every occupied coupling, including \(\beta_D(21)\) in the indicated window, satisfies \(\beta=O_u(D^{4/3})\), using \(1-e^{-u/D}\ge u/(D+u)\). Smaller couplings already obey that estimate. This excludes part of the tuning range using the actual periodic law. It gives no lower bound on the width of the crossing at the remaining couplings.


## 7. What a large response requires in the Wilson measure

**PROVED.** There is a size gain for the ordinary part of the response if "ordinary" is tested by the actual distribution of each plaquette sum in a vacuum slice. It leaves a specific exceptional event under the *periodic* law. The following estimates separate these two laws quantitatively.

Use a single orientation of faces and choose either perpendicular coordinate as transfer time, of length \(N=D\) or \(2D\). Put \(n_s=\mathcal V/N\), and let \(A\) be the sum of these \(n_s\) face costs on a slice. Let \(\nu\) be the squared normalized vacuum of this transfer and let \(\pi\) be the slice marginal of the actual torus. Write \(m_\nu=\nu A\), \(s_N\) for its normalized thermal excitation sum, \(g=1-r_1\) for this transfer, and \(b_0=1+\beta\). These symbols are local to §7. Then
\[
 s_N\le s,\qquad g\ge1-e^{-w/N}\ge u/(N+u),\qquad
 \pi={\nu+\sum_{i>0}r_i^N |i|^2\,dx\over 1+s_N}.                    \tag{S1}
\]
For \(N=2D\), use PLAN:425–428 with the short side \(D\) and long side \(2D\) and the other two sides fixed. The nonnegative difference of the logarithms of the normalized thermal sums gives the first inequality. The other two assertions are spectral. In particular these are estimates at the *same coupling*, without demanding coldness of a smaller box.

### 7.1 Concentration under the appropriate vacuum

**PROVED.** With an absolute \(C\), every dyadic integer \(1\le k\le\sqrt{n_s g}\) obeys
\[
        \|A-m_\nu\|_{L^{2k}(\nu)}
                  \le {C k\over b_0}\sqrt{n_s/g}.                   \tag{S2}
\]
I give the moment argument because concentration for the vacuum alone must not be transferred to the thermal state for free.

First assume \(\beta\ge1\). Extend every face cost to the polynomial \(\frac12\sum_{j=1}^4(P_j-Q_j)^2\), where \(P,Q\) are the two ordered products of two links going around the two paths to the opposite corner. On real unit quaternions this is exact. Off the spheres its gradient at a flat face vanishes. Use the holomorphic extension of this polynomial, without complex conjugations of the coordinates. For independent standard complex Gaussian coordinates \(\zeta\), with \(\mathbb E|\zeta_a|^2=1\), orthogonality of monomials gives
\[
 \mathbb E_\zeta|f(x+\zeta/\sqrt\beta)-f(x)|^2
        =\sum_{|\alpha|\ge1}{|\partial^\alpha f(x)|^2\over
                                       \alpha!\beta^{|\alpha|}} .
\]
This follows by the angular integrals and the radial factorial moments. Testing (R1) on the vacuum and using the gap of the *finite* normalized transfer gives, for gauge-invariant real polynomials,
\[
 2g\,\operatorname{Var}_\nu f
       \le\mathbb E_{\nu,\zeta}|f(x+\zeta/\sqrt\beta)-f(x)|^2 .     \tag{S3}
\]

At fixed \(x\) put \(\delta=A(x+\zeta/\sqrt\beta)-A(x)\). For \(1\le j\le n_s^{1/3}\),
\[
 \|\delta\|_{2j,\zeta}\le C\sqrt{j}\,
                 (\sqrt{A(x)/\beta}+\sqrt{n_s}/\beta).             \tag{S4}
\]
The linear term is Gaussian with squared coefficient norm at most \(C A/\beta\) by bounded incidence and the chosen extension. Color the faces in finitely many classes with disjoint links in each, by greedy coloring the bounded-degree overlap graph. On each color the remaining terms are independent, centered, and after multiplication by \(\beta\) have absolute moments of order \(l\ge2\) at most \((Cl^2)^l\), by the degree four bound and Gaussian moments. For precision, expand the \(2j\)-th moment of a real or imaginary sum. With \(r\le j\) distinct indices, each multiplicity \(l_i\ge2\), the contribution is at most
\[
 {n_s^r\over r!}(2j)!\prod_{i=1}^r{(C l_i^2)^{l_i}\over l_i!}.
\]
Use \(l!\ge(l/e)^l\) and \(l^l\le C^l(2j)^{l-2}\) for \(2\le l\le2j\). There are at most \(2^{2j}\) compositions per \(r\). Comparing with the factor \(n_s^j(2j)!/j!\), one loses at most a constant to power \(2j\) times \((j^3/n_s)^{j-r}\), since \(j!/r!\le j^{j-r}\). This proves (S4) by taking roots and summing colors. Here \(n_s^{1/3}\) is of order \(D\).

Write \(X=A-m_\nu\), \(M_k=\|X\|_{2k,\nu}\). By (K), \(m_\nu\le C n_s/\beta\). For \(k\le n_s^{1/3}\), apply (S4) inside the binomial expansion of \((X+\delta)^k-X^k\). Hölder in \(x\) bounds its joint square norm by
\[
 \sum_{j=1}^k {k\choose j} M_k^{k-j}(C\sqrt j\,T_k)^j,\qquad
 T_k=\sqrt{n_s}/\beta+\sqrt{M_k/\beta}.
\]
Here "square norm" means the \(L^2\) norm. If \(M_k\ge C' k T_k\) with a sufficiently large absolute \(C'\), the sum is at most \(C k T_k M_k^{k-1}\), by \(\binom kj\le(ek/j)^j\). Otherwise that threshold already bounds \(M_k\). For \(k\ge2\) dyadic, either \(M_k\le2M_{k/2}\), or \(\operatorname{Var}_\nu X^k\ge(1-2^{-2k})M_k^{2k}\). For \(k=1\) centering gives the latter directly. Thus (S3) gives the alternative
\[
 M_k\le2M_{k/2}\quad\text{or}\quad
 M_k\le {C\over\beta}\left(k\sqrt{n_s/g}+ k^2/g\right),
\]
with only the second alternative needed at 1. The second follows by absorbing the square root of \(M_k\). Induction proves (S2) for \(k\le\min(n_s^{1/3},\sqrt{n_s g})\).

For larger \(k\le\sqrt{n_s g}\) the same proof of (S4) adds \(Cj^2/\beta\) on its right, retaining the largest power of \(j^3/n_s\) in the counting argument. In the binomial estimate the ratio for that extra part is bounded by \(C k j/(\beta M_k)\) instead of \(C k T_k/(\sqrt j M_k)\). If \(M_k\) exceeds \(C' k^2/\beta\) as well as \(C' k T_k\), its total contribution is bounded by \(C k M_k^{k-1}/\beta\): the \(j\)-th relative term is at most \(C k/(\beta M_k)\) times \(j\,2^{-(j-1)}\) by enlarging \(C'\), absorbing the factor from separating the two summands. Otherwise the new threshold is already covered by the second alternative. This completes the large-\(k\) case.


For \(1/36\le\beta<1\), use \(b_0\) in place of \(\beta\) in (S4) and the moment estimates, with enlarged absolute constants. Every power through fourth degree in \(\beta^{-1/2}\) is bounded in this compact range.

**PROVED — applicability of (S2) on all large window boxes.** There is no such box at \(0\le\beta\le1/36\) for sufficiently large \(D\). Here is a short direct estimate, so (S2) needs no assumption on where the first hit lies. Changing a link sharing a face changes the log conditional weight at another link by a function of oscillation at most \(4\beta\) per common face. The variation distance is at most \(\beta\) per face by interpolating the exponent, using half the mean absolute centered increment and the range bound on its standard deviation. The sum of influences at a link is at most \(18\beta\le1/2\) by the six incident faces. Compare the tori of time \(D\) and \(2D\) in a common cut-open time interval about one face. Condition on the ends, keeping a common interior with all links based within distance \(D/2-2\) in time of the base of the chosen face. Every conditional law there is the same local rule with its own neighbors. Couple single-link updates at a uniformly chosen interior link maximally, leaving the others. A stationary coupling with the required marginals exists: start with the two conditional laws, keep the marginals stationary and take a weak limit of Cesàro averages on the finite product of compact spaces. The coupling kernel obtained by using the common density minimum and the product of the residuals divided by their mass is Feller, including where the residual mass tends to zero. In this coupling the disagreement probability at any interior link is bounded by the sum of neighbor disagreement probabilities times the influences. Iterate until the exterior could be reached, bounding all probabilities at the last step by one. One step changes the base time by at most one. The expected face costs therefore differ by at most \(8\,2^{-(D/2-4)}\) for large \(D\), uniformly in the end data, by the union bound. Time translation gives this for all faces. Integrating the derivative from zero bounds \(2\log Z_D-\log Z_{2D}\) on this *same space* by \(C\mathcal V 2^{-D/2}\). This dominates \(\log(1+s)\) by monotonicity of the normalized trace. Thus (S2) as used throughout the large-size window holds with absolute constants. The \(1/36\) exclusion is only to cover small couplings, not an improved strong endpoint.

### 7.2 The exceptional part, with its coefficient

**PROVED.** Let \(k\) be a common dyadic integer as in (S2) for the six choices of a perpendicular transfer. Put
\[
 T_a={e C k\over 1+\beta}\sqrt{n_{s,a}/g_a},\quad
 E_a=\{|A_a-m_{\nu_a}|>T_a\},\quad
 p_a={1\over 1+s_{N_a}}\sum_{i>0}r_{a,i}^{N_a}
                   \int_{E_a}|i_a(x)|^2 dx .
\]
Here \(a\) runs over the six orientations and all the states in this formula are those of the indicated *perpendicular* transfer. In particular \(p_a\le s/(1+s)\) by (S1), and \(\nu_a(E_a)\le e^{-2k}\) by Markov. The following bound holds at the actual coupling:
\[
 \frac{V_D(\infty)}{w\sqrt{s}}\le
 {1+s\over w\sqrt{s}}\sum_a N_a
 \left(T_a+ {C n_{s,a}\over 1+\beta}\sqrt{p_a}
                  +{C n_{s,a}\over 1+\beta}e^{-c n_{s,a}}\right).
                                                                         \tag{S5}
\]
To see the large-action cutoff in this formula, in a time direction belonging to a selected orientation decrease the coefficient on an arbitrary set of its faces from \(\beta\) to \(\beta/2\). Each affected link convolution is bounded as a form by \(2^{3/2}\) times the original, by monotonicity of the normalized multipliers in (K) and integrating \(\mu\) on that interval. A single step with \(j\) affected faces is therefore dominated in form by \(2^{3j/2}T\), with unchanged spatial multipliers and gauge projection. Apply eigenvalue comparison to each step's Schatten norm of order the time period and then Hölder to the trace. The ratio of the two partition functions for \(n_{s,a}\) marked faces is bounded by \(2^{3 n_{s,a}/2}\), even when they lie at different times. It is exactly \(\mathbb E\exp(\beta A_a/2)\). For \(\beta\ge1\), exponential Markov with this bound, integrating the tail of the square, pays the last term in (S5) above \(C n_{s,a}/(1+\beta)\) for a sufficiently large \(C\). Below \(\beta=1\) enlarge \(C\) so there is no tail. Also \(m_{\nu_a}\le C n_{s,a}/(1+\beta)\).

In the square norm on \(\pi_a\), the *entire vacuum part* therefore costs at most \(T_a/\sqrt{1+s_{N_a}}\) by (S2), and the excited part off \(E_a\) costs at most \(T_a\sqrt{s_{N_a}/(1+s_{N_a})}\). These combine in quadrature to \(T_a\). On \(E_a\) in the excited part use the cutoff just proved. Sum the resulting square norms over all slices of each orientation, with no independence assumption. Subtracting the true mean only decreases the norm. Equation (P) gives (S5). No assertion is made that the eigenvectors in these six expansions coincide.

For example take \(k\) the least dyadic integer at least \((1+\log D)^2\), which fits (S1) for large \(D\). Then the ordinary term costs \(O_{u,\gamma}(D^3(1+\log D)^2/(1+\beta))\). The exceptional term costs \(O_{u,\gamma}(D^4\sum_a \sqrt{p_a/s}/(1+\beta))\). The events are smaller than every inverse power in their respective vacua. **That statement does not bound their probabilities in the tilted excited measures.** For the first term alone one can instead take \(k=1\) at a much less selective threshold. This test distinguishes an extensive response carried by a second phase from changes within ordinary fluctuations. It still permits a critical response of order \(\sqrt D\) entirely within the ordinary term. These prices must be minimized with (J),(M),(Q) at their respective scopes. No conditional improvement from setting a \(p_a\) to zero has been included in the unconditional price.


## 8. Isolating the remaining slow fluctuations by actual link updates

**GUESSED — additional guide registered before the test.** Test a sufficient price for the full sum. Average the total time-slice score over a central time interval of length \(D/8\), scaled back to length \(D\), subtract the thermal mean, and call the result \(Y\). Let \(P\) average the parallel conditional resampling projections for the independent colors of links. For the comparison chain use the two colors of sites. For \(\cos\theta=2P-1\) test
\[
 q_n(P)=\left(\frac{\sin(n\theta/2)}{n\sin(\theta/2)}\right)^4,\qquad
 n=\lfloor D/16\rfloor .
\]
Try to falsify \((1+s)\|q_n(P)Y\|_2/(w\sqrt{s})\le1/\kappa\) on a calibrated two-state chain with actual speed one. A large value flags an overcharge on that chain, a small one gives no Wilson bound. Also flag any price below \(1-10^{-5}\), which would indicate a problem with the computation or proposed inequality. Use the zero-field Ising ring with transfer ratio \(r=\tanh J=e^{-m}\), \(m(\beta)=e^{-\beta}\), \(w=Dm=21\), \(b=16\), \(D=96,192,384\). Include all excited states. This is a guide to the loss in an upper estimator, not a test of whether this chain disproves R.


**CHECKED by me, guide only.** heat.py and heat.log, nice 10, one BLAS thread, reported peak RSS 44,908,544 B. I computed in the span of pair products modulo constants. Resampling one color replaces each affected spin by \(r(\sigma_{i-1}+\sigma_{i+1})/(1+r^2)\), with products on distinct updated sites conditionally independent. The centered inner product with \(Y\) follows from the bond variables being independent with mean \(r\) before conditioning their product to be one. A product on \(d\) distinct bonds then has mean \((r^d+r^{D-d})/(1+r^D)\). The square of the filter uses the Fourier coefficients from convolving eight uniform windows and the Chebyshev recurrence. The guide gave unfiltered prices 14150.85, 14990.95, 15418.03 and filtered prices 2786.51, 2671.01, 2642.30 in order. The price overcharges the known unit speed badly in these trials. There was no undercharge flag. In particular this test gives no reason to expect a sharp constant from the square norm on paths.

**PROVED — what the filter actually buys on Wilson.** Use eight colors of links given by direction and parity of the sum of base coordinates. On an even torus no two of a color occur on the same plaquette. Let \(P_c\) be expectation given all other colors, realized by independent single-link conditional updates. Then \(P=\sum_c P_c/8\) is a positive self-adjoint contraction on the finite-torus \(L^2\) space. Define \(Y\) as in the test, using the negative slab costs of §5, \(l=\lfloor D/8\rfloor\) consecutive steps and multiplier \(D/l\). The operator \(P\) increases time support by at most one layer on each side. Replacing an observable by \(P_c\) applied to it preserves all its transfer diagonals as normalized in (D), provided the enlarged support lies strictly in the marked interval. Indeed condition only on the updated links on which the observable depends. Their conditional laws at fixed interval ends are identical to the periodic ones. Integrating the remaining links proves the equality. The operations are gauge equivariant.

Write \(\sigma_Y\) for the spectral measure of \(1-P\) in the vector \(Y\), of mass \(\|Y\|_2^2\). The normalized relative diagonal of \(Y\) is \(k_i-k_0\). Thus (D) implies
\[
 \frac{V_D(\infty)^2}{(1+s)^2}
 \ \le\ \inf_{\deg p\le 2(n-1),\ p(0)=1}\int |p(z)|^2\,d\sigma_Y(z)
 \ \le\ \int\min\{1,(n^2z)^{-4}\}\,d\sigma_Y(z).                    \tag{T}
\]
Use real polynomials. For the second inequality take \(p(z)=q_n(1-z)\). The square of a normalized geometric sum in \(e^{i\theta}\) is a polynomial of degree \(n-1\) in \(\cos\theta\), and \(z=\sin^2(\theta/2)\). Use the triangle inequality and \(|\sin(n\theta/2)|\le1\). The support including margins fits by \(l+4(n-1)+2\le D/2\). No exponential mixing in the number of heatbath sweeps has been assumed.

A concrete sufficient condition for a constant is
\[
 \sigma_Y([0,z])\le C_H(1+D^4 z^2),\qquad 0\le z\le1 .               \tag{T1}
\]
This is a low-frequency estimate for the auxiliary conditional updates on the original *four-dimensional* law. The letter \(C_H\) here denotes a heatbath price, unrelated to PLAN's tail. Integrate the decreasing majorant in (T) against the cumulative bound, or integrate its negative derivative against the distribution function. The cost squared before \(1+s\) is at most \(C_H(1+2D^4/n^4)\). Thus the constant obtained from this sufficient estimate would be at most
\(\sqrt{C_{u,\gamma} C_H(1+2D^4/n^4)}\) with \(D/n\to16\). A much smaller value is possible from the polynomial infimum. A bound at a single frequency with no higher-band payment would not suffice.

**PROVED — first Wilson computation for (T).** In quaternion coordinates the conditional density of a link \(U\) is proportional to \(\exp(\beta U\cdot S)\), with \(S\) the sum of its six unit staples. This follows by collecting the six real plaquette traces, reversing orientation as necessary. For \(Y\) the coefficient \(S'\) is instead a weighted sum of the same staples, with weights in \([0,1]\) before the multiplier \(D/l\). The block projection gives exactly
\[
 \int z\,d\sigma_Y(z)=\tfrac18\sum_e
    \mathbb E\operatorname{Var}_e(Y)
       \le C\,{\mathcal V\over (1+\beta)^2}.                         \tag{T2}
\]
For the equality use that \(Y\) is additive in any one color conditional on the others. For the inequality one can subtract the deterministic face costs zero before taking the conditional second moment of the terms containing the selected link. Each face cost has second moment \(O((1+\beta)^{-2})\) by (A) and boundedness at small \(\beta\), and incidence and \(D/l\) are bounded. For a link whose full star is inside the interval one can evaluate the variance as \((D/l)^2 |S|^2[-\mu'(\beta |S|)]\). The positive frequency moment in (T2) controls the wrong end to give (T1). The law of \(S\) and correlations among updated stars still matter. The estimate (T) itself is valid even with persistent slow modes. No assumption about another run is needed.


## 9. Subtracting the leading local variance on the moving band

**PROVED.** At a growing coupling in the window one can remove the entire leading equipartition coefficient from (P), with a power error on that coefficient. More precisely, for a sufficiently large integer \(R\) with \(R\le D/8\), \(R\le\sqrt\beta\), put
\[
          \epsilon_R=R^{-1/2}+R/\sqrt\beta+R/D .
\]
Then
\[
 \boxed{\quad
 {V_D(\infty)^2\over(1+s)^2}
 \le f_D''(\beta)-{\mathcal V\over\beta^2}
                       \max\{0,9/2-C\epsilon_R\} .\quad}            \tag{U}
\]
Here \(\beta\) is not differentiated along a size change. The subtraction is from the unnormalized periodic curvature at that very coupling. It is independent of the heatbath hypothesis (T1).

*First, an exact subtraction.* Condition on the two antipodal spatial slices at \(0,D/2\). On each half use its conditional total cost, counting the spatial endpoints by halves. The conditional laws of the two interiors are independent. An inserted conditional cost on a half has exactly the same kernel as the original half-cost insertion. In particular, before centering, its diagonal for the negative cost is \(k_i/2\) times \(\lambda_i^{D/2}\), by the transfer product rule. Thus the variance of the conditional mean of the *total* cost is at least \(\operatorname{Var}_p k\). To see this, center both conditional half-costs at their common mean and pair the two opposite halves. The square expansion over the real transfer basis contains all the diagonal terms as squares and has no negative terms, since the half-kernel is symmetric. Each half's own variance dominates that covariance. Now use the vacuum–excitation pairs as in (P). This proves
\[
 {V_D(\infty)^2\over (1+s)^2}
 \le f_D''-\mathbb E\operatorname{Var}(A_{\rm tot}\mid x_0,x_{D/2}).
                                                                         \tag{U1}
\]
One can use the conditional variance itself if better control is available. We next give an explicit leading lower estimate.

*Second, a block divergence with computable second moment.* In each half pack disjoint cubes of \(R\) vertices on each axis, missing the two fixed slices. Using a rectangular grid leaves a fraction \(O(R/D)\) of the volume. On each cube use the elementary axial tree after (C), now without any averaging. Conditional on its tree links, left and right multiplication by their path products preserves independent Haar *reference* measure on the other links. Work in those coordinates, writing \(U_e\) for the framed links. Tree links are identically one. All the following vector fields leave the tree and exterior links fixed.

Take a scalar cutoff \(0\le\chi\le1\) equal to 1 except on a boundary collar of thickness \(O(\sqrt R)\), zero within two lattice steps of the boundary, with neighboring differences at most \(C/\sqrt R\), for instance by a linear ramp in distance. Vary every non-tree edge in the cube by \(\dot U_e=\chi_e(\Im U_e)U_e\) using the cutoff at the base. Denote the combined vector field over the cubes by \(X\), and put
\[
        B_X=\operatorname{div}X-\beta X A_{\rm tot},\qquad
        \operatorname{div}X=3\sum_{e\ {\rm off\ tree}}\chi_e\operatorname{Re}U_e .
\]
The formula follows by tracing \(\xi\mapsto\Im(\xi U_e)\) in the three imaginary directions. Its conditional mean after subtracting the action term is zero given the fixed slices, by integration by parts. The number of non-tree edges per cube is \(4(R-1)R^3-(R^4-1)=3R^4-4R^3+1\). The elementary axial estimate from (A) gives \(\|1-U_e\|_q\le C_q\sqrt{R/\beta}\), uniformly even on the edges near the collar. Therefore
\[
 \beta\,\mathbb E X A_{\rm tot}
     =\mathbb E\operatorname{div}X
     =\mathcal V(9+O(\epsilon_R)),\qquad
 |\mathbb E X\operatorname{div}X|\le C\mathcal V R/\beta .           \tag{U2}
\]
The second estimate follows also from \(X\operatorname{Re}U_e=-\chi_e|\Im U_e|^2\).

We need the *second* variation, not the squared first variation. The required bound is
\[
    \beta\,\mathbb E|X^2 A_{\rm tot}-2 X A_{\rm tot}|
                                    \le C\mathcal V\epsilon_R .       \tag{U3}
\]
Here are estimates including the collar. On a face in one cube write \(P\) for the ordered product, \(F=P-1\), \(a_p=\sum_{e\in p}|U_e-1|\), and \(h_p\) for the oscillation of the four cutoffs. Include tree edges with their geometric cutoff, since their variation is zero. With \(\chi_p\) any one of the four cutoffs one has pointwise
\[
 XF=\chi_p F+E_1,\qquad X^2 F=\chi_p^2 F+E_2,\qquad
 |E_1|+|E_2|\le C(a_p^2+h_p a_p).
\]
For a single link \((\Im U)U=(U-1)+O(|U-1|^2)\), and the derivative of this vector along itself has the same first-order expansion, by differentiating in the imaginary tangent coordinates at 1. These Taylor bounds hold on the entire sphere by compactness away from 1. Conjugation handles inverses. Expanding the product, cross terms contain at least two deviations, proving the estimates. Since \(H_p=|F|^2/2\),
\[
 |X^2 H_p-2 X H_p|
 \le C\left({\bf1}_{\rm collar}|F|^2
             + |F|(a_p^2+h_p a_p)+(a_p^2+h_p a_p)^2\right).
\]
The indicator includes every face with any cutoff different from one. By (A), \(\|F\|_q\le C_q/\sqrt\beta\) and \(\|a_p\|_q\le C_q\sqrt{R/\beta}\). After multiplication by \(\beta\), the terms without collar factors cost at most \(C(R/\sqrt\beta+R^2/\beta)\) per face beyond the displayed collar term. The extra mixed and square terms cost \(C(h_p\sqrt R+h_p^2R)\) using \(2uv\le u^2+v^2\) on the square. They are bounded on a fraction \(O(R^{-1/2})\) of the faces and vanish elsewhere. Any face crossing the boundary has zero variation, so this proves (U3).

Apply integration by parts a second time:
\[
 \mathbb E B_X^2=-\mathbb E X B_X
       =\beta\mathbb E X^2 A_{\rm tot}-\mathbb E X\operatorname{div} X
       \le \mathcal V(18+C\epsilon_R).
\]
The pairing of \(B_X\) with the total cost minus its conditional mean is \(-\mathbb E X A_{\rm tot}\). Cauchy–Schwarz and (U2) now bound the conditional variance in (U1) below by \(\mathcal V(9/2-C'\epsilon_R)/\beta^2\), using zero when the error is large. This proves (U). In particular the leading term is forced by three physical edges per site after a tree and three imaginary directions, not by six independent plaquettes.

**PROVED — integrated use.** The same estimates give \(P_D(\beta)=(9/2+O(\epsilon_R))/\beta\). Indeed \(\chi_p F\) in the first derivative paired with \(F\) gives \(2H_p\) away from the collar. The norm estimates just used bound the remaining cost by \(C\mathcal V\epsilon_R/\beta\), including missing faces by (K). Use (U2). For a sharper short-interval comparison use (Q1) with its common \(c_R\). In fact \(c_R=9/2+O(1/R)\): the trace of \(Ld\) has one gradient direction removed per vertex up to a constant and the boundary. For the **weighted** trace a justification is necessary, given next.

Compare with the torus on the same \((R+1)^4\) vertices. Closed one-cochains on the cube are gradients: integrate from a root and interchange adjacent coordinate steps by closedness, reversing backtracking steps. Equivalently compare the coordinate-ordered paths to neighboring vertices. On the torus take the projection onto the orthogonal complement of gradients, including the harmonic subspace. The zero extension of cube divergence-free flows by zero on the wrap edges is contained in the torus divergence-free space, with codimension the number of added edges because both graphs are connected. The difference of projections is positive with trace \(4(R+1)^3\). Hence weighting by the cutoff changes the comparison by at most this trace. The torus projection has constant diagonal \((3(R+1)^4+1)/(4(R+1)^4)\) by translations, rotations and rank. The four orientation weight sums equal \(W\), so the claimed \(c_R\) bound follows.

At large \(a_0\) on \(I\) as in §5 use (Q1) with a block of order \(a_0^{1/4}\), but (U) with a block of order \(\beta^{1/3}\) at each point. These choices fit by (R4), and \(R/D\le C_u\beta^{-1/6}\) there. After integrating (U), the sharper cost valid without a separate tail is
\[
 \begin{split}
 K_{I,U}^2
 &={C_{u,\gamma}\mathcal V\over l}
   \left(P_D(a_0)-P_D(a_1)-
       \int_I {\max(0,9/2-C\epsilon_{R(\beta)})\over\beta^2}\,d\beta\right)\\
 &\le C'_{u,\gamma}\mathcal V\left(
       {a_0^{-1/6}\over a_0 a_1}
      +{(1+\log a_0)^2\over l a_0^{3/2}}\right).                  \tag{U4}
 \end{split}
\]
Only the first of the two terms in (Q2) has improved. The endpoint uncertainty is still the larger cost for bounded \(l\) at high coupling. The case of a fast diagonal mode has survived the subtraction of this leading heat capacity. Simply assuming the total heat capacity was negligible would have missed even its proved lower term.


## 10. A finite set of long update times still at issue

**PROVED.** I narrowed (T) further because (T1) asks for a bound at every frequency and (T2) leaves the size dependence in the wrong direction. Here the procedure estimates a concrete function of the staples. No simulation of the original transfer is being assumed.

Put \(N_e=4\mathcal V\), \(\Lambda=1-P\) and \(Z=\Lambda Y\) (in this section \(Z\) denotes a centered random variable). For link \(e\), let \(S_e\) be the unweighted staple vector and \(S'_e\) the weighted vector from §8. Put \(m_e=(1-\mu(\beta |S_e|))S_e/|S_e|\) if \(S_e\ne0\) and zero otherwise. Explicitly
\[
 Z={D\over 8l}\sum_e (U_e-m_e)\cdot S'_e,\qquad
 J_t=\|P^t Z\|_2^2
    =\int z^2(1-z)^{2t}\,d\sigma_Y(z),\quad t=0,1,\ldots .          \tag{V}
\]
Indeed \(m_e\) is the exact conditional quaternion mean. The sign is positive for the negative slab costs. This isolates the part removed by one parallel update, before follow-up updates. Independence is used only within a color, conditional on its complement.

There is a finite, albeit very large, upper time in this calculation. On mean-zero functions
\[
 \Lambda\ \ge\ \delta I,\qquad
 \delta=[8 N_e^2\exp(\beta(72(2D)^3+24))]^{-1}.                   \tag{V1}
\]
To prove this bound, order the links by base time and then arbitrarily within each layer. Take two independent torus fields \(U,V\). Interpolate by replacing links successively from \(V\). Just before each replacement the law of the patched field has density at most \(\exp(4\beta B)\) relative to the Wilson law, \(B=18(2D)^3\). Indeed also form the complementary patch. The product weights are unchanged except on faces straddling the split, all based in the current, preceding, or wrap layer. On each of these the sum of two costs changes by at most four. Haar is invariant under the swaps, and the complementary patch is integrated out. Conditional on the current patch, the next new \(V\)-link has the law given the earlier \(V\)-links, a mixture of full one-link conditionals. Every such density relative to Haar lies between \(e^{-12\beta}\) and \(e^{12\beta}\), so comparison to the conditional at the patch costs at most \(e^{24\beta}\). Telescope the difference of the function between the two fields and apply Cauchy–Schwarz over the \(N_e\) differences. The half squared norm of one difference is now at most \(e^{\beta(4B+24)}\mathbb E\operatorname{Var}_e f\). Each conditional variance integral is bounded by the one for the full color. Summing gives (V1). No mixing rate on a growing lattice is inferred from this surface-exponential comparison.

Take \(m=\lfloor D/16\rfloor\), \(n=\lfloor D/32\rfloor\), \(z_*=(6\log D/m)^2<1/2\) at sufficiently large sizes. Use the polynomial from (T) with this smaller \(n\), times
\[
 C_m(z)=
 \frac{\mathsf T_m((1+z_*-2z)/(1-z_*))}
      {\mathsf T_m((1+z_*)/(1-z_*))},
\]
where \(\mathsf T_m\) is the Chebyshev polynomial of the first kind. Its value at zero is one, its absolute value is at most one up to \(z_*\), and at most \(2D^{-12}\) above \(z_*\) through 1. Indeed \(\operatorname{arcosh}((1+z_*)/(1-z_*))=2\operatorname{artanh}\sqrt{z_*}\ge2\sqrt{z_*}\). The total degree \(m+2(n-1)\) fits §8. Thus all frequencies above \(z_*\) together cost at most \(4D^{-24}\|Y\|_2^2=O(D^{-16})\) in the square, by bounded costs alone.

Put \(a_j=z_*2^{-j}\), taking precisely \(j\ge0\) with \(a_j\ge\delta\), and \(t_j=\lfloor1/a_j\rfloor\). On \((a_j/2,a_j]\), \(z^2(1-z)^{2t_j}\ge a_j^2/64\), since \((1-a)^{1/a}\ge1/4\) for \(0<a\le1/2\) by concavity of \(\log(1-a)\). Combining (V),(V1) and the filter proves
\[
 \boxed{\ \frac{V_D(\infty)^2}{(1+s)^2}
 \le O(D^{-16})+
 64\sum_{a_j\ge\delta}
    \min\{1,(2/(n^2a_j))^4\}\,a_j^{-2}\,J_{t_j} .\ }                 \tag{V2}
\]
In particular a sufficient scale on just this list of times is
\[
                    J_{t_j}\le C_F\mathcal V a_j^4 .                \tag{V3}
\]
This estimate is **GUESSED**, not proved. The sum of \(\min\{1,(2/(n^2a_j))^4\}a_j^2\) is at most \(32/(3 n^4)\), summing geometric series of ratio \(1/4\) on the two sides of \(2/n^2\). The resulting squared rate in (O) is bounded by
\[
      C_{u,\gamma}\,{2048\over3}\, C_F\,{\mathcal V\over n^4}+o(1).
\]
All factors, including \(D/n\to32\), have to be paid. One should use the sum itself if cancellations permit a better price. For an integrated test one can integrate the sum with the pointwise factor \((1+s)^2/(w^2s)\), including only indices present at that coupling. Its bound must be \(K^2 |I|+o(1)\) uniformly on the fast intervals. This statement uses the full moment directly. The measurement (5) need not be substituted.

**PROVED — the loss left by immediate estimates.** The first-moment bound (T2) gives \(J_t\le C\mathcal V/((1+\beta)^2(1+t))\) by maximizing \(z(1-z)^{2t}\). Also \(J_t\le C\|Y\|_2^2/(1+t)^2\). Here \(\|Y\|_2^2\le (D/l) f_D''\): by the distinct-time positive expansion in §5 every slab covariance is nonnegative, and the sum with the first index in the interval and second anywhere is \(l f_D''/D\). Thus integration buys a bound of order
\[
          {\mathcal V [P_D(a_0)-P_D(a_1)]\over(1+t)^2}
\]
on \(\int_I J_t\). At times of order \(D^2\), even the second estimate leaves two powers of update time unpaid compared with the desired \(t^{-4}\) bound, aside from coupling and interval factors. The comparison (V1) pays the extreme lower cutoff but gives no useful estimate around \(D^{-2}\). Equations (T)–(V2) are sufficient tests. I have no proof that they are strictly weaker than the old premises on the retained Wilson family.


### 10.1 Computing the evolution in (V) from the one-link law

**PROVED.** I went after the sign lost in taking absolute influences. The result is an exact product of local linear maps, with a signed leading operator and a controlled *one-step* error at the band coupling. It does not treat updates at successive times as independent.

Use left variation coordinates \(\delta U_e=\xi_e U_e\) and let \(D S_e\) be the derivative of the staple vector in those coordinates, a map from its neighboring imaginary vectors into \(\mathbb R^4\). In this section gradients of functions are in those same orthonormal coordinates. There exists a measurable linear map \(R_e(U):\mathbb R^4\to\mathbb R^3\) such that for every smooth real \(f\) and every fixed \(v\) in a one-link conditional,
\[
 \beta\,\operatorname{Cov}_e(v\cdot U_e,f)
       =\mathbb E_e\langle R_e v,\nabla_e f\rangle ,
 \qquad
 \left\|\,\left\|R_e-\tfrac16\mathcal I_{U_e}\right\|_{\rm op}\right\|_q
       \le C_q/\sqrt\beta,\qquad
 \mathcal I_u v=\Im(v\overline u),\quad\beta\ge1.                    \tag{W}
\]
The norm bound is under the true periodic law, for each fixed \(q\ge2\). The identity is exact at every positive coupling.

*Proof.* Write \(s_e=|S_e|\), \(\eta=S_e/s_e\), \(a=\beta s_e\) when \(s_e>0\). First take \(a\ge1\). For \(v\perp\eta\), rotate the staple direction by left multiplying by \(\exp(\tau v\bar\eta/s_e)\). Its derivative as a vector of length \(s_e\) is \(v\). The conditional link can be rotated by the same quaternion. Differentiating the two expressions for its expectation gives \(R_e v=v\bar\eta/s_e\). For \(v=\eta\) put \(t=U_e\cdot\eta\), with conditional density \(\rho(t)\) proportional to \(\sqrt{1-t^2}\,e^{at}\) and mean \(m\). Define
\[
 h(t)=\rho(t)^{-1}\int_t^1 (y-m)\rho(y)\,dy,\qquad
 R_e\eta=\beta h(t)\,\mathcal I_{U_e}\eta/(1-t^2).
\]
In these coordinates the remaining angular variable is uniform and independent of \(t\), and the derivative at fixed angle is the spherical gradient of \(t\) divided by \(1-t^2\). One integration by parts proves the identity, since \(h\rho\) vanishes at both ends. Values on the two null endpoints may be set to zero.

For \(t\le0\), \(0\le h\le 2(1+t)\) by the equivalent integral from \(-1\) to \(t\) and monotonicity of the density there. For \(t\ge0\),
\(h(t)\le C(1-t)/a\). If \(1-t\le1/a\) use \(1-m=\mu(a)\le3/(2a)\) in the upper integral and \(\rho(y)/\rho(t)\le e\) for \(y\ge t\). Otherwise use the lower integral, bounded above by
\[
 \int_0^\infty (1-t+z)\sqrt{1+z/(1-t)}\,e^{-az}\,dz
                    \le C(1-t)/a .
\]
In particular \(\|R_e\|\le C\beta\) globally in this case, and its longitudinal column at \(s_e\ge3,\ t\ge0\) costs only \(C\sqrt{1-t}\).

For \(a<1\), including a vanishing staple, the conditional density relative to Haar is bounded above and below by absolute constants. Use two independent conditional links \(u,w\). The covariance times \(\beta\) is half the expectation of \(\beta(v\cdot(u-w))(f(u)-f(w))\). Integrate the function difference along the shortest spherical geodesic from \(w\) to \(u\) at constant speed at most \(\pi\). Its position at each given fraction is Haar under two *Haar* endpoints by invariance, so the vector measure against the gradient is absolutely continuous with density of norm at most \(C\beta |v|\) relative to the conditional law. This defines \(R_e\) by its four columns. A jointly measurable version follows by disintegrating the Haar endpoint and path-fraction law given the position, inserting the two continuous densities and dividing by the conditional density at that position. No singular inverse staple is used.

To check the error in (W), the six incident unit staples differ from \(U_e\) by chords of individual faces. Hence by (A),
\[
 \|6-U_e\cdot S_e\|_q\le C_q/\beta,\qquad
 \|S_e-6 U_e\|_q\le C_q/\sqrt\beta .
\]
On \(U_e\cdot S_e\ge3\), the angular rotation formula has norm difference from \(\mathcal I_{U_e}/6\) bounded by \(C(|6-s_e|+|\eta-U_e|)\), and the remaining longitudinal contribution has the preceding square-root bound. On the complement use the global \(C\beta\) bound and Markov on \(6-U_e\cdot S_e\) with moment \(2q\). This proves (W). In particular,
\[
 Z\text{ in (V) gives }\quad
 J_t={D\over 8l\beta}\sum_e
  \mathbb E\langle R_e S'_e,\nabla_e(P^{2t} Z)\rangle.               \tag{W1}
\]
All functions being differentiated in (W1) are smooth by compact integration of positive densities, including the conditional mean at \(S_e=0\). Also \(\|R_e S'_e\|_q\le C_q/\sqrt\beta\) since \(\mathcal I_{U_e}\) kills the common parallel direction and the weights are bounded.


**PROVED — signed propagation.** Write \(Q_c\) for the coordinate projection on the links of color \(c\) in a vector field, distinct from the conditional expectation \(P_c\). Define
\[
 B_c F=(I-Q_c)F+\sum_{e\in c}(D S_e)^* R_e^* F_e .
\]
Then for the one-step operator \(\mathcal B F=\sum_c P_c(B_c F)/8\) acting componentwise in the fixed left coordinates,
\[
                  \nabla P^k f=\mathcal B^k\nabla f .                 \tag{W2}
\]
For one step the gradient in any updated variable vanishes. A derivative in a retained variable differentiates the integrand, giving the first term, and the normalized one-link densities, giving (W) in each updated link. Their staples involve only retained links. This proves the one-step identity, hence (W2). In particular the kernel to estimate in (W1) is completely specified without a transfer eigensolver or a conjectured continuum spectrum.

For a linear comparison at a field \(U\), define \(C_U\) on link vectors by
\((C_U\xi)_p=(\delta_\xi U_p)\overline{U_p}\).
Each row has four orthogonal signed blocks by quaternion conjugation. Each column occurs six times. In particular \(C_U^* C_U\) has diagonal \(6I\) and norm at most 24. The leading form of \(B_c\) is
\[
 B_c= I-\tfrac16 C_U^* C_U Q_c+\mathcal E_c,\qquad
 \left(\sum_e\|(\mathcal E_c F)_e\|_q^2\right)^{1/2}
 \le {C_q\over\sqrt\beta}
                   \left(\sum_e\|F_e\|_{2q}^2\right)^{1/2}.         \tag{W3}
\]
Here the choice of a common frame for each face is material but no small link angle in an absolute gauge is assumed. To see the formula, the left gradient of the full action at \(e\) is \(-\mathcal I_{U_e} S_e\). Its derivative in another link \(f\) is \(-\mathcal I_{U_e} D_f S_e\). The same mixed derivative taken from \(\frac12|1-U_p|^2\) is the off-diagonal block of \(C_U^*C_U\) plus the contraction of \(U_p-1\) with the mixed second derivative of \(U_p\). The latter has norm bounded by the chord times the product of the variation norms per incident face. Use (A) and (W), the uniformly bounded staple derivatives and Hölder. The contribution on the updated coordinates themselves is zero on both sides since the diagonal is \(6I\) and distinct links of that color never share a face. Bounded incidence gives (W3). The leading matrices *before* the conditional integrations average at a fixed field to
\(I-C_U^*C_U/48\), between \(I/2\) and \(I\).

**Failure of this calculation so far.** That last contraction is not a bound on \(\mathcal B^{2t}\). The \(P_c\)'s apply to different products at different fields. Even the error in (W3) changes the moment order. A triangle estimate using \(2t\) errors of order \(\beta^{-1/2}\) would already lose an unbounded factor at \(t\asymp D^2,\ \beta\asymp\log D\), even if all the surrounding factors had norm one. On near-gradient vectors the leading curl need not damp at all. Gauge invariance gives orthogonality of each actual gradient to infinitesimal gauge orbits, not a uniform Poincaré inequality for the products. The commutator contribution in (W3) comes from the actual noncommuting curvature. Its mean and its correlations with the propagated gradients have not been replaced by a perturbative sign. This is where the nonabelian part of the long-time estimate is unpaid.


## 11. Kernel and reproducibility record of this pass

**CHECKED by the Lean 4.36.0 kernel, finite scope only.** In ym4d-R-2585/ I adapted the staged W preflight (ym4d-plan-2583/run.zsh) in run.zsh. It uses the complete lsof process-name inventory, matched counts, presence of both the querying shell and lsof and no diagnostics, and memory_pressure before every job. All four reported 79% free and zero Lean or Lake processes, see preflight.log. I ran ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 with the indicated source on this machine. Each theorem is followed by its own axiom command. No native decision or admitted proof. R01, R03, R04 exited zero. R02 failed on a cast lemma name. Its output is retained in full below as a failure only. R03 replaced the failed rewrite with an equality from integer arithmetic. I verified the three successful source snapshots byte for byte, their exit codes, and the agreement of theorem names, axiom commands and log lines.

* Ward.lean, R01, SHA-256 d74a3cc83573a0a3d4aea864aee14bccb8b03c83dd9a9851195dbaf9db640f74. The quaternion norm and chord polynomials, skew cancellation, scalar averaging and dyadic recurrence, scalar product rules and centered second difference of §3, link count and trial coefficient, window arithmetic, power comparisons and a variance identity. The window test compares the degree-15 partial exponential sum times \(15!\) to \(5041\cdot15!\) at 9. The recurrence follows by multiplying the preceding partial sum by the next factorial and adding the last power. The positive exponential series then gives the required strict inequality.
* More.lean, R03, SHA-256 4594cf23d99cc053bc28aae98576f7fb27731bfc9ac3f01728a95037381ba50a. Seam telescoping from its difference hypothesis, order-zero cancellation in (R1), binomial recurrence, tube clearance, filter support, cube counts, second-variation polynomial and leading coefficient bound. R02.source is the failed version.
* Filter.lean, R04, SHA-256 82631be97c4539549f4c687af9c7da065d18c74136f8a777a7e3ea7e293c8e47. Degree clearance, geometric mass estimate on an integer grid, numerical factors, four-term square identity and exponents in §§8–10.

The identities proved with integers in scalar algebra are cleared polynomial computations. Their use over the reals is by the same polynomial expansions in the written proofs. No part of the kernel record certifies the analytic bounds on the Wilson law, a numerical guide, or a value of \(K\).

**Verbatim output, R01.**

~~~text
'R2585.chord' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585.quaternion_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585.skew' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585.pair_loss' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585.refine' depends on axioms: [propext, Quot.sound]
'R2585.edge_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585.face_center' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585.move_again' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585.oriented_cross' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585.geometry' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585.window' does not depend on any axioms
'R2585.scale' depends on axioms: [propext]
'R2585.variance' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**Verbatim output, R02.**

~~~text
More.lean:12:8: error(lean.unknownIdentifier): Unknown constant `Nat.cast_succ`
'R2585More.seam' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'R2585More.wick_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.multin' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.tube' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.filter_length' depends on axioms: [propext, Quot.sound]
'R2585More.free_edges' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.wrap_rank' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.leading' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.second' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.interval_id' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**Verbatim output, R03.**

~~~text
'R2585More.seam' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.wick_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.multin' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.tube' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.filter_length' depends on axioms: [propext, Quot.sound]
'R2585More.free_edges' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.wrap_rank' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.leading' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.second' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585More.interval_id' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**Verbatim output, R04.**

~~~text
'R2585Filter.room' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Filter.mass' depends on axioms: [propext, Quot.sound]
'R2585Filter.factors' does not depend on any axioms
'R2585Filter.curl' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Filter.tail' depends on axioms: [propext]
~~~

## 12. Scope, surviving cases and price so far

**PROVED as deductions, awaiting review.** All the pointwise results above apply at \(\beta_D(21)\) for \(u=18,\gamma=3/2\), at *every* other hit in the same window, and for every fixed \(b>0\) at sufficiently large dyadic sizes. The unrestricted results also apply without any logarithmic cutoff. In general use \(1<\gamma<2,\ (2-\gamma)u\ge\log5041\). This ensures the smallness hypotheses of Theorem S and the required restart (gap-crux-restate.md:192–203, check 0:84). The coupled estimates have no other requirement on \(u\) except positivity and fixedness. The choice 21 as a named interior tuning is specific to the example window.

The pointwise price can be taken to be the minimum of the following applicable estimates. There is no assertion that this infimum is the physical optimum.

* For the restricted question alone take the explicit one-step price in §4.2 or (M). The same intersection of intervals described there covers each sign separately. This price by itself does not pay the omitted sum.
* For the whole sum take (J) optimized over admissible blocks and (N1), (P) with (U1) or (U), (S5) including the full exceptional charge, and (T) or (V2) with the actual integrals. Their normalizations are those in their displays, in particular multiply the root of (V2) by \((1+s)/(w\sqrt{s})\). They need no additional positive tail price. At small bounded \(\beta\) one also has (26) and the following elementary fallback for the whole sum on the window. By (P) and the range \(0\le A_{\rm tot}\le12\mathcal V\), the price is at most \(6\mathcal V(1+s)/(w\sqrt s)\).
* Uniformly at growing \(\beta\) the explicit order after (J) is \(O_{u,\gamma}(D^4 (1+\log\beta)^2/\beta^{3/2})\) for the whole sum, since (R4) assures that the block fits. For an interval take also (Q),(Q2),(U4), and the integrated (V2). On a strip with \(\beta\asymp\log D\) the proved orders from (J),(U4) are respectively
\[
 O_{u,\gamma}\!\left({D^4(1+\log\log D)^2\over(\log D)^{3/2}}\right),
 \qquad
 O_{u,\gamma}\!\left(D^2\left[(\log D)^{-13/12}
             +{1+\log\log D\over\sqrt l(\log D)^{3/4}}\right]\right)
\]
with constants also depending on the strip slopes. There is no claimed lower logarithmic bound on a first-hit coupling. Equations (L),(R4) only bound it from above, and §7 only rules out a small fixed initial interval.

For (O) a full-sum rate would have to be strictly below
\[
                  {q(1+\alpha)\log\gamma\over\kappa\log2}.
\]
For example, with the example window use \(\log(3/2)\) in the numerator. Here \(q=1\) for all sizes. With a paid positive omitted fraction one must subtract \(K_{\rm tail}\) from this allowance for the restricted speed. For a density \(q>0\) on (27), the valid indices must be common to both payments, \(g_j\) counts only earlier usable indices, and the strip must be \([g_j\ell,(g_j+1)\ell]\) with \((K+K_{\rm tail})\ell<\log\gamma\) and \(\kappa\log2/(q'\ell)<1+\alpha\) for some \(q'<q\). Start with the first credited step covered from zero or with an actual proved shifted entry, as at PLAN:627–646. One cannot drop a difficult coupling by skipping a size since that does not advance \(g_j\). The bounds here apply on intersections with all those strips, but no constant price on such a sequence has been obtained. In particular the upper estimates still grow for every fixed candidate slope. This fails to establish any overlap for any fixed finite \(\alpha\). It neither proves that the actual price diverges nor uses an X or H result.

**ARGUED with the following exact diagnostics.**

1. For the coexistence example PLAN:667, with the blank top and one occupied level \(z^{(2D)^3}\) on the low side, the rate is \(\mathcal V/(\beta w)\). The temporal-only estimate of (K) relies on the Wilson multipliers, absent there. More fundamentally the exceptional probability in (S5) cannot be inferred from a vacuum bound. An ordered phase with a different action density can have small fixed thermal mass and negligible vacuum mass. Conditional updates of the hard-constraint model preserve the phase. In that limiting model (V1) fails, and the missing atom at zero has to be added to (V2). In a strictly positive rounded coexistence family with the same fast retained crossing and a finite comparison as in (V1), the uniform small right side in (V2), in particular (V3), must fail. The upper volume orders in this pass allow that at a bounded coupling.
2. A freely radiating comparison with no cold start already misses the rank-one entrance in PLAN:452. There is no applicable doubling induction. A gapless limit approached only at infinite bare coupling need not violate a finite rate without the strict overlap and the stated conversion inputs.
3. For a finite closing with \(m=(\beta_c-\beta)^2\) and \(Dm=w\), a single mode gives \(2\sqrt{D/w}\) as in PLAN:258–262. More generally a nonvanishing fraction of \(s\) at a comparable retained \(x\) with this logarithmic derivative costs at least that order up to a constant. It defeats the fast integral test on its own full traversal as well. The first size step still needed even for the ordinary part is the long-time sum in (V2), or a comparably sharp direct compression. Neither (S2) nor the leading local subtraction in (U) excludes that mode. The defining real dimension, charge projections and curvature terms change for compact U(1). If a finite-coupling Coulomb regime admits no cold box after a cold start, a full-spectrum bound from (V3) throughout that route would contradict (13)–(14). A retained closing is one place it must fail, a failure restricted to the omitted states is another. There is no assumption here about the actual transition order.
4. The marked model PLAN:653–665 puts its weight at \(x=w+(2D)^3\log2\), eventually above every tested logarithmic cutoff. The restricted price is zero while the omitted positive motion costs \(\mathcal V/(\beta w)\). The logical failure in using restricted R is at the omitted term in (13). The full estimates in this pass retain it. In that hard-constraint example the ergodic comparison (V1) is again unavailable. A hidden spectator is not a counterexample to restricted R.
5. **CITED, checked exclusion.** K2-TWIN at gap-middle-solve-fable.md:118–120,134–139 and gap-middle-solve-fable-check-astra62.md:30–52 excludes the fixed-budget virial transport over an interval reaching its transition at the stated scope. In the present calculation the Gaussian chord factorization, the Bessel multiplier comparison and the conditional law in (W) each require more than positivity or the choice of gauge group. They cannot just be applied to those weights. I do not import an extension of that exclusion to R, and have not proved a line rejecting a method or a theory.

**ARGUED — surviving case for the same job.** Take the hypothesis of one ordinary slow scalar component with \(x\) comparable to \(w\), a fixed positive share of \(s\), and relative motion of order \(\sqrt D\) on a width of order \(D^{-1/2}\). It can be placed in a bounded coupling range outside the strong exclusion as a diagnostic, or tested locally on the moving strips. This specifies a required response, not a construction in the Wilson law. The width and individual motion fit (M),(J),(Q),(U4), even on the logarithmic strips. Its motion is below even the ordinary part of (S5), so removing the exceptional probabilities entirely would still leave the case. The center-loop bound permits these tunings. By (V2), on such a component the weighted sum of the \(J_{t_j}\) must be at least of order \(D\) up to the fixed window factors. The actual bounds following (V3) permit that sum. The signed local calculation (W)–(W3) has not paid it. Neither the guide nor any of these upper estimates demonstrates such a component in the Wilson law.

**CITED — status.** PLAN:237 calls for the one reserved continuation here. This is an open author calculation, not a finished result for C. No K1, method exhaustion, strict weakening, endpoint change or gap follows. No construction replay or alteration of the record. Work is local to plan-2583-R.md and ym4d-R-2585/. No account, spending, message to a third party, commit, push or external publication.


CHECKPOINT: The first author pass proves the full-period and block estimates (A)–(J), an actual first hit and the upper tuning range (R4), the concentration split (S5), leading variance subtraction (U), and the finite update test (V2) with the one-step law (W)–(W3). No size-independent K or Wilson counterexample. The first unpaid size estimate on this route is the accumulated low-frequency contribution in (V2) at the moving coupling. Continue on the signed conditional propagation and the ordinary fast scalar case in ym4d-R-2585/checkpoint.md under PLAN:237.

## 13. Reserved continuation of R · starting inequality and test

**CITED.** FINISHED-SESSIONS is 1. This continues the calculation above (through line 880, SHA-256 736e01b1…83a27cbc, identical to partial-1.md). PLAN:232–242 and check 0:30–104,348–375 govern this return. The first handoff remains above as a dated stage of the argument. This is the same estimation problem at the same tunings. There has been no independent check of this return.

**PROVED in the preceding calculation, subject to review.** Write \(L=1-P\) in the update calculation. The most selective unconditional bound from that calculation, before estimating any propagated gradients, is
\[
 \frac{V_D(h)^2}{w^2 s}\le \frac{(1+s)^2}{w^2s}
 \inf_{p(0)=1}\|p(L)Y\|_2^2
 \le \frac{(1+s)^2}{w^2s}\left(4D^{-24}\|Y\|_2^2+
 64\sum_{a_j\ge\delta}\frac{\min(1,(2/(n^2a_j))^4)}{a_j^2}
                       \langle Z,P^{2t_j}Z\rangle\right).
\]
Use the support degrees of (T), and \(l,m,n,z_*,a_j,t_j,\delta\) of §§8,10, in particular \(n=\lfloor D/32\rfloor\) on the right. The high-frequency cost inside the parentheses is \(O(D^{-16})\). This works also for \(h=\infty\). Use the minimum with §12, including the \(1/|I|\) endpoint loss of (U4) after averaging. If one level supplies fraction \(\eta>0\) of \(s\) and \(|k_i-k_0|\ge c\sqrt D\), the left side is at least \(\eta c^2 D/w^2\). It requires at least \(\eta c^2 Ds/(1+s)^2\) inside the parentheses. On a width comparable to \(D^{-1/2}\) the integral of the normalized square is at least of order \(\sqrt D\) if the hypotheses persist. This would beat the additive error too. These are implications, with no claim that such a Wilson level exists.

**GUESSED — test fixed before the new calculation.** Test the use of the free curl dissipation
\(48\langle\nabla f,(1-\mathcal B)\nabla f\rangle\ge
\mathbb E|C_U\nabla f|^2\)
on scalar gauge invariants, and its version allowing a fixed positive fraction on the right. Include the conditional projections of (W2). First use a small exact comparison in the linear Gaussian law with one updated coordinate per color, allowing the soft eigenvalue to go to zero. Check also the cost in (V3) of a quadratic insertion with a nonvanishing coefficient on this soft coordinate. A negative difference refutes that dissipation comparison on its test law. An unbounded ratio to the proposed fourth-power estimate refutes its deduction from just that comparison in the test law. Success gives no Wilson upper bound. Then calculate with the actual Wilson conditional covariances and test the fast scalar by a direct occupied-state estimate as well. Only a counterexample meeting the Wilson quantifiers could disprove R.

### 13.1 Small test

**PROVED on the comparison law only.** Let the two real variables have Gaussian precision
\(H=6\left(\begin{smallmatrix}1&-r\\-r&1\end{smallmatrix}\right)\),
\(0<r<1\). Use \(C^*C=H\) and average the two conditional updates, so the coefficient corresponding to 48 is 12. Write \(v=1/(6(1-r^2))\). Each coordinate has variance \(v\), covariance \(rv\) with the other, conditional variance \(1/6\) and conditional mean \(r\) times the other. For \(G=x^2+y^2-2v\),
\[
 LG=zG,\qquad z=(1-r^2)/2,\qquad
 12\langle\nabla G,\nabla LG\rangle
   =12z\,8v=\mathbb E|C\nabla G|^2 .
\]
In particular on this mode the full coefficient works. Meanwhile
\(\mathbb E G^2=4v^2(1+r^2)\), by taking the two fourth moments and the mixed moment from the Gaussian generating function. For \(t=\lfloor 1/z\rfloor\), its contribution as the insertion itself to \(\|P^t L G\|_2^2\) is at least \(4 v^2 z^2/16\), bounded below by a positive constant. For an insertion scaled by \(D^{-3/2}\) this becomes at least \(cD^{-3}\). At \(z=D^{-2}\) even this latter cost exceeds \(C D^4 z^4\) for every fixed \(C\) eventually. It gives precisely a squared overcharge of order \(D\) after division by \(z^2\). By contrast the centered energy \(A=3(G-2r(xy-rv))\) has \(\langle A,G\rangle=2v\), since \(\operatorname{Cov}(xy,G)=4rv^2\). Its squared projection is only \(1/(1+r^2)\). This contributes order \(z^2\) to the force norm squared. It fits that scale at \(z=D^{-2}\) but would fail a fourth-power bound at \(z=o(D^{-2})\) with the same volume allowance. In the Wilson test one has to explain both the size of the insertion coefficient and the part below the nominal diffusive scale. These computations distinguish costs in one direction. They provide no Wilson realization of the soft mode.

## 14. What survives the conditional integrations


**PROVED — exact quadratic form.** Inner products on vector fields include the torus expectation and the edge and color sums. Write \(G=\nabla f\), \(H=C_U^* C_U\) in this section, and
\[
 D_c=(1-P_c)(1-Q_c)G,\qquad
 d_e^c(f)=\beta P_c[(U_e-m_e)f],\qquad
 B_c(f)=\sum_{e\in c}(D S_e)^* d_e^c(f).
\]
Here \(B_c(f)\) is the covariance part only, with no coordinate retention term. In particular \(d_e^c=P_c[R_e^*G_e]\) by (W), **inside** the projection. It is a four-vector. Put
\[
 E_c(f)=B_c(f)+\tfrac16 P_c(1-Q_c)H Q_cG,\qquad
 W_c=(1-P_c)(1-Q_c)H Q_cG .
\]
Then
\[
\begin{split}
 48\langle G,\nabla L f\rangle
 &=\|C_U G\|^2+
 \sum_c\left(6\|D_c-W_c/12\|^2-\|W_c\|^2/24\right)\\
 &\hspace{8mm}-6\sum_c\langle P_c(1-Q_c)G,E_c(f)\rangle .           \tag{X1}
\end{split}
\]
In fact differentiation of each normalized conditional gives
\(8\nabla L f=G+\sum_c(D_c-B_c(f))\).
On pairing, the \(D_c\) term contributes its square. Use \(Q_c H Q_c=6 Q_c\), sum the unprojected \(H Q_c\)'s to \(H\), and subtract exactly \(\sum_c\langle D_c,W_c\rangle\). This gives (X1). Dropping either negative term would need a proof. In particular it is the fluctuation of the *product*, not the fluctuation of the staples alone, in \(W_c\).

**PROVED — size of two errors and a regularity estimate that does not iterate (W3).** With \(\rho_e\) the sum of the six incident chords and \(b_0=1+\beta\), for \(\beta\ge1\)
\[
\begin{split}
 \sum_c\|E_c(f)\|^2
   &\le C\sum_e\mathbb E[(\rho_e^2+\beta^2 {\bf1}_{\{U_e\cdot S_e<3\}})|G_e|^2],\\
 \sum_c\|W_c\|^2
   &\le C\sum_c\|(1-P_c)Q_c G\|^2+C\sum_e\mathbb E[\rho_e^2 |G_e|^2].
                                                                    \tag{X2}
\end{split}
\]
Indeed on the good set the pointwise argument for (W) bounds the error of \(R_e\) by \(C\rho_e\), including its longitudinal column. On the complementary set use \(C\beta\). The mixed face error in (W3) is at most \(C\rho_e\) per column block. Use the contraction of \(P_c\) only after multiplication, with bounded row and column counts. For the second line replace \(U_e\) in the blocks of \(H Q_c\) by \(\eta_e=S_e/|S_e|\), choosing any unit vector when zero. These blocks then depend only on retained links. Indeed the relevant faces contain no other updated link. The difference is bounded by \(C\rho_e\) because \(|\eta_e-U_e|\le 2|S_e/6-U_e|\) and each block is smooth with bounded derivatives. Take the projection complement after this split. Neither estimate assumes that propagated gradients avoid the exceptional configurations.

Here is a bound on the whole propagated gradient from just the scalar spectrum. For smooth \(f\),
\[
 \sum_c\|B_c(f)\|^2\le C\beta^2\langle f,L f\rangle,\qquad
 \nabla P f=\mathcal A\nabla f+\tfrac18\sum_c B_c(f),
 \quad
 0\le\mathcal A=\tfrac18\sum_c P_c(1-Q_c)\le\tfrac78 .
\]
In the conditional product, the centered linear functions of distinct updated links are orthogonal. Pairing the vector of all conditional covariances with any vector of coefficients and applying conditional Cauchy–Schwarz costs at most \(\sqrt{\operatorname{Var}_c f}\) times the coefficient norm, since each link has unit length. Use bounded incidence of \(D S_e\), then sum. The operator estimate follows from the commuting projections in each term and \(\sum_c Q_c=1\). Thus if \(f\) has \(L\)-spectrum in \([0,a]\), \(a<1/8\),
\[
                 \|\nabla f\|
           \le {C\beta\over 1/8-a}\sqrt{\langle f,L f\rangle}.        \tag{X3}
\]
To justify regularity even for spectral projections, put \(f_j=P^{-j} f\) on this spectral subspace. The recurrence gives a convergent series for the candidate gradient with terms \(\mathcal A^{j-1}\sum B_c(f_j)/8\), \(j\ge1\), since \(\langle f_j,L f_j\rangle^{1/2}\le (1-a)^{-j}\langle f,Lf\rangle^{1/2}\). To verify it, pair against a smooth test field supported on one edge component. The remainder after \(k\) substitutions is \(\nabla f_k\) paired distributionally with \(\mathcal A^k\) of that field. The undifferentiated test decays by \((7/8)^k\) in supremum. Its first derivatives are at most a fixed finite-box constant times \((1+k)(7/8)^k\), by differentiating the conditional kernels, since the retained derivative has the same bound \(7/8\) per step and the differentiated density costs a finite constant times the preceding supremum. Integration by parts with the smooth positive Wilson density makes that remainder tend to zero. The recurrence holds distributionally by approximation in scalar \(L^2\), using the same derivative formula on smooth tests. This proves (X3). In particular the estimate applies to the low bands of (V), regardless of their multiplicity. It does not assume a finite-dimensional heatbath eigenspace.

Direct substitution of (X3) into the dual form of (W1), using \(\|R_e S'_e\|_2\le C/\sqrt\beta\), gives
\(\|{\bf1}_{[0,a]}(L) Z\|_2^2\le C\mathcal V a/\beta\) at \(a\le1/16,\ \beta\ge1\). This alone is worse in coupling than (T2). The benefit of (X3) is that the derivative exists with a uniform bound at all the required times. It gives no extra powers of \(a\). The last term in (X1) is a genuine conditional covariance, and (X2) gives no small multiple of the curl on very soft fields.


### 14.1 A sign test in the original Wilson law

**PROVED — the proposed sharp dissipation fails, including on gauge invariants.** Here is an analytic trial on the very same tori. Denote by \(A=A_{\rm tot}\) the cost, \(g=\nabla A\), and use
\[
            f=A-\frac{\epsilon}{2}|g|^2,\qquad
            \epsilon=1/4096,\qquad K_1=I-\epsilon H .
\]
The pointwise square sums all links. This is a scalar, invariant under all vertex gauges, translations and lattice rotations that preserve the periods. With \(N=3N_e\) the number of gradient components,
\[
 \frac{\beta}{N}\big(48\langle\nabla f,\nabla L f\rangle
                  -\|C_U\nabla f\|^2\big)
        \ \le\ -20\epsilon+O(\beta^{-1/2}) .                        \tag{X4}
\]
The error is uniform for all sufficiently large even sides. Thus at **any** sequence of growing band couplings the sharp comparison fails for all sufficiently large members. This quantifier does not presume that the first hits grow. The trial need not belong to the low spectral subspace. It does not disprove a fixed smaller coefficient there, or (V3), or R.

*Local expansion with the projections.* Errors below are per component in any fixed finite \(L^q\), with constants independent of volume. Entries of fixed products of the incidence matrices involve bounded neighborhoods. We have \(g_e=-\mathcal I_{U_e} S_e=O_q(\beta^{-1/2})\), and its left derivative is \(H+O_q(\beta^{-1/2})\) on every incident block. This includes the same-link derivative by differentiating \(|U_p-1|^2/2\). The derivative of the moving left frame multiplies a chord. Thus \(\nabla f=K_1 g+O_q(\beta^{-1})\). Formula (W3) on this gradient costs \(O_q(\beta^{-1})\) per component. Set \(M_c=I-H Q_c/6\). It remains to take \(P_c[M_c K_1 g]\).

Resample color \(c\) to \(U'\). In each updated link use left displacement \(\Im(U'_e\overline U_e)\), sufficient in Taylor's formula up to a bounded multiple of the squared chord. The chord is \(O_q(\beta^{-1/2})\) by (A) applied to a common staple before and after the update. Its conditional mean *displacement* is \(\mathcal I_{U_e}m_e=-g_e/6+O_q(\beta^{-3/2})\), by (K) on \(|S_e|\ge3\), \(6-|S_e|\le\sum_{p\ni e}H_p\), and high moments on the complement. Therefore
\[
 P_c[M_c K_1 g]=M_c K_1 M_c g+O_q(\beta^{-1}).
\]
Indeed replacing the two matrix factors by their initial values multiplies a first-order difference by \(g(U')\). The derivative of \(g\) costs the additional chord error just proved. This derivation conditions the product and accounts for both occurrences of \(M_c\). Write \(\mathcal D B=\sum_c Q_c B Q_c\). Expanding gives
\[
        48\nabla L f=(2H K_1-H\mathcal D(K_1 H)/6)\,g
                        +O_q(\beta^{-1}) .
\]
The middle multiplication inside \(\mathcal D\) is important.

For any of the bounded-range matrix products \(R\) here,
\[
 \beta\,\mathbb E[g^{\mathsf T}R g]
        =\mathbb E\operatorname{Tr}(R H)+O(N/\sqrt\beta).
\]
Apply Haar integration by parts to the left \(g\) against \(R g\). Differentiating \(R\) costs \(O(\beta^{-1/2})\) per component because its differentiated entries are bounded, and the derivative of \(g\) gives the preceding formula. In a trace we can now replace \(H\) by \(H_0=d^*d\) for the ordinary lattice curl, tensored with the three colors, at cost \(O(N/\sqrt\beta)\). For each based trace term choose a frozen axial gauge in a cube of fixed radius containing that term. The matrix transforms on both sides by the orthogonal adjoint at the corresponding edge bases, which cancels inside the term. Each link in this gauge is within \(O_q(\beta^{-1/2})\) of identity by (A), and there are boundedly many terms per base. No convergence of the gauge potentials on the whole torus was used.

*Trace calculation.* In the rest of this proof \(H=H_0\), \(B=H-\epsilon H^2\), \({\rm tr}=\operatorname{Tr}/N\). The leading difference on the left of (X4) is
\[
 \begin{split}
 {\rm tr}(B^2)-\tfrac16{\rm tr}\big[\mathcal D B\,\mathcal D(HB)\big]
 &=\epsilon\left(-{\rm tr}(H^3)+{\rm tr}[(\mathcal D H^2)^2]/6\right)\\
 &\quad+\epsilon^2\left({\rm tr}(H^4)-
           {\rm tr}[(\mathcal D H^2)(\mathcal D H^3)]/6\right),
 \end{split}
\]
using \(\mathcal D H=6I\). The quadratic coefficient is at most \(24^2{\rm tr}(H^2)\) by positivity of both compressed powers and \(\|H\|\le24\).

For completeness, let \(M\) sum the eight unit shifts and \(M_i\) the six excluding axis \(i\). The symbol of curl squared is \(p^2 I-vv^*\), with \(v\) the vector of forward differences and \(p^2=|v|^2=8-M\) in symbol notation. Hence the normalized second and third traces are \(3/4\) times the constant terms of \((8-M)^2,(8-M)^3\), giving 54 and 528. Only the eight return paths at length two enter the positive powers of \(M\) through three. Also \(H^2=(8-M)H\), \(H_{ii}=6-M_i\). Pinching to direction and parity retains exactly \(48+M M_i\). The diagonal is 54, the row sum 96 and every off-diagonal entry at most two by the two possible orders of steps. Periods here exceed any path lengths used. Thus
\[
 {\rm tr}[(\mathcal D H^2)^2]\le54^2+2(96-54)=3000 .
\]
The linear coefficient is at most \(-28\), and \(24^2\cdot54/4096<8\), proving (X4). The same calculation at \(\epsilon=0\) would give zero deficit. Testing just the action would miss the sign. The order-one discrepancy in the leading coefficient already arises in the linear conditional projection, before the chiral curvature error. This is a failure of one estimate tested in this return, pending C. It does not give a verdict on heatbath estimates with losses.


## 15. Directly removing the three-field term

**PROVED — improved price.** I next went after the coefficient of the soft fluctuation, without a contraction assumption. Put \(t=\beta^{1/32}\) in §§15–16 only, \(J=1+\log\beta\). At all sufficiently large couplings with \(4t^9+8\le D\), the following bound holds for the *whole* spectrum:
\[
 \boxed{\displaystyle
  \frac{V_D(\infty)}{w\sqrt s}
       \le \frac{C(1+s)}{w\sqrt s}\,
                  \frac{\mathcal V J^8}{\beta^{49/32}} .}           \tag{Y1}
\]
The constant is absolute and existential. Also
\[
         |P_D(\beta)-9/(2\beta)|\le C J^8/\beta^{49/32}.            \tag{Y2}
\]
The size requirement holds on all sufficiently large growing-coupling hits by (R4). For small \(\beta\) retain §12. The small additional power in (Y1) is over the optimized order quoted just after (J). It needs a cancellation before taking norms. It leaves an extensive error in a phase with coherent response.

Here is a local statement proving both claims. A local expression \(F\) will be written modulo
\[
             {\cal D}_\beta B=\operatorname{div}B-\beta\, B A_{\rm tot}
\]
for smooth, locally supported link fields \(B\), with \(B A_{\rm tot}\) the directional derivative. All varied links and all dependencies lie in the same cube of side \(R\), the largest dyadic at most \(t^9\), with one extra layer available. We use the congruence **only additively**, never multiplying a previously discarded divergence by another function. All errors in a scalar congruence are bounds in actual periodic \(L^2\) on a representative, before taking expectations or spectral diagonals. Tensor identities used inside a product below are pointwise until the entire test has been specified. For a central face \(p\), of any one orientation, we will prove
\[
                   2\beta H_p\ \equiv\ 3/2 + O_{2}(J^8 t^{-17}).
                                                                    \tag{Y3}
\]
In particular, the discarded terms cannot carry any of the fast diagonal, even on an exceptional phase. Apply (D) on the same period after spatial averaging and summing the six orientations, noting that the cost differentiation multiplies by \(\mathcal V\). Or take the thermal mean. These give (Y1),(Y2).

### 15.1 Frames and differentiating the frame

**PROVED.** In estimates for this proof \(O_q\) refers to the norm over the Wilson measure for each fixed finite \(q\ge2\). We give the powers of \(t\) explicitly. First build the averages of paths \(G_v\) exactly as in (C), now on this larger cube. For any two-sided rectangle of side lengths at most \(r\) there, the chord is \(O_2(r/\sqrt\beta)\). Indeed the convexity in both directions used for (R3) gives expected cost at most \(r^2\mu(\beta)\), with no restriction \(r^4\le\beta\). For any fixed higher moment, tile it by rectangles of sides at most \(\lfloor t^8\rfloor\) and use (B), including partial tiles. Multiplication by transports and inversion are isometries, so successive splitting adds chord bounds. This gives
\[
    \||1-U_{\rm rect}|\|_q\le C_q\, r(1+r/t^8)/\sqrt\beta .
\]
Use the finer \(L^2\) estimate at \(q=2\). In the recurrence following (C), the error divided by the mesh is thus at most \(C_q(1+R/t^8)/\sqrt\beta\), or \(C/\sqrt\beta\) at \(q=2\). The same squared-difference proof of frame loss gives
\[
 \|G_v U_{vw}-G_w\|_2\le C J t^{-16},\qquad
 \|G_v U_{vw}-G_w\|_q\le C_q J t^{-15},\qquad
 \|1-|G_v|^2\|_q\le C_q J^2 t^{-12}.                               \tag{Y4}
\]
For the last inequality one can bound every parent discrepancy at mesh \(r\) by \(C_q Jr t^{-15}\) and sum its squared norm over meshes. This argument uses only powers and paths admitted in §2.

Use smooth frames \(h_v=G_v\,a(|G_v|^2)\), with \(a(x)=x^{-1/2}\) on \(x\ge1/2\), smoothly cut off below there, and \(|h_v|\le1\). For example multiply the inverse square root by a smooth function from zero to one supported away from zero. The event that some \(|G_v|^2<1/2\) in the cube has probability smaller than \(C_M t^{-M}\) for **every** fixed \(M\) by (Y4), a union bound over \(O(t^{36})\) sites and a sufficiently high fixed moment. Outside this event the frames are exactly unit. The expressions below, including their first derivatives, are bounded everywhere by fixed powers of \(t\) using path lengths, local incidence and the smooth cutoff. Thus pointwise expansions on the good event may be used with errors \(O_q(t^{-M})\) from the exceptional set for any required fixed \(M\), by increasing the moment in (Y4). No identity involving a derivative is integrated on a restricted domain. The actual test fields include the smooth cutoff and are integrated over all links.

Write \(U^h_e=h_v U_e\bar h_w\) on an edge \(e=vw\), and set
\[
       A_e^h=t^{16}\Im U^h_e,\qquad
       X_p=t^{16}\Im(h_v U_p\bar h_v)
\]
for a face based at \(v\). These variables are vectors in the common imaginary coordinates at the root. The normalization map is Lipschitz on the good set, so
\[
    \|X_p\|_q\le C_q,\qquad
    \|A_e^h\|_2\le C J,\quad \|A_e^h\|_q\le C_q J t,\qquad
    \|A_e^h\|_4\le C J t^{2/3} .                                    \tag{Y5}
\]
The last displayed bound uses interpolation with the eighth moment. **For the endpoint below we use a sharper fourth moment**, as follows. The discrepancy in (Y4) has an \(L^q\) bound at every finite order, which alone would approach but not reach \(Jt^{1/2}\) after rescaling. To avoid charging an unattained endpoint, we give a different fourth-moment argument in §15.4. The bound \(C_q Jt\) will suffice in all the local products.

For a unit vector \(a\) in the three imaginary coordinates let \(D_{ea}\) be the variation in link \(e\) with generator \(\bar h_v a h_v\). It acts on the whole expression to its right, including the frames. Put \(\delta_{ea}=\operatorname{div}D_{ea}\). Denote by \(m_{ze}\) the mean number of visits to \(e\) in a path to \(z\) in the averaging, so \(\max m_{ze}\le C J,\ \sum_e m_{ze}\le CR\). In frozen gauge \(h\) every used segment of a path differs from identity by \(O_q(J t^{-6})\), by telescoping at most \(CR\) links with \(U^h_e-1=O_q(J t^{-15})\). If the root is fixed, the path averages in that gauge are positive real on the good set. Therefore
\[
 \omega_z(e,a)=(D_{ea}h_z)\bar h_z
       = b_{ze} a+O_q(m_{ze} J t^{-6}),\qquad |b_{ze}|\le m_{ze},     \tag{Y6}
\]
where \(b_{ze}\) is the mean *signed* number of visits. To see this, differentiate the path products in the frozen coordinates at each visit, with the reversed-link derivative carrying a minus sign. Replacing the path segments by identities in each term gives that signed multiple of \(a\). The derivative of normalization at a positive real is imaginary projection divided by that real. Its difference from imaginary projection costs \(O_q(J^2 t^{-12})\) by (Y4), covered by the error. This argument also computes the derivative of the generator of \(D_{ea}\) in its own link. To take its divergence use the three frozen variations \(d\) in that link. The leading map is \(d\mapsto b_{ve}[a,d]\), of trace zero. In particular
\[
            \delta_{ea}=O_q(m_{ve}J t^{-6}).
\]
For \(q'\) a face based at \(z\), view \(D_e X_{q'}\) as a three-by-three matrix with columns indexed by \(a\). The following estimates use \(d\) for ordinary incidence:
\[
\begin{split}
 t^{-16}D_e X_{q'} &= d_{q'e}I+
       O_q\big({\bf1}_{e\in q'}J t^{-15}+m_{ze}t^{-16}\big),\\
 {\rm Tr}(t^{-16}D_e X_{q'}) &=3d_{q'e}+
       O_q\big({\bf1}_{e\in q'}J^2 t^{-30}+m_{ze}J t^{-22}\big),\\
 t^{-16}D_e A^h_f &=
       ({\bf1}_{e=f}+b_{ze}-b_{ye}) I+O_q(J^2 t^{-6}),
                    \qquad f=zy .                                   \tag{Y7}
\end{split}
\]
Indeed a direct derivative on a face is a signed conjugated variation followed by multiplication by its holonomy. Its deviation to first order in the imaginary link parts is skew (commutator and imaginary product of imaginary quaternions), and the real deviations of unit links are quadratic in their chords. The trace thus pays second order. The variation on the two frames is \([\omega_z,X_{q'}]\), of zero trace as a map of \(a\) at the leading term in (Y6). On an edge, the endpoint frames contribute \(+\omega_z\) and \(-\omega_y\) to leading order, giving the third line. This establishes all derivative estimates without assuming that frame differentiation commutes with conditioning.


### 15.2 Two uses of the Wilson equations

**PROVED.** We need these *pointwise* expansions in the common frame, with \(d\) at the indicated degree and orientations fixed geometrically:
\[
 \begin{split}
 (d^*X)_e &=t^{16}(D_e A_{\rm tot})+t^{-16}{\cal C}_e+O_q(J^2t^{-30}),\\
 (dX)_c &=t^{-16}{\cal C}'_c+O_q(J^2t^{-30}),\\
 X&=d A^h+O_q(J^2 t^{-14}).                                         \tag{Y8}
 \end{split}
\]
Here \(c\) is an elementary three-cell, and every \({\cal C},{\cal C}'\) is a sum of boundedly many real constant multiples of cross products \(A^h_f\times X_p\) or \(X_{p'}\times X_p\) on the incident cells. Constants and indices in these expansions are deterministic.

For the first line use the same signed prefix formula as in §3.3. Transport from each face base to the edge start is conjugation by a product of at most four framed links or inverses. Its linear change on \(X_p\) is a signed sum of commutators with \(t^{-16} A^h_f\). The error is bounded by a constant times the squared sum of those link chords times \(|X_p|\). For the second line one can derive the cube identity by starting with a path of the three positive steps \(i,j,k\) and reversing their order by adjacent interchanges. Use the two sequences of interchange positions \(1,2,1\) and \(2,1,2\). At each interchange the old path times the inverse new path is a face or inverse face conjugated by the common prefix. In each sequence the three ratios telescope. The first uses faces \(ij,ik,jk\) based at \(0,j,0\), the second \(jk,ik,ij\) at \(i,0,k\) relative to the cube base. Subtraction gives \(dX\) up to an overall sign. In the imaginary part of each product, the two-imaginary contribution is a cross product. Conjugations have the same expansion as in the first line. A face real-part deviation multiplies an imaginary factor and costs two additional chords. The residual after scaling is bounded in \(L^q\) by \(C_q J^2t^{-30}\) using (A),(Y5). Finally expand the four links of a face about 1 to first order to get the third line. All estimates use the actual defining action, in particular its **linear** derivative in the imaginary holonomy. A general positive class weight need not have that derivative.

In pairing with a scalar test \(F\) the first term in the first line of (Y8) satisfies exactly
\[
      (t^{16} D_{ea} A_{\rm tot})F
          \ \equiv\ t^{-16}(D_{ea} F+\delta_{ea}F).                \tag{Y9}
\]
It follows by taking \(B=t^{-16} F D_{ea}\) in the divergence. All vector tests below mean the sum of these three scalar pairings. Products and contractions are smooth, and the fields in the contracted divergences are gauge equivariant. Equivalently one can gauge average the resulting identities and their representatives, which cannot increase their periodic norms.

**PROVED — smoothing estimates.** Use the lazy nearest-neighbor walk \(K_0=1-\Delta/16\) on the infinite lattice, where the same scalar positive Laplacian acts on the base of each oriented cochain, \(\Delta=dd^*+d^*d\). This identity follows by cancellation of mixed differences, as in (E). For one fixed orientation and base \(p\), denote the scalar average of \(X\) by \(X^{[n]}_p\) at time \(n\) of this walk. In the cube take the kernels restricted to available cells, equivalently put zero fields outside. Let \(M\) be largest with \(4^M\le(R/(64J))^2\), and consider the consecutive pairs \(n,n'\) in
\[
                   0,1,4,16,\ldots,4^M .
\]
Write \(r=\max(1,\sqrt n)\), \(r_*=\sqrt{4^M}\). For the unit two-cochain \(e_p\) define
\[
 \psi=(K_0^n-K_0^{n'})e_p,\qquad
 b_p^{\,n}=(K_0^n+K_0^{n'})e_p,\qquad
 u_p^{\,n}=\tfrac1{16}\sum_{k=n}^{n'-1}K_0^k e_p .
\]
Then \(\psi=\Delta u_p^{\,n}\), and
\[
 \|d^*u_p^{\,n}\|_1+\|d u_p^{\,n}\|_1\le C r,\qquad
 \|d^*u_p^{\,n}\|_\infty+\|d u_p^{\,n}\|_\infty\le C r^{-3}.        \tag{Y10}
\]
The sums here are spatial lattice norms in four dimensions, without probability integration. At a single walk time \(k\) a first difference has norms at most \(C(1+k)^{-1/2}\) and \(C(1+k)^{-5/2}\), respectively. For the first, choose a coordinate uniformly at each step, then make a one-dimensional lazy step with probabilities \(1/4,1/2,1/4\). Given the counts, the four displacements are independent. In one coordinate with \(j\) steps the shifted binomial law of \(2j\) fair trials has difference norm twice its maximum by unimodality. This is \(O((1+j)^{-1/2})\), for instance by integrating the characteristic function \(\cos^{2j}(\xi/2)\). The count has mean \(k/4\) and variance at most \(k\), so the event of a count below \(k/8\) costs \(O(1/k)\) by Chebyshev. For the supremum norm use Fourier inversion. The walk multiplier on \([-\pi,\pi]^4\) is in \([0,1]\) and bounded by \(\exp(-c|\xi|^2)\) by the sine bound, while a difference costs at most \(|\xi|\). Integrating and summing gives (Y10), also for \(n=0\).

Only exponentially small tails reach the boundary in these formulas. More precisely, truncate the outer summation by parts to points at distance at most \(R/8\) in maximum norm from the central face. All tails of the kernels there and finitely many shifts cost at most a polynomial in \(t\) times \(\exp(-cJ^2)\) in sum norm. Indeed the coordinate exponential moment per step is at most \(e^{a^2/2}\) at argument \(a\), by the series for \(\cosh a\). Optimize the exponential bound and sum over the coordinates and steps. This error is smaller than every fixed inverse power of \(t\). When a second average is based at an incident cell in that smaller cube, use the same rule at distance \(R/8\) about the new base. It still lies in the original frame. In particular every integration by parts is on interior links. A derivative of a frame may depend on the rest of the cube, already allowed in (Y3).

For any such base, the last line of (Y8) and the single-time difference bound now give
\[
 \|X^{[n]}_p\|_q
 \le C_q (Jt/r+J^2t^{-14})\le C_q J t/r .                         \tag{Y11}
\]
We will need the fourth moment more accurately only at \(r_*\).

### 15.3 Estimate of the commutator with a smoothed leg

**PROVED.** Use \(Y_r=X_p^{[n]}+X_p^{[n']}\) with the original central face. In this paragraph \(U\) denotes any one of \(A_f^h,X_{p'}\) needed in (Y8), and \(X_q\) is one more face in the interior just specified, with \(q\) here a face label. The key relative estimate, including the thermal mean, is
\[
             Y_r\cdot(U\times X_q)
                        \ \equiv\ O_2(J^4 t^{-1}/r) .                \tag{Y12}
\]
This is smaller than the absolute product bound. In particular, the estimate pays for a coupling-dependent coefficient on a scalar built from ordinary weak fields. We do not bound that coefficient by appealing to a Gaussian limit.

Choose \(b_1\) dyadic between \(t^4/2\) and \(t^4\). Split \(X_q\) into \(X_q^{[b_1^2]}\) and the difference, keeping the other two factors in place. The first product is bounded by \(C J^3 t^3/(b_1 r)\) by (Y5),(Y11) and Hölder. For the difference sum (Y10) from 0 to \(b_1^2\), with sum norm at most \(C b_1\). Move \(d,d^*\) onto \(X\) by ordinary lattice summation. In (Y8) both residuals after the leading gradient, including all quadratic terms, have norm at most \(C_q J t^{-15}\) in each fixed probability moment. Thus their product with the two other legs costs at most \(C b_1 J^3 t^{-13}/r\).

Apply (Y9) now to the **entire** test formed from \(U,Y_r\), with the antisymmetric contraction in (Y12). Divergence of the frame costs at most \(C b_1 J^4 t^{-20}/r\) by (Y6). When differentiating either leg, the scalar multiple of identity in (Y7) contributes exactly zero. Indeed the differentiated index and the index formerly on \(X_q\) are contracted against two different slots of the alternating tensor. This remains true at coincidence of two faces. For a derivative hitting \(U\), the error after the \(t^{-16}\) scaling in (Y9) is at most \(C_q J^2 t^{-6}\), giving \(C b_1 J^3 t^{-5}/r\) with \(Y_r\). For a derivative hitting \(Y_r\), the mass of the averaging kernels is at most two, so the first line of (Y7) gives error at most \(C_q J t^{-15}\). With \(U\) this costs \(C b_1 J^2 t^{-14}\), covered since \(r\le t^9\). These estimates include correlations of both frame derivatives with the tested variables. They prove (Y12). They also show why retaining the commutator before estimating it by a norm matters.


### 15.4 Endpoint, main contraction and losses

**PROVED.** Here is a fourth-moment bound without a limiting-exponent convention in (Y5). At even order \(m\ge2\) the \(m\)-th root constant in (B) can be taken at most \(Cm\). Indeed its circle argument has a bounded exponent independent of \(m\), gauge factor at most \(C_m\) of (A) with bounded \(m\)-th root, and \((m!)^{1/m}\le m\). Keeping that dependence through tiling and the *linear* discrepancy recurrence proves
\[
    t^{16}\|G_v U_e-G_w\|_m\le C m Jt .
\]
On the good event this controls \(|A^h_e|\) up to an absolute factor. Take \(m\) the first even integer at least \(J\), and cap this good-event bound at \(C' J^2 t\). Markov gives probability at most \((C''/C')^m\) above the cap. Choose \(C'\) large enough to make it \(O(t^{-100})\) and use \(|A^h_e|\le t^{16}\) globally. The original bad event costs the same or less. Below the cap use the squared cap times the actual second moment in (Y5). Thus
\[
       \|A^h_e\|_4\le C J^{3/2} t^{1/2},\qquad
       \||X^{[4^M]}_p|^2\|_2
       \le C\big(J^{3/2}t^{1/2}/r_*+J^2t^{-14}\big)^2
       \le C J^5 t^{-17},                                          \tag{Y13}
\]
where \(r_*\ge c t^9/J\). This is the charge for the soft part. In particular, simple interpolation at an arbitrary fixed moment followed by sending that moment to infinity has not been used.

For each difference of squares in the telescoping identity for \(|X_p|^2\), the insertion is the pairing of \(Y_r\) with \(\sum_{q'}\psi_{q'}X_{q'}\). Move differences by (Y10) to obtain the pair of tests on \(d^*X,dX\) in (Y8). The two quadratic errors now cost \(C t^{-16}r\cdot J^4 t^{-1}/r\) by (Y12). The two remainders cost \(C r J^2 t^{-30}\cdot Jt/r\). The leading term in \(d^*X\) gives by (Y9)
\[
                   3\langle d^* u_p^{\,n},d^* b_p^{\,n}\rangle
\]
plus the following errors. The divergence costs \(C r J^2 t^{-22}\cdot Jt/r\). The direct trace error in (Y7) is bounded by \(C r J^2t^{-30}\). For the frame part in that trace, sum over \(e\) **at fixed face** in \(b_p^{\,n}\), using
\[
    \sum_e |(d^*u_p^{\,n})_e|m_{ze}
             \le C\min(J r, R r^{-3})\le C J R^{1/4}.
\]
This uses both norms in (Y10), not a product of worst-case counts. The error is at most \(C J^2t^{-22}R^{1/4}\). All these estimates are valid on the actual period in the moving band, with no power of the inverse thermal mass yet. The untruncated deterministic term can be used at the stated negligible tail cost.

On an oriented two-cell the Fourier diagonal of \(dd^*\) is the sum of the squared differences along its two axes. The two smoothing symbols are invariant under permutation of all four axes. Thus the deterministic inner product is one half the one with \(\Delta\) in place of \(dd^*\), or
\[
           \tfrac12\big(\|K_0^n e_p\|_2^2-\|K_0^{n'}e_p\|_2^2\big)
\]
in counting norm. There are \(O(J)\) differences. Their constants sum after multiplication by three to \(3/2\) up to \(O(r_*^{-4})\), by integrating the walk multiplier to the power \(2\cdot 4^M\). Finally \(|X_p|^2=\beta(2H_p-H_p^2)\) on the good event, and \(\|\beta H_p^2\|_2\le C t^{-32}\) by (A). Together with (Y13) this proves (Y3), with spare logarithms in the stated \(J^8\). The computation uses only the defining Wilson law and local differentiations. In particular all products evaluated modulo a divergence in §15.3 were already complete scalar terms of the outer expansion.

**Effect on the troublesome case.** With \(\beta\) of order \(\log D\) this changes the full pointwise price to
\[
 O_{u,\gamma}\left(\frac{D^4(1+\log\log D)^8}{(\log D)^{49/32}}\right)
                                                                    \tag{Y14}
\]
with dependence also on strip slopes. At bounded coupling there is no power gain in \(D\). Even at the largest order \(D^{4/3}\) from (R4), this estimate allows a speed of order \(D^{47/24}(1+\log D)^8\). The ordinary \(\sqrt D\) case survives. Equations (Y12) and (Y13) are upper bounds on actual Wilson insertions. There is no assertion that the price of the last smoothing scale has to be paid by any one level.


## 16. What the subtraction pays in the update sum and on a traversal

**PROVED — low-frequency pairing, with no change of moment at each sweep.** Use (V) again, with \(t\) still the coupling parameter of §15 and \(k\) an update count. At \(0<a\le1/16\) let \(E_a={\bf1}_{[0,a]}(L)\), unrelated to the exceptional events in (S5). For any test link field \(B\) of finite fourth moments put \(|B|_{[q]}^2=\sum_e\|B_e\|_q^2\). The following dual form of (X3) restores the better coupling scale:
\[
  |\langle B,\nabla f\rangle|
   \le C\sqrt{\beta}\big(|B|_{[2]}+\beta^{-2}|B|_{[4]}\big)
                       \langle f,L f\rangle^{1/2},
       \qquad f=E_a f,\quad \beta\ge1.                              \tag{Z1}
\]
For the proof pair a term \(B_c(f_j)\) of the series of §14 with \(B'=\mathcal A^{j-1} B\). The pairing uses \(\beta\) times the conditional covariance with the sum of linear tests on the updated links, of coefficients \(D S_e[P_c(1-Q_c)B']\). The conditional variance of that sum is the sum of its variances. For \(|S_e|\ge3\) the covariance operator of the link is bounded by \(C/\beta\) by the mean chord square about \(\eta_e\) from (K). Otherwise use 1. The bad set has probability at most \(C_m\beta^{-m}\) for every fixed \(m\) by (A). Hölder on the **coefficients**, bounded incidence, and Cauchy–Schwarz against \(f_j-P_c f_j\) bound the pairing by
\[
 C\sqrt\beta\big(|B'|_{[2]}+\beta^{-2}|B'|_{[4]}\big)\|f_j-P_c f_j\|_2 .
\]
For instance \(m=10\) suffices. Each component of \(\mathcal A\) is the sum of seven conditional expectations divided by eight. Its powers contract both displayed norms by \((7/8)^{j-1}\). Sum the series exactly as for (X3). This is where it is useful to keep the covariance with the freshly resampled link. The estimate works also at extremely small \(a\) in (V2).

Apply the proof of (Y3) to each face of \(Y\), summing over the marked steps with their actual weights, including \(D/l\), and centering. Write
\[
                Y=R_Y+{\cal D}_\beta B,\qquad
 \|R_Y\|_2\le C\mathcal V J^8 t^{-49},\qquad
 |B|_{[2]}+\beta^{-2}|B|_{[4]}
                         \le C\sqrt{\mathcal V}J^2 t^{-48}.          \tag{Z2}
\]
Here and below \(R_Y\) is centered, with support enlarged within the same half-period. We verify the field estimate since bounding a sum of arbitrary divergences by its volume would lose this gain. Use translated copies of the same cube, path choices and smoothing kernels. For a fixed varied link, summing over all face centers costs at most the sum over displacement of the bounds for one center, times a constant for orientations and \(D/l\). From the first use of (Y9), this per-link sum in \(L^2\), **before** dividing by \(2\beta\), is at most
\[
 C t^{-16}\sum_r r\,\|Y_r\|_2\ \le\ C J^2 t^{-16} .
\]
Here use the first bound on \(A^h\) in (Y5) in the proof of (Y11) to give \(\|Y_r\|_2\le C J/r\). The corresponding fourth moment norm costs at most \(C J^2 t^{-15}\). From (Y12) the second use of (Y9) contributes at most \(C t^{-32}\sum_r r b_1 J^2t^2/r\le C J^3 t^{-26}\) in either norm. These are genuine fields in the divergences, with their smooth generators of norm at most one. Sum the squares over \(4\mathcal V\) links after division by \(2\beta\). All boundary omissions were charged to the scalar residual, and centering changes no divergence. This proves (Z2).

By (Z1), integration by parts and spectral duality,
\[
 \begin{split}
 \|E_a(Y-R_Y)\|_2 &\le C \sqrt{\mathcal V a}\,J^2/\beta ,\\
 J_k^{1/2} &\le \|P^k L R_Y\|_2+
        C\frac{\sqrt{\mathcal V}J^2}{\beta(1+k)^{3/2}}
        +C\mathcal V (15/16)^k .                                  \tag{Z3}
 \end{split}
\]
For the second line integrate \(z^2(1-z)^{2k}\) in the spectral measure of the difference. Up to \(1/(1+k)\) use the first line, then sum over doubled \(z\) bands with exponential damping up to \(1/16\). The tail uses \(\|Y\|_2+\|R_Y\|_2\le C\mathcal V\) for large \(\beta\). The finitely many small \(k\) are covered by increasing the constant. Compare to the immediate bound after (V3), which gave only one power of \(1/(1+k)\) in the square from the local update variance. For the known divergence part three powers have now been paid, with \(J^4/\beta^2\). This still loses one power against (V3). The residual must be included.

Here is the accounting in the actual finite sum. For \(F\) centered let
\[
 {\cal S}(F)=8\left(\sum_{a_j\ge\delta} d_j\, a_j^{-2}
          \|P^{t_j} L F\|_2^2\right)^{1/2},\qquad
          d_j=\min\{1,(2/(n^2 a_j))^4\}.
\]
One has \({\cal S}(F)\le C\|F\|_2\) with an absolute constant independent of how small \(\delta\) is. At any scalar frequency \(z\), the sum without 64 is bounded by \(\sum_j(z/a_j)^2\exp(-z/a_j)\), since \(2t_j\ge1/a_j\). Sum the geometric tail up to ratio one and the doubly exponentially decaying tail thereafter. Do **not** sum the bound on each residual separately with a constant per band. Also \(\sum_j d_j a_j\le C/n^2\) by the two geometric series. Thus, with \(O_M(D^{-M})\) for every fixed \(M\) from the exponential term alone,
\[
       {\cal S}(Y)\le {\cal S}(R_Y)
                      + C\sqrt{\mathcal V}J^2/(\beta n)
                      + O_M(D^{-M}).                               \tag{Z4}
\]
Indeed the exponential tail can be summed using \(1/a_0\) of order \(D^2/(\log D)^2\) and its subsequent doublings. At logarithmic couplings even the added term permits the \(\sqrt D\) case. This payment on the auxiliary chain **can be avoided** on the actual diagonal. Apply (T) and (V2) directly to \(R_Y\), whose relative diagonal is unchanged:
\[
  \frac{V_D(\infty)}{w\sqrt{s}}\le\frac{1+s}{w\sqrt{s}}
                    \big(2D^{-12}\|R_Y\|_2+{\cal S}(R_Y)\big).
                                                                    \tag{Z5}
\]
There is room because \(l+2(m+2(n-1))+2R+O(1)<D/2\) by (R4) at large sizes. This application of (V2) uses only the scalar projection identity for \(L R_Y\), not additivity of \(R_Y\) in any color. The residual is specified by (Y8)–(Y13), with the smooth fields in the two integrations and the indicated unaltered errors. A different choice of representatives obeying (Z2) gives the same conclusion about the diagonal. In particular the proposed scalar needs \({\cal S}(R_Y)\ge c\sqrt{\eta D s}/(1+s)-O(D^{-8})\) if its speed is at least \(c\sqrt D\). Equation (Z2) still permits this. At bounded coupling we can always use the original sum. The use of (Z1)–(Z4) for separating these two bills has not promoted a bound on a sufficient estimator to a necessary price of R.

**PROVED — interval price.** In (U4) use (Y2) at both endpoints and the same subtraction (U) at interior couplings. At large \(a_0\), on any complete or partial window interval of length \(l_I=a_1-a_0>0\),
\[
        K_{I,\rm new}^2\ \le\
      C_{u,\gamma}'\,\mathcal V\left(
        {a_0^{-1/6}\over a_0 a_1}
        +{(1+\log a_0)^8\over l_I a_0^{49/32}}\right).              \tag{Z6}
\]
Here the leading \(9/2\) cancels exactly after integration of \(1/\beta^2\). The second term bounds both endpoints, using eventual decrease of the error envelope. As in (Q) this bounds the mean square, with the integral of the actual normalized speed squared bounded by \(l_I\) times the right side. For (10) alone one can use the larger window prefactor and the additive integrated measurement error stated after (Q). There is no need for (10) to transport a full cost. At \(\beta\asymp\log D\) the new root order is
\[
 C_{u,\gamma,\rm strip} D^2
 \left((\log D)^{-13/12}+
      \frac{(1+\log\log D)^4}{\sqrt{l_I}\,(\log D)^{49/64}}\right).
\]
On the proposed \(l_I\asymp D^{-1/2}\) this also permits the fast scalar. For bounded \(a_0\) the older (Q) suffices to see the same loss. For (Z5) one may instead integrate its square with exactly its stated window factor. Uniformity on each fast traversal is still required.


## 17. How close could the fast scalar be to the two-state mechanism?

**PROVED — a direct exclusion inside the dangerous case.** In the symmetric two-state calculation of PLAN:258–262 the excited eigenvector and the vacuum have *identical squares*. The motion there can occur entirely through changing the cost of a sign change. That model gives no upper estimate using the distance between the squares, even with a large prefactor. Here I test that mechanism in the original transfer. I use the same time axis for **every** term. This differs from testing exceptional slices in six different transfers.

For each retained state take a real unit eigenfunction \(i\) in the prescribed compression basis. Put \(d_i=\| (i/\Omega)^2-1\|_{L^2(\Omega^2 dx)}\), \(g=1-r_1\) in the original transfer, \(b_0=1+\beta\), \(E=3(2D)^3\). Thus \(d_i\) measures the deviation of the density of the state from the vacuum in a single spatial slice. No phase or sign appears in the distance. For \(r_i\ge1/2\), \(\beta\ge1/36\),
\[
 \boxed{\displaystyle
 |k_i-k_0|\le C D\left(
     e^{4\beta}\sqrt{E/g}\,d_i
   + E b_0^{9/4}e^{13\beta}d_i^{3/2}
   + E b_0^7 e^{22\beta}d_i^2
                          \right).}                                \tag{AA}
\]
The exponential factors are losses, particularly on the moving strips. This bound will be useful for testing a subcase, even though it cannot replace the density information that would settle the whole question.

### 17.1 A local operator and its vacuum fluctuation

**PROVED.** Retain the unprojected convolution \(C\) here, writing \(B=V C V\) with \(V=\exp(-\beta H_{\rm sp}/2)\) as in §2. All nonzero physical eigenfunctions of \(T\) are eigenfunctions of \(B\). The highest eigenvalue and simple positive vector agree. Write \(Q=\sum_e Q_e\) for the logarithmic derivative of the convolution multipliers. On degree \(j\) on one link the multiplier of \(Q_e\) is
\[
      q_j=-1+j/\beta+I_{j+2}(\beta)/I_{j+1}(\beta).
\]
This follows from the series in (K). The last ratio is in \([0,1]\) by positivity, monotonicity in \(\beta\) from (K) and limit one. The limit follows by concentrating the defining cosine integral for \(I_n\) at \(\theta=0\) relative to \(I_0\), for each fixed \(n\). Hence \(|q_j|\le1+j/\beta\). The spherical Laplacian on that subspace has negative eigenvalue \(-j(j+2)\) (zero for \(j=0\)). Indeed the coefficient \(z_1^j\) in complex coordinates on the unit three-sphere is the restriction of a homogeneous harmonic polynomial, giving this eigenvalue by the polar Laplacian. Left and right translates span the coefficient space by irreducibility, and commute with the Laplacian. Thus
\[
           \|Q_e v\|_2\le\|v\|_2+\beta^{-1}\|\nabla_e v\|_2
\]
in Haar norms, also at fixed other links.

Set \(A_e=V Q_e V^{-1}\) and \(A=\sum_e A_e\), local notation in this section. Only the four spatial faces at \(e\) remain in the conjugation, with multiplier \(V_e\) between \(e^{-4\beta}\) and 1. The adjoint is \(V_e^{-1}Q_e V_e\). The range of \(B\) consists of smooth functions, the eigenfunctions in use are smooth, and the operators with polynomially bounded spectral multipliers act on smooth functions. One can also take limits on a single link after repeated applications of its Laplacian. Since \(Q C=C'\) for the temporal derivative, \(V C' V=A B\), and the two spatial factors contribute the usual two halves. In particular
\[
         k_i/D=\langle i,(A-H_{\rm sp}) i\rangle .                  \tag{AB}
\]
The derivative of an eigenvector is absent. The formula holds for the actual total compression, not just separate diagonalizations. No extension of this logarithmic derivative to zero eigenvalues is needed.

We need the size of \(h=(A+A^*)\Omega/(2\Omega)-H_{\rm sp}\) in the vacuum \(\nu=\Omega^2 dx\). A direct estimate for \(\sum A_e^*\) on \(\Omega\) would pay the square of the spatial volume in its second moment. The following cancellation gives
\[
        \|h-\nu h\|_{2,\nu}\le C e^{4\beta}\sqrt{E/g}.               \tag{AC}
\]
First, \(|\nabla_e\log\Omega|\le3\beta\) from differentiating the positive integral for \(B\Omega=\lambda_0\Omega\). The spatial multiplier costs at most \(2\beta\) and the single temporal factor at most \(\beta\). Therefore \(\|A_e^*\Omega\|_2\le6e^{4\beta}\) by the one-link estimate. Also \(|A_e\Omega|\le2\Omega\) by inserting the temporal face cost. At disjoint supports the operators \(A_e,A_f^*\) commute. Bounded incidence now gives
\[
   \|A^*\Omega\|^2-\|A\Omega\|^2
       =\sum_{e,f}\langle\Omega,[A_e,A_f^*]\Omega\rangle
       \le C E e^{8\beta}.
\]
For each possibly nonzero term pair the two single-link vectors before estimating. Only \(O(E)\) pairs need be charged.

To see why this bounds fluctuations, let \(W=C^{1/2}V\), \(\phi=W\Omega/\sqrt{\lambda_0}\), \(T_*=WW^*/\lambda_0\). This is a contraction. On gauge-invariant functions its nonzero spectrum is precisely \(\{r_i\}\) by mapping the eigenvectors with \(W,W^*\), including multiplicities. Both \(\phi\) and \(Q\phi\) are gauge invariant. Write \(q_*=\langle\phi,Q\phi\rangle\). We have
\[
 \begin{split}
 \mathcal E
    &=\langle Q\phi,(1-T_*)Q\phi\rangle
      =\langle\Omega,A^2\Omega\rangle-\|A\Omega\|^2
      \ge g\|(Q-q_*)\phi\|^2 ,\\
 \|(A-A^*)\Omega\|^2+2\mathcal E
    &=\|A^*\Omega\|^2-\|A\Omega\|^2 .
 \end{split}
\]
Indeed \(W^*Q\phi/\sqrt{\lambda_0}=A\Omega\), and \(W^*Q^2\phi/\sqrt{\lambda_0}=A^2\Omega\), by commutation with the convolution. The second identity is expansion of a real square. Both terms on its left are nonnegative. Moreover \(\|(A-q_*)\Omega\|\le\|(Q-q_*)\phi\|\) by contraction. For the spatial multiplication \(H_{\rm sp}\), use (S2) at \(k=1\) on the original time axis for its three orientations (or just (S3),(S4) at first order). For this use \(\sqrt{n_sg}\ge1\) at all the large window sizes in question. This proves (AC) there. All applications of (AA) are to those boxes. If the gap is smaller so the first-order moment condition fails, the bounded spatial cost already gives the same (AC) since \(E=3n_s\).

For later use also
\[
      \left\|\frac{(A_e+A_e^*)\Omega}{2\Omega}\right\|_\infty
                    \le C b_0^4 e^{10\beta}.                        \tag{AD}
\]
Here are details on the pointwise cost. At fixed other links \(\sup\Omega/\inf\Omega\le e^{6\beta}\) by the four spatial faces and the temporal factor. All derivatives through order four of \(V_e\Omega\) are at most \(C b_0^4\sup\Omega\) by differentiating the positive kernel, with a bounded number of terms independent of volume. On the one-link Haar sphere the norm of evaluation on degree \(j\) is \(j+1\) by translation invariance and dimension \((j+1)^2\) (sum the squared orthonormal coefficients at the point, then integrate). Thus \(\|Q_e v\|_\infty\le C\|(1-\Delta_e)^2 v\|_2\) by summing the squared evaluation bounds with factors \((1+j/\beta)^2/(1+j(j+2))^4\), using \(\beta\ge1/36\). Apply this to \(v=V_e\Omega\) and include \(V_e^{-1}\). The \(A_e\) term was already bounded. This proves (AD).


### 17.2 The sign contribution

**PROVED.** Let \(F=i/\Omega\), \(d=d_i\), \(r=r_i\) in this subsection, and let \(\mathsf P(x,dy)=B(x,y)\Omega(y)dy/(\lambda_0\Omega(x))\) be the stationary Doob kernel with invariant measure \(\nu\). It includes just the original spatial links in temporal gauge. Write \(Q_2(x)=\mathsf P(F^2)(x)\). We have \(\mathsf P F=r F\), and \(\|Q_2-1\|_{2,\nu}\le d\). At one link \(e\), the dependence on \(x_e\) of this conditional kernel is exactly the normalized tilt by \(\exp(\beta x_e\cdot y_e)\). Thus
\[
  |\nabla_e F|\le C\beta\sqrt{Q_2},\qquad
  |\Delta_e F|\le C b_0^2\sqrt{Q_2}.                                \tag{AE}
\]
Differentiate the tilt once and twice, using \(r\ge1/2\), the bounded derivatives of the dot product and conditional Cauchy–Schwarz. The ratio of \(Q_2\) at points differing by distance \(a\) in this coordinate is between \(e^{-2\beta a}\) and \(e^{2\beta a}\), by the same kernel.

For each fixed set of other links choose \(c_e\) equal to the common sign of \(F\) if it has no zero on this link sphere, and \(+1\) otherwise. This is measurable by continuity and compactness. If it has a zero at \(x_e\), on a ball there of radius \(c/b_0\) either \(Q_2\ge3/2\) throughout or \(|F|\le1/2\) throughout. Indeed if \(Q_2(x)\ge2\), use the ratio bound. Otherwise the ratio bound gives \(Q_2\le3\) on a sufficiently small such ball, and use (AE). The conditional \(\nu\)-mass of the ball is at least \(c' b_0^{-3}e^{-12\beta}\), by the oscillation bound on \(\Omega\) and the three-dimensional cap volume. Consequently the probability over the other links that a zero occurs is at most \(C b_0^3 e^{12\beta}d^2\), by integrating \((F^2-1)^2+(Q_2-1)^2\). The use of a ball at an unspecified zero is pointwise in the other links and does not require a measurable choice of the zero. Where there is no zero, connectedness gives \(|F-c_e|\le|F^2-1|\). On the remaining fibers use \(|F-c_e|^2\le C(1+(F^2-1)^2)\). Thus
\[
       m_e=\|F-c_e\|_{2,\nu}\le C b_0^{3/2}e^{6\beta}d,\qquad
       \|\nabla_e F\|_{2,\nu}\le C b_0\sqrt{m_e}.                   \tag{AF}
\]
For the second inequality integrate by parts on this link with \(F-c_e\). The weighted Laplacian is \(\Delta_e F+2\nabla_e\log\Omega\cdot\nabla_e F\), of \(L^2(\nu)\) norm at most \(C b_0^2\) by (AE) and \(\nu Q_2=1\). Only a link derivative of \(c_e\) is at issue and it is constant in that variable. There is no approximation of an eigenfunction by a discontinuous sign inside a differentiated variable.

Let \(h_e=(A_e+A_e^*)\Omega/(2\Omega)\). Because \(A_e\) acts only in \(e\), the following is an exact expansion using \(u_e=(F-c_e)\Omega\):
\[
 \langle i,A_e i\rangle-\mathbb E_\nu F^2 h_e
       =\langle u_e,A_e u_e\rangle-\mathbb E_\nu(F-c_e)^2 h_e .
\]
The constant and both linear terms cancel on each fiber. By the one-link operator bound and (AF) the first term on the right has magnitude at most
\(C e^{4\beta}(m_e^2+m_e^{3/2})\), since \(b_0/\beta\) is bounded on the stated range. The second costs at most \(C b_0^4e^{10\beta}m_e^2\) by (AD). The entire remaining part of (AB) after vacuum subtraction is \(\mathbb E_\nu(F^2-1)(h-\nu h)\), bounded by (AC) times \(d\). Summing over \(e\) and using (AF) proves (AA).

**PROVED — return to the actual budget.** Define
\[
        d_{[p]}=\left(s^{-1}\sum_{0<x_i\le b\log D}
                              e^{-x_i}d_i^p\right)^{1/p}.
\]
At any admitted tuning, including the first hit at 21, (AA) gives the additional restricted price
\[
 K_{\rm slice}(D)=\frac{C D}{w}\left[
    e^{4\beta}\sqrt{E/g}\,d_{[2]}
       + E b_0^{9/4}e^{13\beta}d_{[3]}^{3/2}
       + E b_0^7 e^{22\beta}d_{[4]}^2\right].                       \tag{AG}
\]
One can minimize per state with §4.2 before summing, and over real orthonormal bases within simultaneous repeated-value blocks of the total compression. The fourth moment of \(i/\Omega\) in \(d_i\) is on a finite slice and finite by strict positivity of \(\Omega\), with **no** claimed uniform bound. In particular one cannot simply set \(d_{[p]}\le1\). Equation (AG) has the cutoff of R and includes no tail payment.

If a retained scalar moves by at least \(c\sqrt D\) at bounded coupling, then \(d_i\ge c' D^{-5/2}\), using \(g\ge u/(D+u)\). Indeed otherwise the three bounds in (AA) divided by \(\sqrt D\) cost at most \(C D^{5/2}d_i,\ C D^{7/2}d_i^{3/2},\ C D^{7/2}d_i^2\). The latter two go to zero even at a fixed multiple of \(D^{-5/2}\). At variable coupling the necessary lower bound, with a constant depending on \(c,u\), is
\[
 d_i\ \ge\ c'\min\left\{
      D^{-5/2}e^{-4\beta},\
      D^{-7/3} b_0^{-3/2}e^{-26\beta/3},\
      D^{-7/4} b_0^{-7/2}e^{-11\beta}\right\}.                     \tag{AH}
\]
At least one of the three terms must pay one third of the assumed speed. Thus an exactly sign-only closing and even a range of approximate ones are ruled out by the original law. On a bounded-coupling window \(d_{[4]}=O(D^{-3})\) would give a constant restricted price, by the norm ordering for the subprobability weights. This sufficient hypothesis is **not** proved. At \(\beta=c_0\log D+O(1)\) the exponents in (AH) become \(5/2+4c_0,\ 7/3+26c_0/3,\ 7/4+11c_0\), with the same negative powers of \(b_0\). A mode with a broad, order-one variation of its squared eigenfunction can still use ordinary field configurations in (S5) and meet all these necessary bounds. In particular (AH) rules out one mechanism for the diagnostic, not its specified speed. The real-eigenfunction convention matters. A complex vector with a varying phase and constant modulus would bypass the sign step in (AF).


## 18. Paying a weaker curl estimate in the force pairing

**PROVED — result.** Return to \(P,L,Z,J_k\) of (V), \(H=C_U^*C_U\) of §14, and the original rectangular weights of \(Y\). The sharp sign in (X4) was tested on general gradients. Here I allow a loss and work on the propagated force itself. For each fixed \(A_0>0\), all sufficiently large window sizes and all \(k\ge D\), take \(0<\theta\le1/2\) with \(\beta\theta^2\ge C_{A_0}\log D\). Then
\[
 \boxed{\displaystyle
 J_k\le \frac{C\mathcal V}{\beta^2 k}
       \left(k^{-1/2}+\theta^{1/3}+\beta^{-2}+D^{-1}\right)
                 +O_{A_0,u}(D^{-A_0}) .}                            \tag{BA}
\]
There is a restriction on the coupling here. On any superlogarithmic sequence of occupied couplings one can take \(\theta=(C_{A_0}\log D/\beta)^{1/2}\). There is no such small error guaranteed on an arbitrary logarithmic strip or at a bounded-coupling transition. Also the additive error in (BA) cannot be multiplied by \(a_j^{-2}\) down to the exponential cutoff for free. Below I specify the payment there. The proof is a comparison with the free curl in a different quadratic form, not an assertion that a smaller multiple works universally in (X4).

**PROVED — conditional calculation.** Let \(v=P^{2k}Z\), \(G=\nabla v\), \(B_k=\sqrt{J_k}\). In this proof let \({\rm err}\) denote additive errors bounded by any prescribed inverse power after taking \(C_{A_0}\) sufficiently large for that power. We will need only finitely many polynomial factors in \(D\), independently of how large \(k\) is. The good event is that every plaquette chord is at most \(\theta\). Its complement costs \(C\mathcal V\exp(-c\beta\theta^2)\). Indeed (A) at length one gives \(2p\)-th root at most \(C\sqrt{p/\beta}\) by bounding the factorial above by \((2p)^{2p}\) and taking the bounded root of the gauge factor. Use \(p\) a sufficiently small constant times \(\beta\theta^2\), rounded down. On this event \(|S_e|\ge3\), and in (W3) the pointwise error in operator norm is \(C\theta\), by the good-set estimate in (X2) with bounded row and column counts.

All fields to which we apply this exceptional estimate have polynomial bounds without exponential growth in \(k\). Indeed \(\|Z\|_\infty\le C\mathcal V\). Each derivative of \(P f\) at an edge has supremum bounded by \(7/8\) of the maximum edge derivative of \(f\) plus \(C\beta\|f\|_\infty\), by bounded incidence in the conditional covariance. The initial derivative of \(Z=Y-PY\) has a polynomial bound by the same formula. Thus the gradients of all iterates, and differences of two such iterates, are bounded by fixed powers using (R4).

We use the following two estimates:
\[
 \|\nabla L^j v\|
        \le C\sqrt\beta\, k^{-1/2-j} B_k+{\rm err},
                       \qquad j=0,1.                               \tag{BB}
\]
Use the exact recurrence with \(\mathcal A\) in §14 for the last \(k\) applications of \(P\) to \(L^j P^k Z\). In the covariance term the bound on the whole vector in \(L^2\) is \(C\sqrt{\beta}\|L^{1/2}f\|_2+{\rm err}\) for the iterates in this proof. To see this use the conditional orthogonality argument of (X3) restricted first to the updated links with good staple lengths (a retained-variable condition). Their covariance operators are bounded by \(C/\beta\) as for (Z1). The bad lengths have the stated exceptional probability, so their integrated contribution is negligible by the uniform bounds. For the last half of those \(k\) applications use
\(\|L^{j+1/2}P^m\|\le C k^{-j-1/2}\) for \(m\ge k/2-1\), on the vector \(P^k Z\), by the scalar spectral theorem. Earlier contributions and the initial derivative are suppressed by powers of \(7/8\) of order \(k/2\). The sum of the error coefficients is geometric, even for arbitrarily large \(k\). This proves (BB).

Take \(D^{-2}\le\lambda\le1\), \(M=(H+\lambda I)^{-1}\) at the current field. The following is the weaker dissipation bound:
\[
  48\langle M G,\nabla L v\rangle
    \ge \langle G,M H G\rangle
             -C(\lambda+\theta/\lambda^2)\|G\|^2-{\rm err}.         \tag{BC}
\]
In fact (W2)–(W3) give the main expression on the right plus
\[
          \sum_c\langle (1-P_c) M G,(6I-H Q_c)G\rangle
\]
up to \(C\theta\|G\|^2/\lambda+{\rm err}\). This follows by adding and subtracting the unprojected \(H Q_cG\), with the \(6(1-P_c)G\) term from coordinate retention. For each summand freeze the links of \(c\) to their unit staple directions as in (X2). Write \(H_c,M_c\) for the resulting two matrices. They are independent of the updated links given the others, and still \(Q_c H_c Q_c=6Q_c\). Bounded incidence gives \(\|H-H_c\|\le C\theta\) on the good event, and the resolvent identity gives \(\|M-M_c\|\le C\theta/\lambda^2\). These substitutions cost at most \(C\theta\|G\|^2/\lambda^2+{\rm err}\), using contraction of \(1-P_c\) after taking products, and global bounds \(24,1/\lambda\) on the two matrices. In particular a good-field indicator has not been commuted through a projection.

The frozen summand is the expectation of
\[
          \langle M_c d,(6I-H_c Q_c)d\rangle,\qquad d=(1-P_c)G .
\]
Here \(d\) includes the updated coordinates. Put \(u=M_c^{1/2}d,\ p=M_c^{-1/2}Q_c d/(6+\lambda),\ y=u-p\). The middle vector is the orthogonal projection of \(u\) onto the range of \(M_c^{-1/2}Q_c\), by the block diagonal identity. In particular \(|p|^2=|Q_c d|^2/(6+\lambda)\). The displayed expression is
\[
 6|u|^2-|Q_c d|^2+\lambda\langle u,M_c^{1/2}Q_c d\rangle
       =6|y|^2+\lambda\langle y,M_c^{1/2}Q_c d\rangle
       \ge -\lambda |d|^2/24 .
\]
The cancellation uses the correlation of the two occurrences of the same conditional deviation. Sum over the eight colors to get (BC).

Since \(H\le24I\), \(MH\ge H/25\). Using (BB) to bound the left side of (BC) above yields
\[
         \|C_U G\|^2
             \le \frac{C\beta}{k}B_k^2
               \left(\lambda+\frac{\theta}{\lambda^2}
                              +\frac1{k\lambda}\right)+{\rm err}.  \tag{BD}
\]
Choose \(\lambda=\max(\theta^{1/3},k^{-1/2},D^{-2})\). The parenthesis is bounded by \(C(\theta^{1/3}+k^{-1/2}+D^{-2})\). This estimate does not require higher moments of the vector at each of \(2k\) steps.


**PROVED — pairing the radial column instead of bounding its norm.** For an interior link whose six weights before \(D/l\) are one, put \(u_e=U_e\cdot S_e,\ W_e=6-u_e,\ g_e=\nabla_e A_{\rm tot}\). Write \(\partial_e^*\) for the adjoint of \(\nabla_e\) in the Wilson measure. Then
\[
 \partial_e^* g_e=\beta(|S_e|^2-u_e^2)-3u_e,
 \qquad
 u_e-\mathbb E_e u_e
 =-\frac{\partial_e^* g_e}{12\beta}
     +\frac{3(W_e-\mathbb E_e W_e)}{12\beta}
     -\frac{W_e^2-\mathbb E_e W_e^2}{12}.
\]
The first identity uses \(\Delta_e(-u_e)=3u_e\); the second expands the first and subtracts its exact zero conditional mean. In particular the last two terms together cost \(C/\beta^2\) in \(L^2\) by (A). This is the covariance of the longitudinal motion in (W1) evaluated by integration by parts, including the quadratic remainder. On boundary links, of which there are at most \(C\mathcal V/D\), use the weighted version of the centered insertion and subtract the adjoint term with the same weights on the gradient. The entire difference has norm at most \(C/\beta\) per link. Indeed the centered weighted cost has that bound by (A), the divergence of the weighted gradient is bounded, and the unweighted times weighted gradient costs \(O_2(1/\beta)\) by (A) again. Conditional on the other colors each remainder is centered and depends on just its one updated link. Thus within a color the squared norms add and one can subtract \(P_c v\) in each pairing. With the factors \(D/l\) and \(1/8\) this gives
\[
 \left|J_k-\frac1{96\beta}\langle\nabla Y,G\rangle\right|
 \le C\sqrt{\mathcal V}
      \left(\beta^{-2}+\beta^{-1}D^{-1/2}\right)\|L^{1/2}v\|_2 .
\]
The plus sign on the leading term for \(J_k\) uses the negative slab cost in \(Y\). By the face derivative formula,
\(\left|\langle\nabla Y,G\rangle\right|
 \le C\sqrt{\mathcal V/\beta}\,\|C_U G\|\).
The factor \(\beta^{-1/2}\) here comes from the imaginary holonomies, without approximation of parallel transport. Also \(\|L^{1/2}v\|\le C k^{-1/2}B_k\). Substitute (BD) and absorb the term linear in \(B_k\) by the square inequality to obtain (BA).

**PROVED — actual losses in (V2).** For example let \(a_{\rm cut}=D^{-p}\) with any fixed \(p>2\), taking \(A_0>2p+16\). In the right side of (V2), the part of the sum including 64 with \(a_j\ge a_{\rm cut}\) costs at most
\[
       \frac{C\mathcal V}{\beta^2}
       \left(D^{p/2}+D^p(\theta^{1/3}+\beta^{-2}+D^{-1})\right)
                      +O_{A_0,u}(D^{-16}).                          \tag{BE}
\]
Indeed \(k=t_j\ge D\) at large sizes and \(k\ge1/(2a_j)\). Sum the geometric series in \(a_j^{-1/2},a_j^{-1},a_j^{-2}\), using \(d_j\le1\). The complementary part of the sum can be kept exactly or bounded by
\[
     C\|E_{a_{\rm cut}}Y\|^2+
     C\int_{(a_{\rm cut},1]}
        (z/a_{\rm cut})^2 e^{-z/a_{\rm cut}}\,d\sigma_Y(z).
\]
This follows by the same dyadic summation as for (Z4), separating \(z>a_{\rm cut}\), where the first available ratio is at least \(z/a_{\rm cut}\) and subsequent ratios double. For the first term one may use (Z3) including the residual. This complementary price is not set to zero. Take the root of the combined sum and high-frequency cost, with the factor \((1+s)/(w\sqrt s)\). The minimum with (Z5) and the other prices remains valid.

At \(a_j\asymp D^{-2}\), even the \(k^{-1/2}\) contribution alone in (BA) gives an upper allowance of order \(\mathcal V D/\beta^2\) in the squared sum on that band. Even at order \(D^{4/3}\) coupling this is larger than \(D\). Other frequencies, projection error, and the new residual only increase the accounted allowance. For \(\beta\) comparable to \(\log D\) the exceptional condition can itself be expensive or unavailable. With no such condition use (T2), (Z3)–(Z5) where applicable and the original (V2). Thus this weaker positive calculation can save a power of update time to a fractional exponent in one term, but still admits the ordinary scalar. It gives no basis to charge the whole right side of (BE) as a *lower* bound on a physical speed.


## 19. Testing a broad scalar and the cost of its companions

**PROVED — a spectral constraint from the actual one-step law.** There is a different test when \(d_i\) is appreciable. Continue with the Doob transition of §17. Let \(F=i/\Omega\), \(\delta_i=1-r_i\), \(m_{4,i}=\nu F^4=1+d_i^2\), \(c_i=\nu F^3\), \(v_i=d_i^2-c_i^2\). These quantities concern the same state, without averaging its components within a degenerate block. Stationarity and reversibility give
\[
 \langle F^2,(1-\mathsf P)F^2\rangle_\nu
       \le \tfrac43 \delta_i m_{4,i}.                              \tag{CA}
\]
Indeed \(4(a-b)(a^3-b^3)-3(a^2-b^2)^2=(a-b)^4\). Integrate with the two neighboring slices and use \(\mathsf P F=r_i F\). The remainder \(F^2-1-c_i F\) is orthogonal to both \(1\) and \(F\), with squared norm \(v_i\). For \(v_i>0\) it forces another level, counted separately even at the same eigenvalue, whenever
\[
         r_* =1-\delta_i\frac{4m_{4,i}/3-c_i^2}{v_i}>0 .
\]
In fact its Rayleigh ratio is at least \(r_*\) by (CA). The functions times \(\Omega\) are physical, and the positive compact transfer attains the maximum in that orthogonal complement. Consequently
\[
                    s\ \ge\ e^{-x_i}+(r_*)_+^D .                    \tag{CB}
\]
In particular if \(x_i\) and \(m_{4,i}\) are bounded above and \(v_i\) bounded below by a positive constant, this other level has bounded \(x\), eventually inside every fixed positive logarithmic cutoff. This excludes exhaustion of \(s\) by a single such broad scalar up to a relative \(o(1)\) error. If \(v_i\to0\) at bounded \(m_{4,i}\), then \(F\) approaches the two roots of \(z^2-c_i z-1\) in mean square distance to the nearer root. The roots are at least two apart, so the farther factor has modulus at least one. The two values need not have equal modulus. The sign-only estimate does not exclude this asymmetric alternative. If \(e^{-x_i}\) supplies just a fixed share strictly below one, (CB) can leave room even with \(v_i>0\). The additional level can be exponentially fainter in the fixed window. There is no implication that it moves at the same speed.

### 19.1 A positive block estimate with the actual amplitude loss

**PROVED.** I tested whether accounting for the companions with the same transfer and controlling the change on an interval can rule out the remaining case. This yields a further price with the \(s^{-1}\) loss in the **square** replaced by a measured fourth moment. Write \(\phi(\beta)=\log\lambda_0\) on this space. In the stationary vacuum chain let \(H_m\) be the sum of the \(m\) consecutive slab costs, including the spatial endpoint halves, and
\[
 \Psi_m=\phi''-\frac1m\mathbb E_\nu\operatorname{Var}
                         (H_m\mid x_0,x_m),\qquad
 B_{i,m}=\langle F^2,\mathsf P^m F^2\rangle_\nu-r_i^{2m}m_{4,i}.
\]
All the inner times are in **one vacuum chain**. Here use the physical Doob transition of \(T\), retaining the time links in the path, including when conditioning on both endpoint slices. This specifies \(\Psi_m\). The transition on gauge-invariant functions agrees with \(\mathsf P\) of §17, so the expression defining \(B_{i,m}\) is unchanged. Then for every \(m\ge1\),
\[
       0\le B_{i,m}\le (1-r_i^{2m})m_{4,i},\qquad
       |k_i-k_0|^2\le \frac{D^2}{m}\,r_i^{-2m}\Psi_m B_{i,m}.
                                                                    \tag{CC}
\]
For the proof differentiate the normalized transition at fixed starting slice. If \(a(x)=\partial_\beta\log\Omega(x)\), the log score of the \(m\)-step path conditional on its start is
\[
                  M=-H_m-m\phi'+a(x_m)-a(x_0).
\]
Differentiability here follows from the isolated simple eigenvalue by the local resolvent projection and from the continuous integral eigen-equation, also for the second derivative. At each finite box the minimum of \(\Omega\) is positive. The conditional mean of \(M\) is zero. Twice differentiating the normalized integral and then averaging the start under \(\nu\) shows \(\mathbb E_\nu M^2=m\phi''\), since the derivative of the endpoint difference has zero stationary mean. Project \(M\) onto its endpoints. The projected score has second moment \(m\Psi_m\), remains conditionally centered given \(x_0\), and hence \(\Psi_m\ge0\). Its pairing with \(F(x_0)F(x_m)\) is
\(m r_i^m(k_i-k_0)/D\). Indeed the endpoint difference is antisymmetric under reversal. Insertion in the \(m\) steps gives the same derivative diagonal each time by the eigen-equation, including at a multiple eigenvalue. Subtract \(r_i^m F(x_0)^2\) from that product in the pairing. The squared norm of the remaining test is \(B_{i,m}\) by conditioning on the initial slice. Contraction gives the upper bound on \(B_{i,m}\) and Cauchy–Schwarz proves (CC). No estimate of a derivative of the excited eigenvector is needed.

The actual kernel comparison in this bound can be made independently of the companions. For \(R'\le\min(m/8,\sqrt{\beta},D/8)\) sufficiently large, the block proof of (U2),(U3) inside this interval gives
\[
 0\le\Psi_m\le \phi''-\frac{(2D)^3}{\beta^2}
          \max\!\left(0,\frac92-C\big((R')^{-1/2}
                          +R'/\sqrt{\beta}+R'/m+R'/D\big)\right).    \tag{CD}
\]
In detail the interior cubes omit a fraction \(O(R'/m+R'/D)\), the cutoffs and tree changes fix the endpoints, and the same two integrations by parts pair the conditional fluctuation with the sum of cube divergences. Their mean derivative and second moment have coefficients \(9/\beta\) and 18 per covered site with the errors of (U2),(U3). Those fixed-cube moment estimates apply to the stationary vacuum by taking the long-time limit at fixed spatial section in (A).

**Scope of (CD).** The conditional path density given the start is the product of the individual Wilson factors including the time links and the two spatial halves, times \(\Omega(x_m)/(\lambda_0^m\Omega(x_0))\). It integrates to one. The test fields in (U2),(U3) are interior changes at fixed physical endpoint slices, with no condition on the time links. Fixing unprojected endpoint representatives in temporal gauge can constrain the accumulated time gauge. I have not identified those two conditional variances. The one-coordinate tilt in (AE) uses the unprojected chain.

Take \(m_i=\lfloor D/(1+x_i)\rfloor\) on the retained spectrum, or minimize (CC) over integers if the actual variances are known. Uniformly on this spectrum \(D/m_i\le 2(1+x_i)\) for sufficiently large \(D\), and \(r_i^{-2m_i}\le e^2\). The actual new squared price and a sufficient simplification are
\[
 \begin{split}
 K_{\rm block}^2
 &=\frac{D^2}{w^2s}\sum_{0<x_i\le h}
        \frac{e^{-x_i}}{m_i}\,r_i^{-2m_i}\Psi_{m_i} B_{i,m_i}\\
 &\le \frac{2e^2 D}{w^2}\,
   \left(\sup_{m\ge\lfloor D/(1+h)\rfloor}\Psi_m\right)
   \underbrace{\frac1s\sum_{0<x_i\le h} e^{-x_i}(1+x_i)m_{4,i}}_{\mathcal M_h}.
                                                                    \tag{CE}
 \end{split}
\]
The same \(m_i\) applies throughout each repeated block, with real vectors resolving the derivative. This uses (CC) on the physical paths. It does not assume that \(\mathcal M_h\) is controlled by the thermal trace. For a bounded-coupling traversal \(I\), a sufficient squared mean price is
\[
     \frac{2e^2D}{u^2 |I|}\sup_I\mathcal M_h\,
                       [\phi'(a_1)-\phi'(a_0)]
       \ \le\ \frac{4e^2D E}{u^2 |I|}\,\mu(a_0)\sup_I\mathcal M_h ,
\]
by (K). At large \(a_0\), take \(R'\) of order \(\beta^{1/3}\) in (CD). The bound \(R'/m=O_{u,b}(\beta^{-1/6})\) holds uniformly for the range in (CE) by (R4), since \(D^{-1}\beta^{1/2}(1+b\log D)\) stays bounded. The stationary limit of (Y2) gives \(-\phi'/(2D)^3=9/(2\beta)+O(J^8\beta^{-49/32})\). It follows by taking the original time period to infinity keeping the spatial sides and averaging the local costs. The constants in that proof are uniform once the cube fits. Thus the analogue of (Z6) is
\[
   \frac{C_{u,b}\mathcal V}{u^2}\sup_I\mathcal M_h
      \left(\frac{a_0^{-1/6}}{a_0 a_1}
      +\frac{(1+\log a_0)^8}{|I|a_0^{49/32}}\right).                 \tag{CF}
\]
For the integrated measurement (5) use the larger cutoff \(h+\log4\) throughout on the upper side, replacing \(1/u^2\) by a bound accounting for the variation of \(w^2s\) as in (Q), and including the additive error on the integral. For direct integration of the actual restricted moment this change is unnecessary. In either use (CE)–(CF) alone do not pay the omitted levels.

In particular if the candidate scalar has bounded \(x_i,m_{4,i}\), speed at least \(c\sqrt D\) requires \(\Psi_{m_i}\ge c'>0\), with constants depending on the candidate bounds. This follows from (CC) since \(m_i\) is of order \(D\). Its interval requirement is at least \(c'|I|\) on the integral of the supremum. At \(a_0\asymp\log D,\ |I|\asymp D^{-1/2}\), even the endpoint uncertainty allowed for that integral is of order \(D^3(1+\log\log D)^8/(\log D)^{49/32}\). At bounded coupling the allowed scale is \(D^3\). Thus neither a finite companion count nor bounded fourth moments suffice in these estimates. The subtracted leading heat capacity is much larger than the signal sought, and simply setting the error in (CD) or the endpoint uncertainty to zero would change the result.


## 20. Kernel scope and records of the continuation

**CHECKED by the Lean 4.36.0 kernel, finite computations only.** In ym4d-R-2585/ I used the unchanged run.zsh of §11, the same specified toolchain, single job and memory setting. I verified the new sources against the job snapshots, the exit files (all zero), empty inventory diagnostics, and counts of theorems, axiom commands and log lines. The preflights in preflight.log recorded 78%, 79%, 79%, 79%, 79% free and zero other Lean or Lake processes. There are 37 new theorem receipts. The failed R02 from the first pass remains a failure as recorded in §11. The old numerical guides were read and not repeated. No new numerical estimate is used.

* R05, Soft.lean, covers the conditional quadratic, gradient and covariance arithmetic, factors and powers in the small test. It does not certify a Gaussian or Wilson integral.
* R06, Projected.lean, covers the square completion, update and pinched trace algebra, return-moment arithmetic, even shifts and constants in §14.
* R07, LocalWard.lean, covers the alternating contractions, interchange permutations and signs, scalar telescoping, half factor and exponent comparisons in §15. The path, smoothness, probability and moment estimates are written proofs.
* R08, Costs.lean, covers the metric square completion, radial centering, four-term inequality, fiber cancellation, skew identity, spherical and exponent arithmetic and support in §§16–18. For radius the theorem uses \(32R\le D\), as one may assume eventually by (R4). The comment giving 16 is not the theorem's hypothesis.
* R09, Companions.lean, covers the scalar fourth-power identity, companion projection arithmetic, conditional centering, floor and exponent costs and a further check of the diagonal count in (X4). Indeed in \(M M_i\) there are six return paths, six doubled transverse directions, twelve endpoints using \(i\) and a transverse step with one order, and twelve endpoints using different transverse directions with both orders. The diagonal 54 and these entries give the slightly sharper 2982 instead of the upper bound 3000. Thus the linear coefficient in (X4) is actually \(-31\). The written estimates use only the weaker upper bound. As in §11 scalar polynomial identities over integers are checked after clearing denominators, with the real identities obtained by expansion. No analytic continuation, spectral or thermodynamic claim is kernel certified.

**Verbatim axiom output, in job order.**


**R05.**

~~~text
'R2585Soft.pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Soft.dissipation' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Soft.overlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Soft.factors' does not depend on any axioms
'R2585Soft.exponents' depends on axioms: [propext]
~~~

**R06.**

~~~text
'R2585Projected.complete' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Projected.product' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Projected.deficit' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Projected.coefficients' does not depend on any axioms
'R2585Projected.moments' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Projected.evens' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Projected.denominators' does not depend on any axioms
~~~

**R07.**

~~~text
'R2585Local.zeroTrace' depends on axioms: [propext]
'R2585Local.alternate' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Local.interchanges' does not depend on any axioms
'R2585Local.sixfaces' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Local.squares' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Local.half' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Local.scales' does not depend on any axioms
'R2585Local.rate' does not depend on any axioms
~~~

**R08.**

~~~text
'R2585Costs.projection' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Costs.absorption' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Costs.radial' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Costs.four' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Costs.fiber' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Costs.skew' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Costs.spherical' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Costs.receipts' does not depend on any axioms
'R2585Costs.radius' depends on axioms: [propext, Quot.sound]
'R2585Costs.dyad' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**R09.**

~~~text
'R2585Companions.one_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Companions.residual' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Companions.companion' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Companions.centered' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2585Companions.step_size' depends on axioms: [propext, Quot.sound]
'R2585Companions.prices' does not depend on any axioms
'R2585Companions.endpoints' does not depend on any axioms
~~~

## 21. Final cost and decision under PLAN §3

**PROVED as deductions from the written estimates, pending C.** Use the full dyadic family, all hits and all multiplicities of §12. In particular the statements apply at \(\beta_D(21)\), \(u=18,\gamma=3/2\), and every fixed \(b>0\) at sufficiently large \(D\) (the starting size can depend on \(b\)). The window range used for transport is \(1<\gamma<2,\ (2-\gamma)u\ge\log5041\), by the checked Theorem S. Here is how to use the best upper prices obtained in this return.

1. For the full spectrum take the minimum in §12 augmented by (Y1), (Z5), and (V2) with (Z4) or (BE) and its complementary cost at their stated scopes. The unconditional explicit **order** at large \(\beta\) is at most
\[
   \frac{C(1+s)\mathcal V}{w\sqrt s}
   \min\left\{\frac{(1+\log\beta)^2}{\beta^{3/2}},
             \frac{(1+\log\beta)^8}{\beta^{49/32}}\right\}.
\]
The prefactor of the first term may also be changed as in (N1) with the corresponding moment constants. Use the small-coupling bounds of §12 elsewhere. The powers do not give numerical values of the absolute constants. In particular they do not imply a small cost at moderate couplings.
2. For a sharper restricted price, on each retained level take the smallest of the bounds on \(|k_i-k_0|\) in §4.2, (AA) and the square root of (CC), with the latter minimized over available \(m\). Square, weight, sum over all copies, take the root and divide by \(w\sqrt s\). One can include (26) at its stated scope and take the minimum with every full price. In the absence of amplitude or variance data retain the unconditional bounds. Neither the upper envelope nor its infimum over permissible choices has been identified with the actual optimum. There is no justified size-independent numerical \(K\) here.
3. On a traversal the mean square may use (Q), (Q2), (U4), (Z6), (CF) for the restricted part, or the average of the squared pointwise minimum with its stated data. In particular the \(1/|I|\) loss in (Z6),(CF) is present. When using (5) to upper bound the measurement for (10), a uniform version valid for any of the restricted integral estimates is to use cutoff \(h+\log4\), multiply the resulting normalized integral bound by \(\max_{z\in[u,\gamma u]} z^2e^{-z}/\min_{z\in[u,\gamma u]} z^2e^{-z}\), and add \(C_{u,\gamma}(1+|I|)D^{-a}\) on the integral for fixed \(a>0\). Direct integration of a proved full rate needs no measurement approximation. All error claims for a credited step would have to be uniform on its fast traversals.

**PROVED — implications for (O), without importing X or H.** A constant full price would spend just \(K\); a restricted one spends \(K+K_{\rm tail}\) even if the approximation cost in (5) vanishes. For a common usable lower density \(q\), the available total price must be strictly below
\[
             \frac{3\pi^2}{11}\,\frac{q(1+\alpha)\log\gamma}{\log 2}
\]
in the specified calendar. For the example window the logarithm in the numerator is \(\log(3/2)\). Use \(q=1\) for all sizes. In the strip version keep **the same** usable set for both payments, count only earlier usable indices in \(g_j\), cover entry from the first credited step or prove a shifted entry, and cover the whole intersection with \([g_j\ell,(g_j+1)\ell]\). One needs \((K+K_{\rm tail})\ell<\log\gamma\) and \(\kappa\log2/(q'\ell)<1+\alpha\) for some \(q'<q\), at that very strip choice, as at PLAN:627–646. For example, (Y14) alone guarantees from (13) only a width of order at least \(D^{-4}(\log D)^{49/32}/(1+\log\log D)^8\) on such a logarithmic traversal, up to fixed constants. The integrated estimate still allows a width of order \(D^{-1/2}\). No overlap at any fixed finite \(\alpha\) follows from the proved size orders. This failure of an upper bound to certify slack is not a lower bound on the actual price.

**ARGUED — discrimination and stopping case.** The original tests in §12 still apply. At coexistence a second phase can have small thermal mass yet sample different slice densities, so the unpaid \(p_a\) in (S5), the \(d_i\) in (AA), or the fourth moments in (CE) cannot be suppressed by the vacuum concentration proof. The hard phase constraint also removes the connected positive one-link law used in (AE)–(AF). At a finite-coupling Coulomb closing, even an ordinary broad level is dangerous. The high-coupling comparison (BA) need not apply there and neither (CB) nor (CD) gives the uniform bound on its speed. The nonabelian commutators in (Y8)–(Y12) and the dimension and normalization of the radial derivative in §18 enter before the remaining large-distance estimate. No separation from compact U(1) at that last estimate has been shown. Free radiation can lack entry at rank one. A hidden bath can evade the restricted sum and fail at the positive tail in (13), including when all the retained state tests are cheap. The Gaussian convolution, the six-staple radial law, and (AB) with the defining Bessel multiplier are specific steps that cannot be transferred just from the checked TWIN hypotheses. No new obstruction is used to reject any line.

The surviving case is a level with bounded \(x_i\) comparable to \(w\), a fixed positive fraction of \(s\) with room for the companion in (CB), appreciable \(d_i\), possibly bounded \(m_{4,i}\), and \(|k_i-k_0|\gtrsim\sqrt D\) over a width comparable to \(D^{-1/2}\). It can fit the ordinary part of (S5) by itself. Its integrated squared cost would grow at least as \(\sqrt D\). It cannot be a pure real sign change on the Wilson slice. The actual one-link and companion calculations leave it possible as a change of density. Its necessary signal in (Z5) at growing coupling, or (V2) more generally, and its order-one projected variance requirement in (CC) are both below the allowances proved here. The case is a conditional challenge to the estimates. It has **not** been exhibited or excluded on the Wilson family.

**CITED and ARGUED — job boundary.** PLAN:237, check 0:254–258 and FINISHED-SESSIONS=1. The reserved continuation has performed the conditional square completion, the sign test with the actual resampling law, the weaker metric and radial pairing, the direct local subtraction and the occupied-state tests. No further discriminating calculation is identified here that controls the remaining broad scalar. This is the surviving-case stop of rule 2, not a resource interruption or a claim of general impossibility. The author result is frozen for C. There is no K1, checked rejection, proved strict weakening on the retained family, change to either endpoint of FINISH.md:73, gap, or result on the base. No other job was launched, and no standing record, repository or external service was changed.

RESULT: Proved the full Wilson upper price (Y1), the traversal estimate (Z6), conditional force and occupied-state bounds including (AA), (BA), (CB) and (CC), pending independent review. The sharp gradient comparison fails by (X4). Neither a finite uniform K nor a Wilson counterexample was obtained. The first unpaid step is the low-frequency contribution of the remaining scalar in (Z5) or (V2) at the moving coupling, which can still accommodate a broad occupied level moving at order sqrt(D). No overlap in (O) is established.
