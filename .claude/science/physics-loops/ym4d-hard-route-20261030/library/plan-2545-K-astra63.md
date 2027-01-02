# K · 2549 · Conditional response of the prepared Wilson signal

**ARGUED · My proposed prompt in the spirit of David Brydges** (my choice of expert and my words).

> Use the exact conditional law to find which spatial modes the prepared observable can actually see. Test those modes on an independent field and a shared latent force first. A global mixing bound pays for irrelevant modes, and a diagonal estimate misses coherence. Keep the signed sum intact through conditioning, extract a quantitative gain on the Wilson law, and track it through the physical limits.

**ARGUED · Method selected on reading P.** Use the weighted Bochner identity in the two conditional Wilson slabs. Keep the fixed boundary term and localize the resulting vector fields in space and time. The plan's spectral test by itself leaves the occupied weight unknown.

**ARGUED · Question.** I would keep the Clay target. The ambiguity most relevant here is how to identify a surviving, nonconstant continuum observable and how strongly one must control its energy. I would ask first what part of the conditional response can actually spend the retention of this observable at one physical duration. Sublinear cost at arbitrarily large duration is worth pursuing insofar as it answers that question. A result for this interface and this group can test the route, but by itself cannot establish the existence or the spectral assertion for all compact simple groups. I see no owner dependency for this test.

**PROVED below · author only.** K remains open. The local price in (K9)–(K17) controls a band down to a dimensionless exterior rate tending to zero on the matched mesh. In (K18)–(K19) the only unpaid terms are a still slower part of the full centered force and an intermediate part using only exceptional links. The exception probability is small per specified link. Its weight under the prepared direction is unknown. These are statements about the conditional law, with no new physical mass bound.

**Scope.** Staged lane at 453567db4 as identified in the footer. Paths below starting with L are relative to `.claude/science/physics-loops/ym4d-hard-route-20261030`. P denotes L/library/next-plan-2545-astra63.md and C its companion next-plan-2545-astra63-check.md. I use no return from V and no new arguments of earlier checkers.

## 1 · Cheap test registered before the estimate

**ARGUED · Failure criteria.** Compare independent hidden labels with one common label in a smooth product channel. Keep every one-link likelihood the same. Use the genuine *posterior* centering and a spatial resolvent direction, and integrate. A different-link charge in the independent case breaks the accounting. An unbounded ratio of joint to diagonal expenditure in the common case rules out deleting the different-link term on the strength of the local bounds, even under integration. Test also whether the small resolvent coefficient necessarily suppresses that excess. No model failure outside the matched Wilson class is a refutation of K. The rule for the run is P:229–239, including one main attack and at most one narrower attempt, with obstruction work kept near a fifth.

### PROVED · result of the test, outside the Wilson class

Use d real links. Given fair latent signs, observe independent normals of unit variance and means equal to their signs. Use the precision version of (2), so \(D_i=1+M_{ii}\). With iid signs the posterior factorizes for every observation. All different-link terms vanish for every spatial test. With one common sign, writing \(s=\sum x_i\), the prediction of the sign is \(f=\tanh s\), the score residual at *every* link is sign minus f, and \(M_{il}=m(s)=\operatorname{sech}^2 s\) for all i,l. Thus both experiments have the same one-link channel, \(1\le D_i\le 2\), and even the same functional diagonal bound at a given posterior mean. The posterior means need not have the same distribution.

Here is a test against an integrated inference. Set
\[
 Z=\sqrt{2\pi d}\,e^{d/2},\qquad p(s)=Z^{-1}e^{-s^2/(2d)}\cosh s,\qquad c=d/Z.
\]
This is the common-sign sum density by completing the square. Write \(u=(A+c)^{-1}f\), \(v_i=D_i^{-1}\partial_i u\) and \(r=\langle f,Au\rangle\) in the weighted form sense. I claim
\[
 r\gtrsim 1,\qquad c\,{\bf E}v^\top Mv\gtrsim d,\qquad
 c\,{\bf E}\sum_i M_{ii}v_i^2\le 1 .
 \tag{K1}
\]
Constants are independent of d for large d. Thus even the small factor \(a=c/\rho\) would not give bounded joint price per normalized row. The sign signal has norm squared tending to one.

Indeed define an auxiliary flux, the same in all coordinates,
\[
 w_i(s)=\frac{1}{d p(s)}\int_s^\infty f(q)p(q)\,dq .
\]
Its weighted divergence adjoint is f by differentiating, since the sum of the full log-density derivatives is \(d(\log p)'(s)\). On \(|s|\le d\), \(1/p(s)\le 2 Z e^{-|s|/2}\). Outside, by symmetry it suffices to take \(s\ge d\), where \(p(s+z)/p(s)\le e^{-z^2/(2d)}\) for \(z\ge0\). Consequently \({\bf E}\sum_i D_i w_i^2\lesssim Z/d+1\) by integrating \(1/p\) on the first region and using \(|w_i|\lesssim 1/\sqrt d\) elsewhere. These bounds also put w in the divergence domain, by compactly supported testing and form closure. Pair \(f=Au+cu\) with f, integrating the u term against that divergence. Cauchy in two summands gives
\[
 \|f\|^4\le r\big(\|f\|^2+c{\bf E}w^\top D w\big),\qquad
 r=\|Au\|^2+c{\bf E}v^\top Dv\le\|f\|^2.
\]
But \({\bf E}m\lesssim 1/Z\) by integrating the hyperbolic secant, so \(\|f\|^2=1-{\bf E}m\to1\). Finally \(r={\bf E}[m\sum_i v_i]\), whence \(r^2\le {\bf E}m\cdot {\bf E}[v^\top Mv]\). This proves (K1). In fact \(v_i\) are equal since the orthogonal Gaussian coordinates perpendicular to the sum are independent of s, and projection onto s alone lowers the resolvent variational energy by Jensen, including its scalar D weight. Hence the diagonal price times c is also bounded below, and the joint/diagonal ratio is exactly d. The iid test can be put at the same integrated diagonal expenditure by scaling its signal, e.g. a nonconstant one-coordinate posterior (positive expenditure by positivity of m and nonzero gradient of its resolvent). Its different-link price remains zero. That last rescaling makes no assertion of equal signal norms.

**ARGUED · implication.** A rare ambiguous posterior can carry the gradients. Even using a prediction as the data for the resolvent does not by itself rule this out. This is a one-row test, with no Wilson realization and no claim about a whole time sequence. In particular d here is free, not the physical link count.

## 2 · Main attack on the actual law

**CITED · inputs and quantifiers.** I take P:24–72, 92–100, 259–329 and the clearance C:465–475 at their stated scopes. In particular take one and the same matched defining SU(2) witness, periods, refinement, character, representatives and approximants. In the staged `_releases/OpenAI-YM-20261104/lean/YangMills/` directory see WilsonLattice.lean:20–57, PerturbativeMatching.lean:44–53, CutoffTrajectory.lean:30–39 and LatticeFields.lean:50–55. These give the once-per-plane density, even circumference, and, as hypotheses,
\(\beta/\log(1/a)\to 2b_0>0\) uniformly in the period, with \(b_0\) the coefficient there. No base replay. The estimates below are first on the actual finite probability law, for every sufficiently fine and large torus, with no infinite-chain substitution. They do not need matching for the finite inequalities.

Use the curl mark at \(t/2\) with the whole fixed train of P:39 at every row. In P's notation \(f_j={\bf E}(Q\mid X_j,R)\), \(S_j=\|f_j\|^2\), \(c=\rho a\), \(n=\lfloor T/a\rfloor\), \(u=(A+c)^{-1} f_j\), \(v=D^{-1}\nabla u\), \(h=Au\), \(r_j=\langle f_j,h\rangle\), \(B=\sum_{j<n}r_j/(nS_0)\). Use the product round metric. Always sum real components separately. I use
\[
 c{\bf E}v^\top Dv=r_j-\|h\|^2,\qquad 0\le B\le 1
\]
from P:263–269,310–315. The star order from the inside is mesh at fixed period, refined period, train spacing, localization by polynomial squared weights at the character, then spatial difference. The next limits are \(t\to\infty\) at fixed T, then \(T\to\infty\), with \(\rho>0\) fixed. For the one-duration option omit the last limit. No joint sequence replaces this order.

### PROVED · a pointwise reserve in the diagonal

Freeze \(x=X_j,R\). Work on each of the two arcs starting at x and running to R, of lengths \(L+j,L-j\), eventually both at least three. Conditional on the cuts these arcs are independent by P:263–269. Denote conditional integration by \(\mu\), with subscripts for arcs when needed. On each arc transport all interior spatial links to the frame at x along the vertical lines. Denote the resulting spatial rows by \(Y_k,\ 1\le k\le m-1\) on an arc of length m, and put \(Y_0=x\). The last row \(Y_m\) is R transformed by one free SU(2) variable at each site, the product of successive time links along the line, using inverses for a reversed arc. Indeed, change variables from the time links to their successive partial products, which preserves Haar by successive translations. Conditional on these products the changes of spatial links preserve Haar as well. The intermediate products drop out by cancellation around plaquettes. The remaining measure on the interior rows and last site variables has log density, up to a constant,
\[
  \beta\sum_{k=1}^{m-1}\sum_{p\ {\rm spatial}}\operatorname{Re} P_{kp}
       +\beta\sum_{k=0}^{m-1}\sum_i Y_{ki}\cdot Y_{k+1,i}.
 \tag{K2}
\]
Here real part is quaternion scalar part, i.e. half the real defining trace. This uses no identification of the two terminal gauge frames. The changes of variables do not depend on x. For any frozen tangent vector v define the **one-arc** scalar
\[
 F_v=\beta\sum_i v_i\cdot(Y_{1i}-\mu Y_{1i}).
\]
P's score contracted with v is the sum of these two centered scalars. In particular its full conditional second moment is the sum of the two variances. Spatial plaquettes at x cancel in the score.

For a unit vector \(e\perp x_i\), rotate \(Y_{1i}\) in the ambient plane of \(x_i,e\), with generator J sending \(x_i\) to e and e to \(-x_i\). Its Haar divergence vanishes. Let \(\ell\) be the log density (K2) and \(q_i=x_i\cdot\mu Y_{1i}\). Integration by parts gives
\[
 \mu[(J\ell)^2]=-\mu[J^2\ell]\le 6\beta,\qquad
 \mu[(e\cdot(Y_{1i}-\mu Y_{1i}))J\ell]=-q_i .
\]
Each of the six incident terms is linear in this unit quaternion with coefficient of length \(\beta\), and the plane rotation squared is minus an orthogonal projection. Thus the variance in the e direction of the arc force is at least \(\beta q_i^2/6\). In P:271–289, \(D_i\) equals \(I+M_{ii}\) plus the conditional sum of \(\beta(1-\operatorname{Re}P)\,I\) over the six plaquettes at the cut link. Keep just the two temporal deficits and use independence of the arcs. Each contributes, including its variance,
\[
 \beta(1-q_i+q_i^2/6)\ \ge\ \beta/6
 \quad\text{since}\quad 1-q+q^2/6-1/6=(1-q)(5-q)/6 .
\]
Consequently
\[
 \boxed{D_i\succeq(1+\beta/3)I,\qquad
 \frac{a}{nS_0}\sum_{j<n}{\bf E}\,\beta |v|^2\le 3B/\rho.}
 \tag{K3}
\]
This bound spends neither a typical-plaquette assumption nor independence of the links within one arc. It applies to the adaptive v in (3). A loss of another bare factor in the next step would still be dangerous.

### PROVED · paying for a signed simultaneous change

Keep x,R,v frozen on one arc. The following operator acts only on the **conditional exterior**, including its remaining last site variables. It is different from A and from the operator in P:(18). In \(L^2(\mu)\) write \(d_\beta=\beta^{-1/2}d\) for exterior differentiation on functions and differential forms, \(\delta_\beta\) for its weighted adjoint. Identify vector fields with one-forms. Use the quadratic form
\[
 {\cal W}(w)=\|\delta_\beta w\|^2+\|d_\beta w\|^2
 =\beta^{-1}\|\nabla w\|^2+(2/\beta)\|w\|^2+
    \int \nabla^2(-\ell/\beta)[w,w]\,d\mu .
 \tag{K4}
\]
The two-form norm uses unordered pairs. For the identity, in an orthonormal normal frame expand the antisymmetric derivative square as the full derivative square minus the integral of \(\sum_{ab}\nabla_a w_b\nabla_b w_a\). Integrate one derivative in that cross term and in \(\|\operatorname{div}w+w\cdot\nabla\ell\|^2\). The second derivatives on w cancel up to the Ricci commutator, giving \(+\operatorname{Ric}(w,w)\), the first derivatives with a factor of \(\nabla\ell\) cancel and differentiating that factor gives \(-\nabla^2\ell[w,w]\). Each unit three-sphere has Ricci tensor twice the metric by the Gauss formula. This proves (K4) on smooth fields and then on the form closure.

For any smooth mean-zero scalar F,
\[
 \|F\|^2=\sup_w \{2\langle d_\beta F,w\rangle-{\cal W}(w)\}.
 \tag{K5}
\]
Indeed complete the square in \(\delta_\beta w-F\). Equality is achieved by \(w=d_\beta(\delta_\beta d_\beta)^{-1}F\) on the centered space. Here and below all elliptic arguments are at fixed cutoff. The density is smooth, positive and bounded above and below there. The scalar form on centered functions is coercive by compactness of the Sobolev embedding into \(L^2\) and connectedness (a normalized zero-gradient limit would be a centered constant). The form solution is smooth by elliptic regularity. Likewise the only zero of (K4) is zero. A weak null field is smooth by ellipticity, closed by the first expression, hence exact by path integration on a simply connected product of three-spheres, and then vanishes by the adjoint equation. No uniform scalar or one-form gap is used.

The comparison below leaves the whole time derivative on fields, including the Dirichlet end at x. Construct a nonnegative multiplication operator U as follows, with Hessians in units of \(-\ell/\beta\).

* For the temporal edges \(0\le k<m-1\) add \(1-Y_{ki}\cdot Y_{k+1,i}\) on both incident free components. With the fixed component \(w_0=0\) this makes the temporal Hessian exactly \(|w_{ki}-w_{k+1,i}|^2\) in the common ambient \(\mathbb R^4\). Indeed the accelerations along the spherical geodesics are minus squared speeds times positions and the cross term is \(-2 w_{ki}\cdot w_{k+1,i}\).
* For each spatial plaquette add the negative part of its own Hessian (absolute value of its negative eigenvalues, zero on the rest), embedded in its four slots. Its norm is at most \(4(-\operatorname{Re}P)_++3|\operatorname{Im}P|\). To see this, move the four geodesic increments to the left of the product using conjugations, writing \(\prod_\alpha \exp(t b_\alpha)P\) in the order around the plaquette. Inversion only changes signs and frames. The imaginary quaternions \(b_\alpha\) have lengths the four speeds. The second derivative of the negative real part is
\[
 \operatorname{Re}P\,|\textstyle\sum b_\alpha|^2+
  2\operatorname{Im}P\cdot\sum_{\alpha<\gamma} b_\alpha\times b_\gamma .
\]
Use Cauchy and twice-product bounds. In particular the needed correction vanishes at a flat plaquette.
* At the last seam, for each term involving \(Y_{m-1,i}\) and two terminal site variables add the negative part of its Hessian in those three slots. The same argument with three moving factors gives norm at most \(3(-\operatorname{Re}P)_++2|\operatorname{Im}P|\). No right Dirichlet condition is imposed on a dynamical endpoint.

Thus U is bounded at every stage, even by a numerical constant independent of volume and \(\beta\) by bounded incidence. It is local in the components of w. Define \({\cal H}={\cal W}+U\), writing an operator also for its form. In particular
\[
 {\cal H}(w)\ \ge\ \beta^{-1}\|\nabla w\|^2+(2/\beta)\|w\|^2+
 \sum_{k=0}^{m-2}\|w_{k+1}-w_k\|^2 .
 \tag{K6}
\]
All layer norms include the conditional integral and sum over spatial links. This is a lower bound for the comparison, not an assumed convexity of the Wilson action.

Set \(b=d_\beta F_v\), supported on layer 1 with entries \(\sqrt\beta\,\Pi_{Y_{1i}}v_i\) (orthogonal tangent projection). In the form Hilbert space of \({\cal H}\) let
\[
 p_v={\cal H}^{-1}b,\qquad
 (w,Jz)_{\cal H}=\langle w,Uz\rangle .
\]
Here J is local to this display and what follows. It is a positive compact contraction by (K6), compact embedding and boundedness of U. Eigenvalue 1 is impossible by the null-field argument following (K5). Its distance to 1 is allowed to shrink arbitrarily with cutoff or with the fixed data. Write \(d\sigma_v(q)\) for its spectral measure in \(p_v\), including zero. By the first edge of (K6),
\[
 \|p_v\|_{\cal H}^2=\int d\sigma_v\ \le\ \beta |v|^2,\qquad
 \mu F_v^2=\int_{[0,1)}\frac{d\sigma_v(q)}{1-q}.
 \tag{K7}
\]
Indeed \(|\langle b,w\rangle|\le\sqrt\beta |v|\,\|w_1\|\). Apply (K5) and optimize in the \({\cal H}\) inner product with quadratic term \(I-J\). No derivative of v occurs. Spectral expressions can be integrated in x,R, for instance by identifying the fixed-cut Sobolev spaces through the common underlying manifolds, using continuous forms at fixed cutoff and approximating the interval indicators by bounded continuous functions converging pointwise. No uniform spectral separation is required.

**PROVED · resulting price.** Use the integration convention
\[
 [G]=\frac{a}{nS_0}\sum_{0\le j<n}\sum_{\rm components}
       {\bf E}_{x,R}\sum_{\rm arcs}G .
\]
Let \(P_{\rm all}=[\mu F_v^2]\), \(D_{\rm paid}=a\sum_{j<n}{\bf E}\sum_i v_i^\top M_{ii}v_i/(n S_0)\) including components, and
\[
 R_\delta=\left[\int_{1-q<\delta}\frac{d\sigma_v(q)}{1-q}\right]\quad(0<\delta\le1).
\]
Equations (K3),(K7) and P:(11),(14) give
\[
 \boxed{\quad K=(P_{\rm all}-D_{\rm paid})_+,\qquad
 0\le D_{\rm paid}\le B/\rho,\qquad
 R_\delta-B/\rho\le K\le R_\delta+6B/(\rho\delta).\quad}
 \tag{K8}
\]
For the upper bound one can subtract \(D_{\rm paid}\) inside a final positive part. There is exactly one positive part in the identity. In particular the paid sector includes arbitrary distances, both sides of the cut, and even a strength approaching full cancellation of (K6) in the sense \(q\le1-\delta\). This is a bound on the signed quadratic sum, **not** a bound on \(\sum_{i\ne l}|v_i^\top M_{il}v_l|\). P:329 still pays the latter on degree d sets by \(dB/\rho\).

Take, for instance, \(\delta=(1+\rho T)^{-1/2}\). The upper error in \(K/T\) vanishes in the required order, uniformly even in the inner variables. Thus only modes satisfying \({\cal W}(w)<\delta{\cal H}(w)\) in the indicated spectral subspace can cost a nonvanishing tail price. This conclusion uses \({\cal W}\ge0\), the local plaquette calculation and the kinetic trace in (K6). It would not follow from the diagonal bound alone. Still, small \(R_\delta/T\) at that choice is equivalent to the remaining target by (K8). A spectral change of variables by itself earns no closure. I next try to pay the contribution near 1.

## 3 · One narrower attempt · how far can the cancellation act?

**ARGUED · choice of test.** Test whether the unpriced modes can convey the joint gain across many spatial boxes even when the rate of spatial variation in the exterior is appreciable. The radius in the next result is free. Two useful readings are a fixed *physical* radius and a growing number of steps on which a local flatness test has very small failure probability. The latter requires an explicit allowance for bias by v.

### PROVED · localization with a squared-length threshold

On the same conditional arc set \({\cal L}_e=\delta_\beta d_\beta\) on scalars. This is a device for differentiating all the free exterior coordinates of (K2), including the last site variables, at fixed x,R. Its eigenvalues are dimensionless. It is not time evolution or the operator in P:(3). Let r be an even integer at least two, with \(r+2<m\) and \(4r\) less than the spatial side in steps. Set
\[
 \gamma=r^{-2},\quad \theta=449\gamma,\quad
 P_{<}=[\|1_{(0,\theta)}({\cal L}_e)F_v\|^2],\qquad P_{\ge}=P_{\rm all}-P_{<}.
\]
Changing the threshold to include equality on the low side also works. In particular \(P_{<}\) has **no inverse eigenvalue** in its definition.

Index spatial links by their base sites and directions. For each spatial site z use the hat \(\phi_z(i)=(1-\operatorname{dist}_\infty(i,z)/r)_+\) in periodic steps and normalize pointwise to \(\tau_z(i)=\phi_z(i)/(\sum_y\phi_y(i)^2)^{1/2}\). The denominator is constant by translation and its square is at least \(r^3/4\) by the cube of radius \(r/2\). For two base sites at most one step apart in this metric,
\[
 \sum_z|\tau_z(i)-\tau_z(l)|^2\le 64/r^2.
\]
Indeed the union of the two supports has at most \(2(2r)^3\) sites and the raw differences are at most \(1/r\). Put \(v_z=\tau_z v\), so \(\sum_z|v_z|^2=|v|^2\).

Let \(\Omega_z\) contain just the spatial slots in layers 1 through r on the support of this hat. In each box freeze **all** other slots of the arc. Denote by \(\mu_z\) the resulting conditional law and by \({\cal W}_z\) its (K4) operator, with only the box coordinates differentiated. Let \(F_z=F_{v_z}\), let \(b_z=d_{\beta,z}F_z\) involve just these derivatives, and put
\[
 Y_z=\langle b_z,({\cal W}_z+\gamma I)^{-1} b_z\rangle_{\mu_z},\qquad
 P_{\rm box}=\left[\sum_z\mu Y_z\right].
\]
The outside integral is over the actual conditional environment. These are massive (positively shifted) local quantities. In particular \(Y_z\le\operatorname{Var}_{\mu_z}(F_z)\) by (K5), since constants do not matter. The shift is retained below. Then
\[
 \boxed{\qquad P_{\ge}\le 2 P_{\rm box}.\qquad}
 \tag{K9}
\]

**Proof.** Partition **vector components** of w, without cutting up its dependence on the configuration. In layer k put \(\chi_z=\tau_z\cos t_k,\ \chi_*=\sin t_k\) where \(t_k=(\pi/2)\min((k-1)/r,1)\). On the terminal site variables only \(\chi_*=1\) is active. The squares sum to one. The spatial squared difference sum on incident slots is at most \(64/r^2\), the temporal one at most \(4/r^2\) by the chord bound, and the seam difference is zero.

In (K4) derivatives of these component multipliers vanish and the product connection preserves slots. For an unordered pair of distinct interacting slots \(i,l\), each mixed Hessian term changes in the sum of the localized forms by
\[
 -\sum_\alpha(\chi_\alpha(i)-\chi_\alpha(l))^2
       \langle w_i,(\nabla^2(-\ell/\beta))_{il} w_l\rangle
\]
with integration understood. A mixed block **per plaquette occurrence** has norm at most one, by inserting the two tangent quaternions in the product, including inverses. Each relevant slot has at most \(4\cdot3+2=14\) partners counted with multiplicity. The last seam need not be counted. The twice-product bound therefore gives
\[
 \sum_{\alpha=z,*}{\cal W}(\chi_\alpha w)
       \le {\cal W}(w)+448\gamma\|w\|^2 .
\]
Dropping the star term is allowed by (K4). For the other terms, restricting derivatives to \(\Omega_z\) only decreases the covariant derivative square. The potential and Ricci terms coincide on the supported fields with those of the conditional form. Hence
\[
 \sum_z\mu\big(({\cal W}_z+\gamma I)(\chi_z w)\big)
 \le {\cal W}(w)+449\gamma\|w\|^2 ,
 \tag{K10}
\]
where parentheses here mean quadratic forms. The support at layer 1 gives \(\langle b,w\rangle=\sum_z\mu\langle b_z,\chi_z w\rangle_{\mu_z}\). Cauchy with (K10) bounds its square by \(\sum_z\mu Y_z\) times the right side of (K10).

Choose \(g=1_{[\theta,\infty)}({\cal L}_e)F_v\) and \(w=d_\beta{\cal L}_e^{-1}g\). Now \(\langle b,w\rangle=\|g\|^2\), \({\cal W}(w)=\|g\|^2\) and \(\|w\|^2\le\|g\|^2/\theta\), by the spectral theorem and \(d^2=0\). This proves (K9), including zero g. For a second derivation of the last step, optimizing the bound over w shows
\[
 \big\langle F_v,\frac{{\cal L}_e}{{\cal L}_e+\theta}F_v\big\rangle
 \le\sum_z\mu Y_z .
\]
Indeed the optimizer for the quotient is proportional to \(d_\beta({\cal L}_e+\theta)^{-1}F_v\), by applying (K4) in its first form. The multiplier is at least one half above threshold.

**PROVED · intersection with the main estimate.** To relate the slow part to the actual cancellation in §2, take any \(0<\epsilon\le1\). The corresponding low g and w instead satisfy
\[
 \|w\|^2\ge\|g\|^2/\theta .
\]
Thus testing by this w alone would give the wrong direction for a spectral overlap bound. Use the following dual argument. In the \({\cal W}\) inner product decompose the representer \(w_F=d_\beta{\cal L}_e^{-1}F_v\) into \(w_{\rm near}\) on \(1-q<\epsilon\) and \(w_{\rm rest}\) on its complement. These are the J projections, orthogonal also for \({\cal W}\) since its form is \(I-J\) in \({\cal H}\). The first squared \({\cal W}\)-norm integrates to \(R_\epsilon\) by (K7). The second satisfies
\[
 \|w_{\rm rest}\|^2\le\frac{\beta}{2\epsilon}{\cal W}(w_{\rm rest}).
\]
Apply \(\delta_\beta\) and then the low scalar projection. On the first term use (K4). On the second the composite has operator norm at most \(\sqrt\theta\) from ordinary vector \(L^2\), by adjointness to the gradient of the low projection. Since \(\delta_\beta w_F=F_v\), the triangle inequality in the whole integrated space gives
\[
 \sqrt{P_{<}}\le\sqrt{R_\epsilon}
       +\sqrt{\frac{\beta\theta}{2\epsilon}}\sqrt{P_{\rm all}} .
 \tag{K11}
\]
No commutation of the two spectral resolutions is assumed. The coefficient is for the given finite mesh and period. In particular for \(\epsilon=2\beta\theta\le1\),
\[
 P_{\rm all}\le 4(P_{\rm box}+R_{2\beta\theta}).
 \tag{K12}
\]
Indeed squaring (K11) gives at most \(2R_{2\beta\theta}+P_{\rm all}/2\), then use (K9).

**PROVED · physical reading.** For any fixed physical length \(l>0\), round \(l/a\) down to an even r. The size conditions hold eventually in the ordered limits. The joint price of **all** correlations beyond what is allowed for inside the boxes in (K9) can be charged to scalar rates below \(449(a/l)^2(1+o(1))\). Alternatively (K12) charges the excess beyond four times the box price to relative form deficits \(1-q<898\beta(a/l)^2(1+o(1))\), which vanish even in the first limit. These are one-sided allowances for the full signed sum. They do not assert decay of each entry or an identity identifying the high-rate part with pairs inside boxes. The same statements apply to intermediate radii, including \(r\asymp a^{-\alpha}\) for \(0<\alpha<1\), with \((a/l)^2\) replaced by \(r^{-2}\). Large costs inside a shrinking physical region have not been excluded.

### PROVED · the local price and an explicit exception

The following estimate for \(P_{\rm box}\) does not contain any conditional covariance. Let \(E_z\) be the event that some plaquette touching a slot in \(\Omega_z\), including the incident temporal ones, has
\[
             |1-P|>1/(32 r^2)
\]
in quaternion distance. Write \(p_z(x,R)=\mu(E_z)\) on the arc. Define
\[
 e_z=\min\{r^2,r^3p_z(x,R)\},\qquad
 {\cal E}_r=\left[\beta\sum_z |v_z|^2 e_z\right].
\]
Then
\[
 \boxed{\quad P_{\rm box}\le 6B/\rho+1056{\cal E}_r,\qquad
 K\le P_{<}+12B/\rho+2112{\cal E}_r .\quad}
 \tag{K13}
\]
In particular no power of r multiplies the term independent of the exceptions. Even for arbitrary pins the crude bound here grows at most as \(r^2\), from the shift, in place of counting all the links in a spatial cube. The events are charged with the actual directions, without averaging the directions independently of the events.

**Proof.** Fix the outside of \(\Omega_z\). In that box let \(U_z\) be the compression of U to its slots. No last seam term is needed. It acts separately in each layer and \(0\le U_z\le32 I\) since there are four spatial incidences of norm at most seven and two temporal ones at most two. Off \(E_z\) the scalar parts are positive and the bound improves to \(14/(32r^2)\) by the plaquette calculation. Thus
\[
 V_z=(U_z-\gamma I/2)_+,\qquad
 0\le V_z\le32\,1_{E_z}I.
\]
Write \(D_0={\cal W}_z+\gamma I\), \(D_1=D_0+V_z\). The first is at least \(\gamma I\) by (K4) on the conditional product. In the second the difference \(U_z-V_z\) is absorbed by half the shift. The second therefore contains the full time derivative in (K6) with zeros on missing slots, nonnegative spatial terms in each layer, the configuration derivative square, and a strictly positive mass.

For \(p=D_1^{-1}b_z\), \(M=\sqrt\beta|v_z|\) (a scalar just in this proof), the first boundary term gives \(\langle b_z,p\rangle\le M^2\). In fact
\[
                  |p_k|\le M\quad\mu_z\text{-a.e. in each layer}.
 \tag{K14}
\]
The norm here is over all slots in that layer. Test the equation by \(w_k=(1-M/|p_k|)_+ p_k\), zero where \(p_k=0\). This is an admissible Sobolev test since it is the residual from projection onto a closed Euclidean ball. Its derivative is positive semidefinite wherever defined (radial slope one and transverse slope \(1-M/|p_k|\) outside the ball, zero inside). The same conclusion for the covariant derivative pairing follows in a parallel frame at the point, or by smooth radial approximation. Every interior time edge contributes nonnegatively by monotonicity of this same map in the common ambient space of two layers, using the identical spatial support. Missing exterior slots are zero. Spatial and other nonnegative layer matrices give nonnegative pairings because each layer test is a nonnegative scalar multiple of that layer. The first boundary pairing alone is at least \(M|w_1|\) pointwise, paying the entire source. The remaining positive mass forces \(w=0\), proving (K14).

Use the exact two-step resolvent identity
\[
 Y_z=\langle b_z,p\rangle+\langle p,V_z p\rangle+
                \langle V_zp,D_0^{-1}V_zp\rangle .
\]
It follows by expanding \(b_z=D_0p+V_zp\). The last term is at most \(32 r^2\langle p,V_z p\rangle\). Also
\(\langle p,V_z p\rangle\le M^2\) by \(V_z\le D_1\), and by (K14) it is at most \(32 r M^2\mu_z(E_z)\). After conditioning back to x,R this gives
\[
 \mu Y_z\le\beta |v_z|^2
 \left(1+(1+32r^2)\min\{1,32r p_z(x,R)\}\right)
 \le\beta |v_z|^2(1+1056e_z).
\]
Sum by the hat identity and (K3), then use (K9) and \(K\le P_{\rm all}\). This proves (K13).

### PROVED · how exceptional, on the matched law?

For any **specified** plaquette of the original four-torus, \(\beta\ge1\), and \(h>0\), there is a numerical C independent of the side such that
\[
 \mathbb P\{|1-P|>h\}\le C\beta^6 e^{-\beta h^2/8}.
 \tag{K15}
\]
Here is a proof, to fix both the measure and the uniformity. Let N be the even side in steps and \(V=N^4\). Choose a unit four-cube containing the plaquette and decorate that cube by this event. Assign the corresponding event to each cube by reflections across successive integer faces, i.e. reverse the template in each coordinate of odd relative parity. This is consistent for even N. The norm of \(1-P\) is independent of cyclic start and reversal and is gauge invariant. For any subset A of decorated cubes let \(Z(A)\) be the probability of their intersection, with the others blank.

For a coordinate, integer plane and opposite plane, condition on all links within the two planes. The two halves are independent and reflected copies by the same plaquette splitting as P:263–269, now in that coordinate. A face observable is allowed on the conditioning planes. By conditional factorization and Cauchy on the plane data, \(Z(A)^2\le Z(A_+)Z(A_-)\), where each pattern keeps one half and reflects it to the other. The parity assignment is preserved since the lower cube coordinate k reflects to \(2j-1-k\) across j. Also \(|A_+|+|A_-|=2|A|\).

For any \(s>0\), maximize \(Z(A)/s^{|A|}\). If the maximum exceeds one, there is a nonempty maximizer and both reflected patterns for every such cut are maximizers. From one occupied cube fill its coordinate line by reflecting a half containing a consecutive occupied interval at an end of the interval. This doubles its length until a whole half is available, then fills the line. Next use the whole line as a unit in the next direction, and repeat through all coordinates. Other occupied cubes can only add to the filled pattern. Thus the fully decorated array attains the same maximum. Taking \(s>Z(\mathrm{all})^{1/V}\) rules this out. Decrease s to that root to bound the single probability by the root, including the zero case.

Each geometric plaquette belongs to at most four unit four-cubes. On full decoration at least \(V/4\) distinct terms in the action have \(1-\operatorname{Re}P>h^2/2\). For a lower bound on the partition function restrict all \(4V\) links to distance \(\beta^{-1/2}\) of 1. Each cap has Haar probability at least \(c_0\beta^{-3/2}\) for a numerical \(c_0>0\), by integrating the round polar density proportional to \(\sin^2 t\) up to arc length \(\beta^{-1/2}\). The product distance is at most \(4\beta^{-1/2}\) by the triangle inequality and isometric multiplication. Thus each of the \(6V\) energy terms is at most \(8/\beta\), giving the lower bound \((c_0^4\beta^{-6}e^{-48})^V\). Taking the V-th root proves (K15). This reflection estimate is on the original unpinned measure, not on arbitrary fixed boundary values.

The condition in \(E_z\) is gauge invariant, including at the ends of the box. Counting at most \(6\cdot 3r(2r)^3\) incidents and integrating the conditional probability therefore gives
\[
 {\bf E}_{x,R}p_z\le 144 C r^4\beta^6
                   \exp[-\beta/(8192 r^4)] .
 \tag{K16}
\]
This holds separately at every j and center. It does not union bound over a row. Take, for example, the largest even r below or equal to
\((\beta/(262144\log\beta))^{1/4}\), on the eventual tail where \(r\ge2\). Then \(r\to\infty\), \(ar\to0\), and
\[
 {\bf E}_{x,R}p_z=O(\beta^{-25}),\qquad
 A_z=\{p_z>\beta^{-8}\},\qquad \mathbb P_{x,R}(A_z)=O(\beta^{-17}).
\]
These rates use only the cutoff running stated in §2. For that choice put
\[
 J_r=\left[\beta\sum_z |v_z|^2\,1_{A_z}\right].
\]
By splitting the expectation on \(A_z\) and its complement,
\[
 {\cal E}_r\le 6r^3\beta^{-8} B/\rho+r^2 J_r,\qquad
 \boxed{\quad K\le P_{<}+(12+o(1))B/\rho+2112 r^2 J_r .\quad}
 \tag{K17}
\]
The little-oh is at the **mesh** step, uniformly in the volume and train. Here \(\theta=449/r^2\to0\). Thus apart from an explicitly identified set of cut data in each spatial patch, the entire scalar response above a rate tending to zero costs a bounded amount after the physical normalization. This is independent of an assumption about V or S. The result does **not** say the biased probability of the exceptional set is small. Nor does it bound density ratios by a volume-independent constant.

### PROVED · signed remainder at the stopping point

One can keep the **actual** cost on the exceptional directions instead of paying the factor \(r^2\) on their energy. This consequence of the same localization clarifies which correlations would still matter. Use r from (K17) and set
\[
 I_{\rm exc}(x,R)=\{i:\exists z,\ \tau_z(i)>0,\ p_z(x,R)>\beta^{-8}\}.
\]
This mask is per arc and per row. Each specified link has probability \(O(r^3\beta^{-17})\) of belonging, by the support size. Split v by this mask as \(v^e+v^g\), keeping unmodified the common normalization and v from P:(3). For a fixed physical T put \(d_T=(1+\rho T)^{-1/2}\). Eventually \(\theta<d_T\) at the mesh step. Write
\[
 {\cal R}=\left[\|1_{(0,\theta)}({\cal L}_e)F_v\|^2+
               \|1_{[\theta,d_T)}({\cal L}_e)F_{v^e}\|^2\right].
\]
There is no spatial restriction in the first term. The second pairs only links in the exceptional set and uses their actual posterior centering. Both terms may have contributions at arbitrary separation. Then
\[
 \boxed{\left|\sqrt{K/T}-\sqrt{{\cal R}/T}\right|
  \le \sqrt{\frac{B}{\rho T}}+
       \sqrt{\frac{(12+o(1)+6/d_T)B}{\rho T}} .}
 \tag{K18}
\]
To prove this, compare the scalar \(F_v\) in the integrated Hilbert space with the sum of the two projections defining \({\cal R}\). Their difference is the middle projection of \(F_{v^g}\) plus the high projection at \([d_T,\infty)\) of \(F_v\), orthogonal by their intervals. For the former apply (K9) and the first bound of (K13) with \(v^g\). Every exceptional hat has \(\tau_z v^g=0\) and \(|v^g|\le |v|\), so the bound is \((12+o(1))B/\rho\). This use only needs the original (K3) on v. The mask is held fixed when differentiating the exterior. For the high part use \(\|d_\beta F_v\|^2\le\beta|v|^2\) and the scalar spectral theorem to give \(6B/(\rho d_T)\). Take the reverse triangle inequality and use \(0\le\sqrt{P_{\rm all}}-\sqrt K\le\sqrt{B/\rho}\) from (K8).

In particular, with \({\cal L}=\liminf_{T\to\infty}\liminf_{t\to\infty}\liminf_*\),
\[
                  {\cal L}(K/T)={\cal L}({\cal R}/T).
 \tag{K19}
\]
First take nested lower limits of the square roots in both directions using \(B\le1\). The mesh error disappears before t changes. Both remaining errors go to zero with T, and the square root commutes with nonnegative lower limits including infinity. This also explains why taking a positive part per link, per mark or per j would be inappropriate. (K19) is an equivalence. The paid estimate behind it is (K9)–(K17), which removes an entire band extending down to a vanishing rate on the ordinary cut data. On exceptional data (K18) removes only rates at least \(d_T\). The direct energy bound in (K17) remains an alternative for the exceptional part.

## 4 · Checks on the inference and its limits

**PROVED · free control.** Take P:398–427, independently in each of its real modes. Within a mode put \(z=e^{-aE}\). On an arc of length m steps with both endpoints fixed, the centered interior Gaussian has precision with diagonal \(1+z^2\) and off-diagonal \(-z\) along the path, by expanding the action. The centered force at the first layer is z times its centered coordinate. In this control take the ordinary gradient in the exterior (unit noise precision). On centered linear functions the scalar generator acts by the precision, directly by differentiating. The normalized Dirichlet sine columns
\(\sqrt{2/m}\sin(\pi k h/m)\), \(1\le k,h<m\), have eigenvalues
\[
 \lambda_k=(1-z)^2+2z(1-\cos(\pi k/m)).
\]
This follows by the addition formula and the zero endpoints. The distinct columns are orthogonal by symmetry and have squared unnormalized length \(m/2\) by summing the doubled-angle geometric series. The squared norm of the projection of this one-link force below \(\theta\) is
\[
 \sum_{\lambda_k<\theta}\frac{2z^2\sin^2(\pi k/m)}{m\lambda_k}
       \le \sqrt{z\theta}.
\]
Indeed each term is at most \(2z/m\) by \(\sin^2 u\le2(1-\cos u)\), and \(\lambda_k\ge4z(k/m)^2\) by concavity of sine on the first quadrant. Sum after multiplying by \(v_i^2\) in each independent mode, with v frozen given the cuts. Thus the low part is at most \(2\sqrt\theta B/\rho\) in this control by \(D_i\ge1\) and the two arcs. The exact K is zero at every stage since the modes have independent posteriors. There is no inference of a photon gap. **CITED** P:416–429, C:197–210 give full retention and vanishing V for the free tower with nonzero weight down to zero energy. The explicit calculation here tests the low-rate separation, even for arbitrarily small E. I make no identifications of those scalar coordinates with Wilson links.

**PROVED · coexistence control.** In §1 the unweighted probability of \(|s|\le b\) for any fixed \(b>0\) is \(O_b(1/Z)\). Yet a fixed such strip can carry a positive fraction of the normalized gradient expenditure. Indeed (K1) and equality of the components give \(c{\bf E}\sum_i m v_i^2\ge c_1>0\) for large d. On \(|s|>b\) the contribution is at most \(\operatorname{sech}^2 b\), since \(c{\bf E}|v|^2\le1\). Take b large and fixed. Conditioning on one sign at the outset would eliminate that conditional force uncertainty. Across a phase mixture one therefore cannot drop the exceptional part of (K17) by a small unweighted probability or commute the selection and mesh limits on this reasoning.

**ARGUED · hidden slow variable.** If a latent variable keeps affecting the conditional means of many first-layer links, its projected linear combination can survive in \(P_{<}\) even away from the exceptional set. The price is for exactly the part of that combination seen by the direction. For a quantitative test let g be any centered normalized conditional function and \(\Pi=1_{(0,\theta)}({\cal L}_e)\). **PROVED** by spectral calculus and Cauchy,
\[
 \|\Pi F_v\|\ \ge\
 |\langle F_v,g\rangle|-\|F_v\|\,\|d_\beta g\|/\sqrt\theta .
\]
Thus substantial alignment with a variable of rate little-oh of \(\theta\) survives this cut. An independent hidden spectator invisible to the score has no such effect. K has no way to detect an extra sector omitted from the physical fields or the charge implementation. These are controls on the reasoning, not counterexamples to the matched theory.

**PROVED · sign and boundary checks by other calculations.** As a check on (K3), condition further on all arc variables except \(Y=Y_{1i}\). Its density is a tilt by one vector \(k h\), \(|h|=1\), \(0\le k\le6\beta\). The projection \(u=h\cdot Y\) has density proportional to \(e^{ku}\sqrt{1-u^2}\) on \([-1,1]\) by round polar coordinates. Write \(m_1\) for its mean. For \(k>0\), each transverse coordinate has variance \({\bf E}_{\rm one}(1-u^2)/3=m_1/k\) by spherical symmetry and integrating the derivative of \(e^{ku}(1-u^2)^{3/2}\). Its covariance with u vanishes. Thus the variance in direction \(e\perp x_i\) is at least \((1-(e\cdot h)^2)m_1/k\ge(x_i\cdot h)^2m_1^2/(6\beta)\). At \(k=0\) the last lower bound is zero. Scale by \(\beta^2\), then use total variance and Jensen on the conditional mean \(m_1 h\) to recover the single-arc bound for (K3).

For a check on the use of (K5), take an independent conditional copy \(Y'\) of the entire arc and set \(F=F_v\). Expanding the square gives
\[
 \tfrac12\mu\otimes\mu\big[(F(Y)-F(Y'))^2\big]
   =\beta^2\operatorname{Var}_\mu\big(\textstyle\sum_i v_i\cdot Y_{1i}\big).
\]
This is the optimizer value in (K5), with the factor one half canceling the two identical diagonal contributions in **replica** space. In a product posterior only the same-link terms remain. Setting two coefficients to opposite signs in the common-label test gives cancellation, whereas taking pairwise absolute values charges both signs equally. The projection in (K18) takes place on the whole centered scalar, so it respects this distinction. The two arcs used to form \(P_{\rm all}\) are independent given the cuts, but they need not be copies of one another.

## 5 · What the price buys and what it leaves

**PROVED · consumer.** On the original periodic preparation, use (K8), (K9), (K12), (K13), (K17) or (K18) on the right of P:74–79,
\[
 na B^2\le(1-S_n/S_0)\big[(a+1/\rho)B+K\big].
\]
For example, substituting (K17) at each sufficiently fine mesh gives
\[
 na B^2\le(1-S_n/S_0)
 \left[\big(a+(13+o(1))/\rho\big)B+P_{<}+2112 r^2 J_r\right].
 \tag{K20}
\]
The \(o(1)\) can be taken to be \(12672 r^3\beta^{-8}\). This uses the loss at the fixed remote row. In particular it never sets \(S_n=Y_n\) in P's notation. At a single T another usable bound is obtained directly from (K18). If \(u_T\) bounds \(\liminf_{t\to\infty}\liminf_*{\cal R}/T\) from above, one may use
\[
 k_*=\left(\sqrt{u_T}+\sqrt{\frac{12+6/d_T}{\rho T}}\right)^2
 \tag{K21}
\]
as an upper bound on the corresponding lower limit of \(K/T\). The first error in (K18) is unnecessary for this upper direction since \(K\le P_{\rm all}\). This is an implication for a proposed bound on the **sum**, preserving simultaneous subsequences. The expression is finite if \(u_T\) is. Even a finite price of this form would work at full retention and positive V. With general positive compatible lower bounds \(v_*,s_*\), the sufficient test is
\[
 v_*^2s_*^2>(1-s_*)\big[k_*+v_*s_*/(\rho T)\big].
\]
**CITED** P:432–453, C:233–241 for that conditional test and the mass implication, with all the physical, nonzero reading and detector premises in P:24–35. Under those same premises the full tail consumer is P:92–107, C:212–229. If the edge vanishes, V and S on this tuple would force a positive lower limit of B, hence of \(K/T\). By (K19) that would contradict an estimate \({\cal L}({\cal R}/T)=0\) if obtained. No such estimate or V or S is imported.

**ARGUED · stop.** The first missing estimate in (K18) is on the part of the actual first-layer force predicted by *slow functions of the conditionally pinned arc*. Its scalar rates are below \(449/r^2\) with r growing as in (K17). The mean of the full score given the cuts is zero, which removes only the constant. There is no bound here on the remaining projection sufficient for even one common duration. Independently, the intermediate rates on the exceptional links can still spend the gain. On that part one could instead pay \(2112 r^2 J_r\) in (K20), but \(J_r\le6B/\rho\) alone loses a factor diverging already in the mesh limit. The common sign control shows why a rare-set argument using ordinary probability alone is inadequate. It does not prove failure in this Wilson class. At any fixed physical box size (K12) isolates more extreme cancellation outside the local allowance, but the box price itself is then unpaid. These alternatives cannot be combined by taking their best terms at different radii or on different sequences.

**ARGUED · disposition under P:231–239.** One ordinary K session, one main estimate and one localization of its unpaid contribution. The obstruction tests are controls only. Return open with a partial input for the designated nonauthor check. No rejection of K, no strict weakening claimed, no repair triggered by this open result, no new endpoint and no basis to cancel S. Neither P:(22) nor P:(24)–(25) is met here. The question about the mass gap remains open in this work.

## 6 · Kernel and files

**CHECKED · Lean 4.36.0 kernel on the Mini, author run.** All support files are in `ym4d-K-2549/`. The final source is [CutPrice.lean](ym4d-K-2549/CutPrice.lean), with 20 theorems and a separate `#print axioms` for each. The kernel checks the finite numerical coefficients, rational identities for the one-link reserve, quaternion signs, localization, a list of arbitrary length for the mixed pair, and scalar algebra used in the bounds and controls. The scalar identity for the two-step expansion checks the coefficients only. The noncommuting operator argument is the written expansion in §3. The proofs of the geometry behind the counts, the analytic inequalities, the measure and limit arguments, and the physical imports have no kernel certification here. No finite simulation is used.

The local driver [run-check.zsh](ym4d-K-2549/run-check.zsh) ran in that directory with

~~~sh
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 CutPrice.lean
~~~

The process list via pgrep was unavailable (sysmond failure). Before each invocation the driver used memory_pressure and an exact command-name lsof check, with the live shell as a positive control. All three showed 68 percent free and no Lean match. See `pressure-00{1,2,3}.log`, `preflight-00{1,2,3}.log` and the empty `process-00{1,2,3}.log` files. The first 16 declarations passed in `lean-001.log`. Adding the list test and further checks exposed an unsolved rational zero goal for the empty list in `lean-002.log`. That failed run is excluded. Its one differing axiom line, verbatim, was

~~~text
'CutPrice.localizedPair' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
~~~

The source uses a proof of the base case by simplification and ring reasoning in grind. No admitted proof or native evaluation is used in the final run. All other earlier axiom lines coincide with entries below. The complete final output from [lean-003.log](ym4d-K-2549/lean-003.log), exit zero, follows verbatim.

~~~text
'CutPrice.incidence' does not depend on any axioms
'CutPrice.localConstants' does not depend on any axioms
'CutPrice.localizationConstants' does not depend on any axioms
'CutPrice.tailConstants' does not depend on any axioms
'CutPrice.reserve' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.diagonalScaling' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.twoIncrements' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.temporal' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.latentPrice' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.spectralSquare' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.mixedLocalization' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.overlapSquare' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.absorb' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.resolventExpansion' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.localSlack' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.passToPrice' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.consumerConstants' does not depend on any axioms
'CutPrice.localizedPair' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.replica' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.freeBridge' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**CHECKED · author bookkeeping.** The answer is `plan-2545-K.md`. The support directory also holds the single working checkpoint. No base replay, repository edits outside these outputs, commits, pushes, posts, purchases or account creation. No separate nonauthor check has been performed as part of this run.

RESULT: PROVED in writing, pending nonauthor check, (K3), (K8)–(K19) and the conditional price bounds (K20)–(K21) for the specified periodic law, including a paid band down to a vanishing exterior rate away from quantified exceptions. Lean checked the listed finite parts only. FAILED to prove or refute K, (22) or a sufficient one-duration price. The first unproved step is sublinear normalized cost in T for the slow full-force projection in (K18), with the intermediate exceptional-link cost controlled on the same nested subsequences, or compatible finite bounds at one duration. No mass gap proved.
