# PS222b. Row prediction of every signed time increment

27 December 2026 UTC. Working argument on the stationary infinite-volume pure four-dimensional Wilson Gibbs law at fixed finite $\beta\ge1$. As in [QL221 §2](likelihood221.md) put $q_*(u)=\liminf_{s\to\infty}s^{-3}i_{s,u}$ for $u\ge1$. No existence of an entropy-density limit is needed.

Let $F$ be a fixed real gauge-invariant row polynomial, centered by its actual mean. Let $X_t$ denote the **entire** row at time $t$ and $\nu_F$ the single-row spectral measure of $F$. The compensated test of [PS221c](matching221_gibbs.md) can use the entire list of optimal row predictors. The first inequality below uses [QL221 (6)](likelihood221.md) and [RG219 (5), §3](gradient219.md). The equality uses in addition the ordinary-cut conditional identity in [PH70 §1](phase70.md).
$$
 \begin{split}
 q_*(u)&\ge c_F\sum_{k\ge0}
     \left\|E[F(X_{-k})-F(X_{-k-1})\mid X_u]\right\|_2^2\\
 &=c_F\int_{[0,1]}z^{2u}\frac{1-z}{1+z}\,d\nu_F(z).
 \end{split}                                                       \tag{1}
$$
Here $c_F>0$ depends on the fixed polynomial before centering, independent of the law, $\beta,u$. In particular the factor is linear in the transfer loss at the upper endpoint. The spectral measure is used once without squaring its weight.

## 1. Test first on finite row patches

Fix $w\ge1$ and $n$ large enough for the mark. Write $D_{i,k}=F_i(X_{-k})-F_i(X_{-k-1})$ for spatial translates, $0\le k<w$. Put $Y_{i,k}=E[D_{i,k}\mid X_u \text{ on the side-}n\text{ patch about }i]$, using translated versions. These are bounded measurable functions of the second row. Finite marginal densities are positive and bounded at fixed parameters by DLR. Choose $N$ interior centers in the side-$s$ cube with the marked link sets of $F_i$ disjoint and all patches inside. For fixed $n$, $N/s^3$ has a positive limit depending only on the spacing of $F$, since the patch margins need only exclude boundary centers. There is no separation requirement on the predictor patches.

On the two arms of QL221 (6) of width $w$, hold the second arm fixed. On each bond of the first arm apply RG219 (5) to $F_i$ with coefficients $\pm\lambda Y_{i,k}$, the sign chosen for the orientation of the difference. Each product between the convolution square roots costs at most $\exp(C_F\lambda^2\sum_i Y_{i,k}^2)$ in operator norm after including the quadratic compensation from the pointwise bound. Use the physical gauge projection as in RG219 §3 between the two unit $\sqrt p$ ends of QL221 (6). The second arm has mass at most one. Hence the exponential integral against the reference product with exponent
$$
       \sum_{i,k}(\lambda D_{i,k}Y_{i,k}-C_F\lambda^2Y_{i,k}^2)
$$
is at most one, for every real $\lambda$. This holds for measurable second-arm functions regardless of gauge choice, since they enter only as fixed coefficients on the first arm. Apply the entropy inequality with the actual two-arm law. By orthogonality of conditional means, $E D_{i,k}Y_{i,k}=E Y_{i,k}^2$, so
$$
 N(\lambda-C_F\lambda^2)\sum_{k=0}^{w-1} E Y_{0,k}^2
             \le i_{s,u}+C_\beta(u+2w)s^2.
$$
Take $\lambda=1/(2C_F)$ with $C_F\ge1$ and let $s\to\infty$ at fixed $\beta,u,w,n$. Then let $n\to\infty$ by convergence of conditional projections in second norm, and finally $w\to\infty$ by nonnegativity. This proves the lower bound in (1).

## 2. The extra premise and its use

The ordinary-cut identity identifies the two time halves as conditionally independent given the whole row, with identical distributions after reflection. Thus on invariant row functions the stationary transition $P$ is the positive self-adjoint physical time contraction and the conditional mean in (1) is $P^{u+k}(I-P)F$ in row coordinates. Summing its squared norm gives the displayed integral by the geometric series, including zero contribution at $z=1$. The identity is essential here. Positivity alone, for a reflection-invariant row subspace smaller than the reflected Hilbert space, gives only a projection of the shifted state, in the wrong direction for this lower bound.

For clarity the ordinary identity has a short proof using the joining method of the [OpenAI two-slab worker (704)–(708)](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/65a58dd12f9765c646245edb9d7faff672a9a409/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md#gluing) and [CU52 §§1–3](continuum52.md). No diagonal plane is needed. At each block length $l$ join copies of the actual $l$-step strip law in succession by sampling conditionally on the entire entering row. Stationarity of the entering and exiting marginals gives a consistent two-sided law periodic in time by $l$ and invariant under spatial shifts. No reflected copies are needed since the starting law is stationary.

Here are details of the entropy comparison in this case. Use spatial side $L$, $lL$ steps, product probability Haar on all forward links in the box including the final spatial row. Let $d$ be the liminf of the actual divergence per $lL^4$ sites, finite by bounded interaction and DLR. For any side $b$ patch the conditional divergence of the $l$-step strip record there, including the outgoing row and omitting the entering row, given the entire entering row, has expectation at most $lb^3d$. Indeed reveal successive strips in the original box, tile each spatial layer of each strip jointly into disjoint copies of the side-$b$ record, and first condition each copy only on a fixed enlargement of its entering patch. Against product Haar, the joint conditional divergence dominates the sum on disjoint patches. Less conditioning decreases the mean. Boundary copies contribute no required lower bound, and the number of retained copies divided by $L^4$ tends to $b^{-3}$. Take liminf and then increase the conditioning patches to the entire entering row. Convergence follows from the variational formula for relative entropy on increasing sigma fields, or from bounded conditional densities of the fixed record by DLR and martingale convergence.

For the joined law bound the divergence from above by revealing the first row at cost $O_\beta(L^3)$, then conditioning each strip on the full preceding strips. The bound just proved with $b=L$ gives limsup per site at most $d$. All interior Wilson plaquette means agree with the original law since each plaquette fits in a prescribed strip. Relative to the free Wilson box the original law has divergence $O_{\beta,l}(L^3)$ by the boundary comparison. Subtracting the divergences and cancelling the common free normalization proves the joined law has divergence $o(L^4)$ from the same free box. This enforces DLR. For each fixed finite link set and finite exterior list containing the plaquette neighbors, tile a positive density of disjoint enlarged copies by period shifts in the interior. Condition the test sets on their common complement. The free reference conditionals are a product of the local specifications. Lower bound the total divergence by the sum of the conditional divergences, then condition down to the listed neighbors and exterior data for each copy. Every term is identical by periodicity and therefore zero. Exhaust the exterior lists.

The joined law is dominated by $l$ times its stationary time-orbit average, itself Gibbs. Its density in that average is fixed by $l$-step time shifts, hence by all shifts by CU52's raw fixed-algebra assertion. The joined law is therefore stationary. For any bounded time window crossing a seam choose $l$ larger than the window length. By stationarity its full law, including the entire seam row, is that of a window strictly inside one strip and agrees with the original law. Conditional independence at the seam transfers, then increasing windows yields the identity on both half-lines. Reflection symmetry follows from CU52 and finite gauge averaging. This explains exactly where the extra infinite-row input used in (1) enters.

## 3. Consequence for the Wilson scalar

For the uncentered magnetic sublist of [PS222](physical222.md) divided by $\beta$, the polynomial coefficients are fixed. Use its actual centering in (1). Applying the positive differences from PS221c with $R=\lfloor\beta^{1/6}\rfloor$ and $d=\lfloor c_0 R\rfloor$ gives
$$
 \begin{split}
 q_*(u)&\ge c\beta^{-2} \int z^{2u}\frac{1-z}{1+z}\,d\nu_B(z)\\
 &\ge c'\beta^{-2} R^{-9} e^{-Cu/R}.                               \tag{2}
 \end{split}
$$
Indeed $(1-z^d)^2\le d(1-z)$ and $\int z^{2u}(1-z^d)^2d\nu_B\ge cR^{-8}e^{-Cu/R}$ by the magnetic two-lag estimate at the enlarged radius. This gains eight powers in the prefactor over PS222 (12), still with a lattice rate of order $1/R$. For $1\le u\le \lfloor c_0 R\rfloor$ one can improve this to $q_*(u)\ge c\beta^{-2}(1+u)^{-9}$ by using $d=\max(u,d_0)$ with fixed sufficiently large $d_0$. The same two-lag magnetic comparison is uniform for $d_0\le d\le c_0 R$, and $2u\le2d$. The linear spectral bound works at every lag.

In particular, writing $C_{B,+}$ for the return of the magnetic mark above all time invariants, (1) and Jensen give the same-divisor inequality
$$
 \frac{C_{B,+}(2m+j)}{C_{B,+}(2m)}
 \ge \left(1-\frac{C\beta^2 q_*(m)}{C_{B,+}(2m)}\right)_+^{j},
 \qquad j\ge1 .
$$
Indeed normalize $z^{2m}d\nu_B$ on $[0,1)$, use $1-z\le 2(1-z)/(1+z)$ and apply convexity to $z^j$. Thus bounded $m\beta^2q_*(m)/C_{B,+}(2m)$ would suffice for a positive lower at $j=m$. This condition can be much stronger than a physical edge. Even a scalar with return of order $m^{-8}$ would need $q_*(m)=O(\beta^{-2}m^{-9})$ in that test. No such bound, physical lower edge at logarithmic running or total continuum identification follows.

There is a separate longer conditional window. If the separated two-point conclusions of [MC106 §§1,6](match106.md) hold on the chosen laws, with all its extra raw Markov, reversal, moment and transfer inputs, put $r=\lfloor\beta^{0.250025}\rfloor$. They give $r^8 C_B(jr)\to a_B j^{-8}$ for fixed $j=1,2,3,4$. Indeed restricting the incident list of [MC105 §1](match105.md) to magnetic orientations halves its free return $9/\pi^4$, and replacing $\beta/4$ by $\beta/24$ gives another factor $1/36$ in covariance. The two differences at $r,2r$ and the spectral argument above then give (2) with $r$ in place of $R$. This conditional substitution uses the actual MC106 sequence of laws. Its auxiliary estimates have not been established here. In particular PS222 does not supersede that longer window under its stated premises.

For the geometric factor take a reversible two-state chain with uniform signs and correlation $z\in[0,1]$. The predictor of the sign difference given the sign at $u$ is exactly $z^{u+k}(1-z)$ times that sign. Now observe only its product with an independent sign of mean $a$ refreshed each step. This outside control still has positive spectral measure $a^2\delta_z+(1-a^2)\delta_0$, and reflection positivity follows by lifting to the product chain. The observed predictor acquires a factor $a^2$ by conditioning, so its **squared** norm has $a^4$ in place of the spectral expression's $a^2$. The two differ for $0<a,z<1$. This checks exactly why an arbitrary projection onto a row cannot be substituted in (1). The [finite tests](physical222b.py) enumerate the joint sign law, check the denominator and show the failure of a plain one-sided spatial average on a staggered mode. No independent review or numerical verification of the analytic estimates.

[SC172i §1](screen172i.md) also supplies the whole-row Markov property on its history estimates, by sending the future distance to infinity at fixed history and increasing the history last. The separate argument in §2 above is a variant of the prior joining calculation, not an additional claim to priority. In its specific-entropy comparison, the liminf along the chosen boxes is sufficient. The joined law has limsup per site at most $d$ while the original has liminf $d$, so the difference has nonpositive limsup. The original divergence to the free law is a surface term and the joined divergence is nonnegative. The conclusion therefore needs no interchange of a liminf and a supremum.
