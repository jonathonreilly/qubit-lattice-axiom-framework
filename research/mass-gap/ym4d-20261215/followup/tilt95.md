# GF95. Force density under the geometric tilt

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent verification open.

The exact integral [CT95 (1)](contrast95.md) also admits a density result on that window. For $\beta,d\to\infty$, $d^4\beta^{-1/3}\log^{2/3}(2\beta)\to0$, even $s\ge C\beta^{4/3}\log^5(2\beta)$ or space first, use the actual tilt and squared force of [FR62 (1)](force62.md). Then
$$
           \boxed{\qquad \frac{3d^4}{\beta}d_{\rm FR}(td/\beta)
                              \longrightarrow -J'(t)
                            \quad\text{in }L^1(0,\infty).\qquad}    \tag{1}
$$
The pressure limit alone would not imply this. We extract information on typical samples from equality of the two bounds on the cost.

## 1. Local Gaussian test at the optimum

Fix $t>0$. Use the coupling in [GA95 §1](affinity95.md) of the two short extensions of $\mathcal W$, their roots and auxiliaries, with coarse agreement, and a uniformly chosen cube. Fix an inner band $I=[a_0,A_0]$ with $0<a_0<1<2<A_0$. Take the annulus $[a,A]$ larger, using the additional restrictions of CT95, and impose all restrictions separately on subintervals cut at $a_0,1,2,A_0$. Endpoints are assigned just once with $[1,2]$ intact. Use a star on convergence to denote that error probabilities have upper limit zero in the order
$$
      \text{lattice limit},\qquad K\to\infty,\qquad
                         a\downarrow0,\ A\uparrow\infty .
$$
The inner band stays fixed in these limits. The letters $m,b$ retain their cube meanings from AM95.

The four records have a common intrinsic coordinate vector on $E$ before secret root rotations. Write them as $x,z,x',z'$ in order. Use a common colour frame by moving around the four-cycle using the four first-arc relative rotations, omitting the last edge 30. Call the rotation left on the last edge $O$. Simultaneous rotations of both rows of a paired factor do not affect its density. Thus one can use the single common frame in the two Gaussian densities, with the last pairing twisted by $O$.

Here are two consequences for this actual extended law.

* $\|O-I_3\|\to_*0$ in probability.
* On the inner part of $E$, for every fixed finite list of bounded-operator quadratic forms invariant under simultaneous colour rotation, their values divided by $m$ in the common frame differ by $\to_*0$ in probability from the expectations divided by $m$ in the **normalized Gaussian geometric mean** of the two aligned compressed wirings. Bounds on the forms are uniform in size and outer limits. In particular the norms on the inner part divided by $\sqrt m$ are bounded by a fixed constant with probability tending to one in this sense.

We prove both from the local density test. In GA95 §2 the cost of an unaligned component exceeds $J_E$ by at least
$$
                           c_t m\|O-I_3\|_{\rm HS}^2.              \tag{2}
$$
Indeed on $[1,2]$ all the whitened singular values $r$ are bounded away from zero and one by the bounds on the unwhitened variances, cross covariance and full covariance there. The determinant pair in GA95 for a conjugate phase has extra factor $1+r^4 u(1-u)/(1-r^2)$. More explicitly, the two opposite eigenvalues of $O_+^*O_-$ square to an eigenvalue $e^{i\theta}$ of the loop rotation or its inverse, and $u(1-u)=\sin^2(\theta/2)/4$. The log cost controls the sum of these squared sines times the number of spatial modes retained on $[1,2]$, which is at least $c m$. This proves (2). Keep this extra term in GA95 (3), clipping above both thresholds with a fixed bound for each outer annulus as there. The average cost in (2) of GA95 is exactly $P_F$. Thus
$$
  c_t\limsup E\|O-I_3\|_{\rm HS}^2
         \le J(t)-J_{a,A}(t)+C_{a,A,t}/K ,                        \tag{3}
$$
using CT95, where $J_{a,A}$ restricts that integral. This proves the first assertion.

For the second assertion take any specified tolerance $\epsilon>0$. For each net component in the proof of GA95, evaluate the quadratic forms in its common frame. Under its own normalized geometric Gaussian each form differs from its expectation by more than $\epsilon m$ with probability at most $C\exp(-c_{I,t,\epsilon}m)$, by diagonalizing the quadratic form against its covariance and the Gaussian exponential bound. The constants are uniform over the net and outer parameters, since the covariance is the inverse of an average precision, the inner dimension is $O_I(m)$ and the blocks for the bands are separate. Multiply the component density by $\exp(\delta m)$ on this exceptional set and renormalize it, with $\delta>0$ less than half the exponent. The log normalization is $o(1)$ uniformly. Use the mixture of these new densities for the local tests. This is still a valid choice of probability density in each argument.

On an actual cube, for each sign use the near-matching net component of GA95 (3). The component chosen for that argument has the same loop and common frame up to mesh errors and overall rotation. The quadratic forms on that argument differ by $o_{\mathbb P}(m)$ from the intrinsic ones, by GA95 tightness and the frame comparison at fixed parameters. Their Gaussian expectations vary by at most $C_{I,t} m\|O-I_3\|$ plus mesh error from the aligned values, by the resolvent identity on the inner block. Thus if a normalized deviation from the aligned target exceeds $3\epsilon$ and $\|O-I_3\|$ is sufficiently small, both numerator logs gain at least $\delta m-o_{\mathbb P}(m)$, outside vanishing probability. Elsewhere they lose at most $o(1)$ relative to the original component bounds. Use the binned conditional divergence argument of GA95, clipping high enough to include the additional gain in the sum. It bounds $\delta$ times the limiting upper probability of this event by the right side of (3). The first assertion and exhaustion prove the second. In this argument the two densities used in the tests do not depend on a choice made after seeing the sample. Only the terms used to bound the two mixtures from below have that dependence.

In particular the relative rotations on each edge can be recovered up to $\to_*0$ in probability from the two measured rows on that edge alone. On $[1,2]$ the aligned Gaussian cross covariance of any adjacent pair is half the original paired cross block. To see this, take orthonormal sums and differences of the two even and of the two odd rows. The sums retain the original pair law, and on the differences the off-diagonal precisions cancel. The trace of half the cross block divided by spatial dimension is bounded below. For fitting a rotation one needs the nine entries of the empirical colour matrix in a common frame, which individually need not be invariant. The preceding concentration argument also applies to this list by including a fixed fine net of simultaneous rotations of the forms (or using invariance of the matrix error norm under simultaneous rotations). The inner norm bound controls the net error. Nearest-rotation fitting therefore works, with measurable tie resolution. We may now use these measured rotations along the three-edge path as a function of the records and roots. All asserted quadratic approximations for invariant tests remain true.

## 2. An observed vector for the odd rows

In $E$ restricted to $I$ choose the subspace $V$ of vectors whose images by $D,b_0D$ of CT95 are also in that restriction of $E$. Write $V$ also for its inclusion. The loss from the full inner band is at most three times the preceding loss by the rank bound for the two additional maps into the complement. In particular it is $O_{I,t}(m/K)$. In the measured frames of §1 put
$$
    v=\frac1t\big(V^* D b_0(x-x'), V^* D b_0(x'-x)\big).          \tag{4}
$$
In this expression use full inner coordinates, equivalently their projections onto $E$ by the choice of $V$. Set the vector to zero if the norm of the four measured projections on the inner $E$ exceeds $C\sqrt m$, with $C$ sufficiently large as in §1. Lift to physical odd-row links in the measured frames with zeros elsewhere. No differentiation of a measured rotation is used.

Let $b_\sigma$ denote the scaled noise score on both odd pins in extension $\sigma$, with factor $\sqrt d/\lambda$ as in [FD95 §1](force95.md), where $\lambda=\sqrt\beta$. Use intrinsic display frames. The projection onto $V$ has $E\|b_\sigma^V\|^2\le C_{I,t}m$ uniformly by the same exponential moment argument under each reference, since the full divergences are $O(S)$ uniformly after the lattice limit. In its short pair alignments the pairing of $v$ with this projected score divided by $m$ differs in probability by $o(1)$ at fixed parameters from the pairing with
$$
                 V^*\frac{ D(2b_0 x_{\rm partner}+z_j/(2t))-z_j}
                                   {2t}                            \tag{5}
$$
on each odd row $j$. Here is the justification.

* The scaled noise expansion (2) of FD95 applies on the odd rows. The projected clean odd coordinates on $V$ divided by $\sqrt m$ are tight by this expansion, the score bound and the observed tightness of GA95 §1. All terms in (5) and in the Gaussian posterior mean use only the projected $E$ data, up to the vanishing frame error of FT95.
* Apply the posterior comparison of CT95 §4 with $V$ in place of $E$. These extensions satisfy the original hypotheses of FT95. The divergence available after conditioning on the four records is $o(S)$ on each sign since we began with the actual paired posterior and added only the label cost. The linear tail argument of FD95 §2 therefore applies to each bounded test of norm at most $C_{I,t}\sqrt m$ measured from the records and roots and transported into the short frames. This replaces the odd clean projections in the noise expansion by the conditional mean in (8) of CT95. This is (5).

By §1, replacing the actual short alignments in the clipped pairing with the measured common ones adds $\to_*0$ in probability. In difference the two copies of (5) give exactly (4) on the unclipped event. The clipped comparison is bounded and the original pairings divided by $m$ have bounded second moments, so we get in the stated order of limits
$$
 \frac1m E\langle v,b_+^V-b_-^V\rangle-\frac1m E\|v\|^2\ \to_*0 .
                                                                    \tag{6}
$$
Both pairings are understood after expressing the vectors in consistent frames. The conditional mean of $b_\sigma$ given records and roots is exactly the scaled paired display score because the coarse agreement leaves the conditional pin law unchanged.

## 3. Density

The left side of (1) before taking limits equals the expected squared norm of the difference of these two scaled display scores on **all** odd links divided by $4S$ by FR62 §1. Use the lower test $2\langle v,\cdot\rangle-\|v\|^2$ on the disjoint cubes with independent root choices. Equations (4)–(6), $bm/S\to1$ and the observed quadratic comparison give a lower limit of the aligned Gaussian expectation of $\|v\|^2/(4m)$ on the inner band, without clipping. The clipping probability tends to zero and the uncut Gaussian second moments of the normalized quadratic are bounded.

For this calculation the compressed geometric covariance can be replaced by the compression of the full geometric covariance with trace cost $O_{I,t}(m/K)$. Indeed each compressed precision (inverse of a compressed covariance) differs from the compression of the precision by bounded rank at most the omitted dimension via the Schur complement. This persists for the average and its inverse by the inverse difference identity and one further Schur complement. Bounded norms suffice on $I$. The choice of $V$ ensures that the observation in (4) uses only retained coordinates. Extending $V$ to the full inner space now costs $O_{I,t}(m/K)$ in trace by the same rank estimate.

For a whole mode the aligned Gaussian mean of the two precisions has even contrast precision $a_t$ from CT95. Indeed after marginalizing each odd clean pin the even diagonal is $\alpha-4b_0^2D$ by the Schur complement, and the even contrast has zero coupling to the displays after averaging. Thus the contribution to the unnormalized mean square in (4) divided by four per mode and colour is
$$
             \frac{b_0^2 D^2}{t^2 a_t}
                  =-\frac{d}{dt}\tfrac12\log(a_t/\alpha).
$$
Pass to the Riemann sum and then exhaust the inner band. This gives the lower limit $-J'(t)$ by CT95 §5. Near zero frequency $a_t$ stays positive for fixed positive $t$ and at infinity $b_0$ decays exponentially in the limiting matrices, justifying differentiation locally in $t>0$. Integrate the nonnegative derivative density by the endpoint values. The actual masses converge by CT95 (1) at zero. As in FD95 §4, integration of the pointwise minimum gives (1). This is an integrated control of the absolute density error, with no late physical rate claimed.
