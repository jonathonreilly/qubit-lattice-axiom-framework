# P33. A common-period Wilson heat bound by local curvature and conditional entropy

16 December 2026 UTC. Working argument with the earlier H17.3, W10.6, W11.2, S11.1 and N17.5 inputs on ordinary rectangles as in [SH30](shell30.md). No seed. OpenAI GPT-6.3 Astra at max for the common-period researcher and the integrating lead, same family in separate contexts. The lead examined the proof and reran the diagnostic. No independent check, matched construction, vacuum result or physical gap.

Let $\lambda=\sqrt\beta$, $R$ the dyadic ceiling of $\sqrt\lambda$, and take even $n,u\ge1024R$. With $\mathcal R$ the isotropic SU(2) time transfer on the spatial $n^3$ torus divided by its Perron top, put $Z_u=\operatorname{Tr}\mathcal R^u$. For sufficiently large $\beta$ the claim is

$$
 \log Z_u\le C n^3\beta^{-1/4}\log^C(2\beta). \tag{P33.1}
$$

It also holds for the flat-neutral heat by domination and the common Perron vector. This strengthens SH30's exponent $1/8$ with slack. The proof controls the joint law on a local slice and a surrounding wall at one ordinary period. A main step is a fourth moment for strips without the seeded comparison of [mart13](mart13.md).

## 1. Local graphs

Write $\lesssim$ for bounds allowing fixed powers of $\log(2\lambda)$. Set $b=R/128$ (large). Use the opposite raw spatial slices $X_0,Y$. As in [L30](lift30.md) §1, their endpoint kernel squared has affinity to the product at most $Z_u^{-1/2}$, whence $\log Z_u\le I(X_0;Y)$. Per axis take $\lfloor n/(b+20)\rfloor$ intervals of lengths between $b$ and $2b$ separated by gaps of 20, distributing the remainder evenly. In each product box use the graph $U$ of *internal* positive spatial links at time zero. The omitted slice links number $O(n^3/b)$, including outgoing links. Let $D$ enlarge this vertex box by five sites on each spatial side and by $b$ in both time directions. The separator consists of all tangential links of its eight facets as in SH30. For each facet retain the internal graph on the three-dimensional rectangle trimmed by two sites at each tangential end. Let $S$ be the union of these eight graphs.

The nine graphs have disjoint vertex sets. The discarded separator links number $O(b^2)$. Each omitted raw link costs $O(\log(2\lambda))$ in conditional information even given arbitrary other raw links, by the one-link density bound of L30 §2. The full separator separates $U$ from $Y$ and the previous tiles by plaquette factorization. Dropping the nonnegative past-tile information in the chain rule and charging both omitted sets gives

$$
 I(X_0;Y)\le C(n^3/b)\log(2\lambda)+\sum_{\rm tiles} I(U;S).
$$

All comparisons below use the actual ordinary $u$-circle for this one tile.

## 2. Two tree systems and a common cutoff

Embed $D$ in a translated dyadic cell of side $8b$ of the N17 grid of outer side $64R$ with margins $\ge8R$. Denote by $G_x$ the dyadic path product. Use $F_i$ for components of scaled imaginary dyadic-rooted faces, $H_W$ for unscaled Wilson action, $d$ for lattice differential and $G=\Delta^{-1}$ for the infinite scalar Green kernel, extended componentwise. Use one scalar link cutoff $\chi$ for all singleton potentials, centered at the cell center, one through radius $R$, zero beyond $2R$, smooth on scale $R$. With $h_i=\chi Gd^*e_i$ define
$$
 A_i=F_i-\lambda D_{h_i}H_W,\qquad B_i=F_i-A_i.
$$
The [N17.5](norm17.md) estimate $\|A_i\|_2\lesssim\lambda^{-1/2}$ applies unchanged. Indeed all face centers are within $8b$ of the common center in sup norm. Cutting the companion three-form potential at the same scale gives residual on the annulus of size $O(R^{-4})$ and first differences $O(R^{-5})$, so [S11.1](stokes11.md) applies. The local transport weights remain bounded by $C(1+|x-z_i|)^{-3}$. The common cutoff is essential. If $\omega$ is the array representing $h\mapsto\lambda D_h H_W$ in the dyadic frame then
$$
                         B=dG(\chi\omega)
$$
on all marked faces, exactly by adjunction.

On *each* three-dimensional graph use instead its own coordinate-order tree starting at its lower corner $a$, with prefix $G_a$. Write $P_x$ for these paths and $V_e=P_x U_e P_y^{-1}$ on $e=(x,y)$. For a non-tree link, its fundamental cycle is filled by moving the appended step back through the later coordinates, at most two strips of width one and total length $O(b)$. Write $J$ for this signed face list map and $C_0=Jd$ for cycle incidence, extended by colors. Set
$$
 \Sigma=C_0 G C_0^*,\qquad H=C_0 G\chi .
$$
Each cycle has a private non-tree pivot, so $\Sigma\ge I/16$. Its diagonal is $O(b)$ by summability of $G(x)\le C(1+|x|)^{-2}$ along monotone paths. Cancellation removes the common prefix. In particular
$$
  JB=H\omega,\qquad \|\Sigma^{-1/2}H v\|^2\le\langle\chi v,G\chi v\rangle \tag{P33.2}
$$
for every finitely supported edge vector $v$, by projection in the Green inner product. For vectors supported on a bounded number of monotone paths the right side is at most $C\|v\|^2$ by the row-sum bound on each path and Green Cauchy across paths.

Choose a smooth bounded $\ell:SU(2)\to\mathbb R^3$ equal to the imaginary-quaternion logarithm near identity. Put $X_e=\lambda\ell(V_e)$, zero on tree edges. Use non-tree coordinates for vectors and extend by zero when applying $d$ on a graph. The exact Ward relation, by [W11.2](signed11.md) and Haar integration, is
$$
 E[X\cdot\phi(X)]=E[L\cdot\phi(X)+(\Sigma+D_1):\nabla\phi(X)],\quad
 L=X-JB,\qquad (\Sigma+D_1)_{kl}=\lambda^{-1}D_{H_{k,:}}X_l .
 \tag{P33.3}
$$
Here $(\nabla\phi)_{kl}=\partial_l\phi_k$. Each test uses the original common dyadic generator including on edges of the coordinate trees.

## 3. A strip fourth moment and the derivative cost

By elementary moments [H17.3](heat17.md), $\|\lambda(1-V_e)\|_p\le C b\sqrt p$ for $p\ge2$ by telescoping its strips, hence the same bound up to constants for $X_e$. Also
$$
 \|1-P_xG_x^{-1}\|_2\le C b/\lambda .
$$
Indeed both paths have the common dyadic prefix to the $8b$ cell. Their suffixes are each a dyadic tail, possibly followed by a bounded number of coordinate segments. The sums of square roots of segment lengths are $O(\sqrt b)$, so sorting by [W10.6](ward10.md) costs $O(b/\lambda)$.

For each scalar row $l$,
$$
 \|X_l-(JF)_l\|_2\lesssim b^2/\lambda,\qquad
 \|L_l\|_2\lesssim b^2/\lambda+b/\sqrt\lambda\lesssim1. \tag{P33.4}
$$
For the first bound, the error of replacing $\ell$ of an ordered strip product by the sum of imaginary parts is at most a constant times the square of the sum of elementary chord lengths. This follows by Taylor expansion and telescoping when that sum is small, and by boundedness of $\ell$ and the triangle inequality otherwise. Its scaled second norm costs $O(b^2/\lambda)$. Every swap prefix is the path to $a$ followed by a bounded number of coordinate segments, so replacing its transported face by the dyadic one costs $\lesssim b/\lambda$ per scaled face in second norm. Here and below, a bounded discrepancy with second norm $O(b/\lambda)$ keeps this bound up to constants in norm $2p/(p-2)$ for $p=\log(2\lambda)$ by interpolation, allowing Hölder against the elementary scaled $p$-moment. Sum the list and apply N17.5 for the second assertion.

For the derivative at row $l$, the difference between $h\mapsto\lambda^{-1}D_h X_l$ and the linear cycle row $C_{0,l}$ is a random edge coefficient $v_l$. Its support is the initial dyadic prefix of length $O(R)$ and a bounded number of monotone coordinate paths of length $O(b)$. Each coefficient has second norm $\lesssim b/\lambda$. In detail, on a forward occurrence the differentiated product inserts $\operatorname{Ad}_{P_zG_z^{-1}} h_f$ on the left of $V_e$, with $f$ the traversed link, $z$ its tail and $P_z$ the prefix up to its tail. A reversed path contributes its negative on the right. For the common dyadic prefix these insertions combine to a commutator with $V_e$ (using here the output holonomy). The two derivatives of $\ell$ in left and right trivialization differ from the identity by $O(|1-V_e|)$ on the entire compact group. The preceding path estimate and strip telescoping now give the stated coefficient bound, counting repeated occurrences before cancellation. Consequently $D_{1,:,l}=H v_l$ and P33.2 gives
$$
 E\|\Sigma^{-1/2}D_{1,:,l}\|^2\lesssim Rb^2/\lambda^2,\quad
 \|D_{1,ll}\|_2\lesssim\sqrt{bR}\,b/\lambda,\quad
 E\|\Sigma^{-1/2}D_1\Sigma^{-1/2}\|_{\rm HS}^2\lesssim b^6/\lambda^2.
 \tag{P33.5}
$$
The last estimate uses $R=128b$, $O(b^3)$ rows and $\Sigma^{-1/2}\le4I$.

Apply P33.3 to $\phi_l=X_l^3$ with other components zero. The deterministic bound $|L_l|\le C\lambda^C$ follows by summing the cutoff potentials and bounded action derivatives. Thus P33.4 and the same logarithmic interpolation give $\|L_l X_l\|_2\lesssim b$. Cauchy now gives
$$
 E X_l^4\le \left(\|L_l X_l\|_2+3\Sigma_{ll}+3\|D_{1,ll}\|_2\right)
               \|X_l^2\|_2,\qquad
 \|\lambda(1-V_e)\|_4\lesssim \sqrt b . \tag{P33.6}
$$
The last implication discards the complement of the log chart using the order-24 elementary strip bound $P(|1-V_e|>c)\le C_c (b/\lambda)^{24}$. This fourth moment is for a bounded number of joined width-one strips. No unseeded fourth moment for an arbitrary large rectangle was assumed.

On internal faces of each graph $d(JB)=B$ because $B$ is exact and $C_0$ replaces a one-form by its tree-gauge representative. Taylor expansion on a single face gives
$$
 \|(dX)_i-F_i\|_2\lesssim b/\lambda,\qquad
 E\|dL\|^2\lesssim b^3/\lambda. \tag{P33.7}
$$
Indeed the first error in the coordinate frame is bounded by $C\lambda\sum_{e\in\partial i}|1-V_e|^2$ and P33.6 applies. Changing the face frame uses the preceding path interpolation. Then add $A_i$ and sum.

## 4. A deterministic energy bound on the nine graphs

For any cycle-reading vector $y$ extended by zero on the tree edges,
$$
 \|\Sigma^{-1/2} y\|^2\le C b\log(2b)\sum_{\rm graphs}\|dy\|^2 . \tag{P33.8}
$$

On each three-dimensional box subtract an exact gradient from $y$ to leave a co-closed edge form $a$ (orthogonal projection off gradients). Then $C_0a=y$, $da=dy$. Let $\nabla_{\rm box}$ take internal nearest-neighbor differences on each component's rectangular array of edge bases. One has
$$
 b^{-2}\|a\|^2+\|\nabla_{\rm box}a\|^2\le C\|dy\|^2 .
$$
Indeed $\|da\|^2+\|d^*a\|^2$ is the sum of the internal difference squares plus the two boundary squares normal to each component. To see this write $B_i$ for the interval difference matrix in coordinate $i$. Mixed terms cancel by tensor commutation. The block for component $j$ has $B_jB_j^*$ in its own axis (zero exterior endpoints), plus $B_i^*B_i$ on each other axis. Telescoping from a zero endpoint proves the $b^{-2}$ term.

Extend each tangential component to four dimensions, with $t$ its signed normal distance from the box's plane. On a spatial side facet this distance is spatial, distinct from the tangential physical time coordinate. For each edge base $x$ in that component's box let $d_x$ be one plus its minimum distance in the three axes to the sides of this base array. For each spatial side facet additionally replace $d_x$ by $\min(d_x,1+|x_{\rm time}|)$, since the slice at time zero meets the range of this facet's tangential coordinates. Give the extension value
$$
 \widetilde a(x,t)=a(x)(1-16|t|/d_x)_+ ,
$$
zero outside this column array. It agrees on the box and vanishes on the other eight graphs. For perpendicular facets the other plane lies beyond a tangential end of this base array. The same holds extending the slice toward a side facet. In the reverse direction the extra minimum restricts the taper at time zero to normal distance zero, away from the slice graph. For parallel planes the separation is at least $b$, exceeding the taper width. Sum the extensions over graphs. The energy of a sum of nine extensions costs at most nine times the sum of their energies. For a single component the normal difference squares cost at most $C\sum |a(x)|^2/d_x$. In tangential differences the taper changes by at most $C/d_x$ across neighbors with comparable widths, on $O(d_x)$ levels. The outside jump is at $d_x=1$. Thus
$$
 \langle\widetilde a,\Delta\widetilde a\rangle
 \le C\left(b\|\nabla_{\rm box}a\|^2+\sum_x |a(x)|^2/d_x\right)
 \le C\log(2b)(b\|\nabla_{\rm box}a\|^2+b^{-1}\|a\|^2).
$$
For the second bound sum along each coordinate line, using the harmonic series from each end and from the internal time-zero plane where applicable and
$\sup|f|^2\le C(b^{-1}\sum |f|^2+b\sum|\nabla f|^2)$ by averaging and telescoping. Finally $C_0\widetilde a=y$. Green Cauchy against $C_0^*v$ gives $|v^*y|^2\le (v^*\Sigma v)\langle\widetilde a,\Delta\widetilde a\rangle$ by the Fourier symbol. This proves P33.8. In particular
$$
 E\|\Sigma^{-1/2} L\|^2\lesssim b^4/\lambda . \tag{P33.9}
$$
The common spatial field and all walls use the same $\Sigma$. Separate inverse bounds for the blocks would not justify this step.

## 5. Entropy at a small smoothing time

Set $W=\Sigma^{-1/2}X$, $l=\Sigma^{-1/2}L$, $D_2=\Sigma^{-1/2}D_1\Sigma^{-1/2}$. For standard independent Gaussian $g$ put $a=e^{-s}$, $q=\sqrt{1-a^2}$, $W_s=aW+qg$. The relative score of $W_s$ against the standard Gaussian is
$$
 E[a l+(a^2/q)D_2 g\mid W_s].
$$
Indeed test against a smooth compactly supported vector field, integrate the Gaussian part by parts, and apply P33.3 to the remaining $W$ term. Its main divergence cancels. Integrate the defect derivative back against $g$. The relative Fisher information is bounded by $2a^2 E|l|^2+2a^4 E\|D_2\|_{\rm HS}^2/q^2$.

At each fixed cutoff, $W$ is bounded. For $s>0$ the Gaussian mixture density $p_s$ solves $\partial_s p_s=\operatorname{div}(\nabla p_s+x p_s)$ by differentiating its kernel. Integration by parts against $\log(p_s/\gamma)$ gives minus that Fisher information as the derivative of relative entropy to the standard Gaussian $\gamma$. All derivatives on compact positive time intervals have Gaussian tails and the logarithm grows at most quadratically. The terminal entropy tends to zero by convexity from the conditional Gaussian formula. Integrating from $s_0=\lambda^{-12}$ to infinity, using P33.5 and P33.9, gives for $X'=\Sigma^{1/2}W_{s_0}$
$$
 D(\operatorname{law}(X')\Vert\mathcal N(0,\Sigma))
 \lesssim b^4/\lambda+b^6/\lambda^2\lesssim b^2 . \tag{P33.10}
$$
Only the derivative error pays the extra $\log(1/s_0)$.

To return to the raw law, use separate independent Haar vertex rotations on every graph of the exact $V$ tuple. This recovers its raw marginal by gauge invariance, since the rooting is a vertex transform conditional on the original field. Then apply independent left noises of density proportional to $\exp((\operatorname{Re}g-1)/r^2)$ with $r=\lambda^{-3}$ on each link. Denote the joint output law by $P$. Denote by $Q$ the same channel from $Z\sim\mathcal N(0,\Sigma)$ with rooted links $\exp(Z_e/\lambda)$, trees fixed at identity. Disintegration over $X'$ and the chain rule give
$$
 D(P\Vert Q)\le D(\operatorname{law}(X')\Vert\mathcal N(0,\Sigma))
       + C r^{-2} \sum_e E|V_e-\exp(X'_e/\lambda)|^2 .
$$
Indeed condition the actual rooted links on $X'$ and use identical random Haar rotations in comparing the two noise kernels. The single-noise divergence bound follows from linearity of its log density and the scalar mean as in L30 §8. Each expected squared error is bounded by
$$
 C\left[(b/\lambda)^{24}
     +\lambda^{-2}(s_0^2 b^2+s_0 b)\right]
$$
by the chart tail, Lipschitz exponential, strip second moment and $\Sigma_{ee}=O(b)$. Even the summed amplified term is $O(1)$. The loss in true information from the noises is at most $C\lambda^2 b^3 r^2$ by the translation entropy proof of L30 §4 (six incident plaquettes per shifted link). No projection onto a typical environment is made.

Under $Q$, each tree cycle reads only its own graph of an infinite Gaussian one-form of covariance $G$. Hence the two groups $U,S$ use independent local channels. The Gaussian Rényi bound of L30 §8 and the entropy variational inequality give
$$
 I_P(U;S)\le 3 D(P\Vert Q)+\tfrac32 I(A_0|_U;A_0|_S)
 \lesssim b^2 .
$$
The last Gaussian information is $O(b^2)$ by the exit variance argument in L30 §5 and SH30, enlarging to all boundary basepoints. With the evenly distributed remainder, each interval has length at most $3b/2$ eventually, so every layer of fixed distance to the boundary in the slice has $O(b^2)$ sites. Thus $I(U;S)\lesssim b^2$ and the tile count proves P33.1.

## 6. Replica costs and limitations

In either sector consistently, for $p=Z_{2u}/Z_u^2$ and $H_*=C n^3\beta^{-1/4}\log^C(2\beta)$ one gets $p\ge e^{-2H_*}$ and $\operatorname{rank}_{E_{\rm lat}\le E}\le e^{uE+H_*}$. The L30 §6 overlapping-pair estimator therefore suffices with $O(\epsilon^{-2}e^{H_*})$ iid complete circles per constant-confidence batch for relative accuracy $\epsilon$, given exact marginalized arc ratios. Its shared-index second moment uses $\operatorname{Tr}[(T^u/\operatorname{Tr}T^u)^3]$, bounded by $p^{3/2}$. This is a sufficient budget, potentially exponential. Computing all pairs costs quadratically many marginalized ratios. No Wilson samples are produced by the analytic auxiliary Gaussian or by reusing one trajectory. This does not replace ST32's cyclic packet trace by a Kronecker power.

For nonzero massless scalar oscillators on a spatial torus the log heat in lattice units is $O((n/u)^3)$ by expanding the logarithm and summing the exponential radial tail, so the model passes P33.1. At physical period $au=c\log L$ and $na=L$, the modes $0<|j|_\infty\le L/(12au)$ give log heat at least $c'(L/\log L)^3$. This violates GA30.5. The example is outside Wilson. P33.1 still scales with spatial volume at fixed coupling. What is missing is suppression across growing physical time after conditioning on the earlier slice tiles. No matched gap or vacuum assertion follows.

## 7. Method and source scope

The earlier methods [L30](lift30.md), [SH30](shell30.md), [GA30](activation30.md) and [ST32](simultaneous32.md) motivate keeping the same probability law for all insertions and charging any independent copies. Here a first attempt used quadratic transport to a Gaussian followed by link smoothing as in SH30. Its divergence cost includes the inverse noise variance. The second attempt (P33.3–10) instead pays the operator conditioning on both indices before the entropy integral. Related Gaussian interpolation methods are due to [Nourdin, Peccati and Swan](https://arxiv.org/abs/1304.1255) and [Ledoux, Nourdin and Peccati](https://arxiv.org/abs/1403.5855). The calculation with random drift and a positive starting time is included above. Repository main and open-PR searches for Wilson subextensive heat, cyclic Wilson entropy, Wilson Hodge entropy and Wilson strip fourth found no direct counterpart in the returned results. No priority claim.

Reopened Levent Alpöge's [November note](https://alpo.ge/remark.pdf), pp. 1, 3–4, especially p. 4 items 8–10, 12 and 14–16. Iterated theta lifts for multiplicity, a common Bessel period, and costs and averaging over characters are separate ingredients of that outline. This suggested using the single conditional law and paying for its joint inverse covariance. The [December source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Sutherland's project-zeros checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) describe the separate Alpöge–Anonymous–Claude release of December 12. Continued the reading beyond L30 in the unofficial Deicyde/alpoge-dec14 mirror at e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92.

* [M24888 lines 141–213](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M24888.lean#L141-L213), blob c01a8f45aea3c8b2a0d76563f32d2d218b00e5f6. Lines 155–167 assemble product-index coefficients by successive differences and reconstruct the target function, 174–194 verify the uniform modulus and tolerance bounds before applying the approximation step, 198 onward enlarge its parameters.
* [M77734 lines 113–175](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M77734.lean#L113-L175), blob 2a835af352a5c77b47046bbcad95e09fe1d9e46f. Lines 121–135 bundle data and the rounded replication count. Lines 136–142 feed one indexed family into several estimates, 150–168 enlarge the common bounds by maxima and charge them by sums.

Neither number-theory argument is a premise. I have not compared the mirror with the official archive or replayed Lean. [Finite diagnostics](period33.py) test the cycle, Hodge, support, conditioning and entropy computations, without establishing the Wilson moment inputs.

The first taper design missed the internal time-zero plane on side walls. Section 4 includes its cost. The finite test rejects the untapered version and checks the common-cutoff cycle identity, the asymmetric score and the overlap. Reproduce with `OPENBLAS_NUM_THREADS=1 python3 -E period33.py` in this folder using NumPy (here 2.3.5).
