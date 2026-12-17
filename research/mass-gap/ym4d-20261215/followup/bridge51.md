# BP51. A dyadic stationary estimate for the two earlier Wilson criteria

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead51. Same-family working argument with an adversarial reading by pressurecritic51 and the small-terminal-field test by recordmain51. This compares directly to the mathematical notes on main and at the live hard-route head. It does **not** assume that the unsmoothed [MC35](matching35.md) signal survives on the older family's coupling schedule. Section 4 gives an obstruction on the actual Wilson measure to paying for the labels by their cardinality.

## 1. A common finite inequality

Ordinary isotropic pure Wilson SU(2) on an even spatial side $n$ in four dimensions, probability Haar and half trace, spacing $a$, physical side $L=na$. Use all gauge-invariant states, no momentum projection or flat projection. For fixed positive coupling at a cutoff write
$$
   M_a(t;L^3)=\operatorname{Tr}R^{t/a},\qquad
   H_a(t,L)=(t/L)^3\log M_a(t;L^3)
$$
at positive lattice times, including the constant and dividing by **that cube's** physical Perron power. Stationary time first for the law being tested. $M_a$ itself uses a periodic time trace. Use [HS51](static51.md) at $t/a=2N$ divisible by four, $s=k=N/2$. In its notation assume (2) with
$$
      A_0/(1-\tau)\le \alpha t/a,\qquad
      b_*=\max_i\{E_{\mathcal R}b_{D_i}+I_{\mathcal R}(D_i;Y)\}.
$$
The law in (2) is that of a single stationary pair observed at noise variance $\tau$, with component choices allowed to depend on this target time. The **charge** above uses the actual expanded path under the HS51 tilt from $t/2$ to $t$. Keep the same coupling throughout. Then
$$
 \boxed{\quad H_a(t,L)\le
        \frac{16}{1+(1+a/(\alpha t))^{t/(2a)}}\,H_a(t/2,L)
              +(t/L)^3 b_* .\quad}                                  \tag{1}
$$
This follows by multiplying HS51 (3) by $(t/L)^3$ and increasing $1-\theta$ to one only in the nonnegative charge. A fixed
$$
              \alpha < \frac1{2\log 15}
$$
gives strict contraction after refinement, e.g. $\alpha=1/6$ gives $16/(1+e^3)<0.76$. Thus the gradient constant may grow **linearly with the physical test time** in lattice units. It need not stay of order $1/a$ at arbitrarily large times. This is significant for the infinite-volume version since the charge can also diverge. The inequality at the indicated constant remains open.

## 2. One seed on main, or the November pressure

Choose $t_i=2^i t_0$, $t_0>0$ fixed sufficiently large for whatever initial bound is actually available. Take $t_{0,a}$ an even mesh approximation, $t_{i,a}=2^i t_{0,a}$. For fixed finitely many $i$ refine first. A bounded rounding change may also be used with the continuous ordered limits in the other notebook. The rate in (1) is then uniformly $\le\eta<1$ on every sufficiently fine mesh. The spatial side and the coupling must remain common to the two times compared. The two applications have different quantifiers.

**A. Seed at a fixed physical size.** On cubes $L_{r,a}=2t_{r,a}$ let $\limsup_a H_a(t_{0,a},L_{r,a})\le C$ uniformly in $r$ along the chosen trajectory. Here and below $\limsup_a$ means $a\downarrow0$ on that family. Assume (1) with the indicated hypotheses at every $1\le i\le r$ on this cube, with the upper limit of $(t_{i,a}/L_{r,a})^3 b_*$ at most $\epsilon_i$ uniform in $r\ge i$. Then
$$
 \limsup_a \frac18\log M_a(t_{r,a};L_{r,a}^3)
       \le C\eta^r+\sum_{i=1}^r\eta^{r-i}\epsilon_i .                \tag{2}
$$
It suffices that $\epsilon_i\to0$, or that the right side at one finite $r$ is strictly below $\tfrac18\log(1+1/5041)$. In the former case choose a sufficiently large **fixed** $r$ before refining. This gives $M_a-1\le s_*<1/5041$ eventually, with a single strict margin and bounded seed size in physical units.

This is exactly the input of [Theorem S on main][seed]. To recall the mechanism, write $S(u;V)=M_a(au;V)-1$ in step units with spatial volumes in lattice coordinates for this sentence. Stretch each of the three sides from $2u$ to $4u$ at time $u$. The factor four on each log count in Lemma E gives $S(u;(4u)^3)\le(1+S(u;(2u)^3))^{64}-1$. Time doubling squares the upper by the nonnegative spectral sum. For $x\le1/640$, $(1+x)^{64}-1\le71x$. Hence iteration bounds the excited heat at the doubled shape by $5041x^2$, giving a physical rate at least $\log(1/(5041s_*))/\sup_a t_{r,a}$. [Proposition P][limit] passes through the specified admissible volumes, then needs its continuum, matching and totality hypotheses. The proof on main also treats center-even limits via [EV-L and S-w][ev]. Applying (1) to a smaller projected heat alone would not give the full periodic seed here. The terminal label charge required by this version can be very small.

**B. Infinite-volume pressure.** Alternatively use the ordered full lists in [the other branch's (3459)][def], namely
$$
          \Pi(t)=t^4p_1(t)=\lim_{L\to\infty}\lim_{a\downarrow0}
                                  H_a(t_a,L_a).
$$
Retain all the matching, representative and existence hypotheses of that setting. Fix **one joint pressure representative and one supported character family** for the entire argument, including the final pressure test. The initial $H_a$ is bounded in the relevant refining limit under [Theorem 795 (1692)][area] at fixed $t_0$ above its floor. For each fixed $i$ compare the two times on the same increasingly large cubes, with (1) and
$$
       \limsup_L\limsup_a(t_{i,a}/L_a)^3 b_*\le\epsilon_i,\qquad
                                  \epsilon_i\to0 .                  \tag{3}
$$
The cubes may be selected separately at different $i$ only if **both** endpoint limits are the values of that one representative. Agreement of neighboring estimates at just a shared time would not suffice. In particular a number of components $\exp(o(L^3))$ and maximum defect $o(L^3)$ for **each fixed** $i$ in the ordered limits suffice. The little-oh in volume must survive refinement. A bound containing a divergent power of the inverse spacing is inadequate.

Passing through (1) gives $\Pi(t_i)\le\eta\Pi(t_{i-1})+\epsilon_i$. Iteration forces $\Pi(t_i)\to0$. By [Theorem 794 (1689)][mono] with no spectators, $\Pi(t)\le(t/t_i)^2\Pi(t_i)$ for $t_i\le t\le2t_i$, hence $\Pi(t)\to0$. For clarity about the final implication, in [the pressure test (3502)][past] $F(s)=\Pi(2^s)$ on $s\ge s_0$, extended by zero below $s_0$ in integrals. This $F$ is bounded by a fixed $K$ using monotonicity on the initial finite interval and the tail just proved. Its past integrals are at most $Kh$. Take the positive smallness threshold for that $K$, exponent zero, **then** choose a sufficiently late $t_i$. Thus the hypotheses on pressure of [Theorem 1731 (3615)][pressure] hold. Subject to its other inputs this gives a gap in every supported simple-vacuum character there. It does not make a mixture simple or identify the stationary completion of the present branch. The pressure proof uses much less control of the labels near the largest volumes than (2).

Both arguments use an existing heat or pressure criterion downstream. Neither supplies the needed component estimates, proves those other constructions or replaces their checks. The initial area bound alone gives $O(L^3/t)$ on log heat, which would permit $O(t^2)$ on scaled pressure.

## 3. Sharpness tests for the step

A positive constant scaled pressure with vanishing normalized charges cannot satisfy (1) at the strict rate. For example in the comparison of independent bosonic modes with dispersion $|p|$ in three spatial dimensions, omitting the zero mode,
$$
       \lim_{L\to\infty}H(t,L)
       =(2\pi)^{-3}\int_{\mathbb R^3}-\log(1-e^{-|p|})\,dp>0 .
$$
This follows by Riemann summation after rescaling, with a logarithmic origin singularity controlled by dyadic shells and an exponential tail. Thus the proposed sufficient estimate discriminates against the massless gas. At the coefficient threshold the **scalar recurrence** with zero charges would allow it. For independent signs at a fixed positive energy $E$ with a finite number per unit volume, the scaled pressure is proportional to $t^3\log(1+e^{-tE})$ and the recurrence is consistent on the tail. These are checks of the inequality, not claims about the Wilson component laws.

Adding a single independent sign at vanishing energy can leave (3) and the pressure limit unchanged, yet obstruct the fixed-box seed in (2) if it contributes a second unsplit level. Adding a bit of probability tending to zero changes its visibility on bounded local observables but does not remove its contribution to a trace. These failures distinguish the claims. Neither a drop on doubling a wait nor decay for a selected Fourier mode proves a gap.

## 4. A geometric label cost on actual Wilson slices

One simple way of attempting (2) of HS51 is to partition the input into small metric cells and charge the label by its entropy. Here is a limitation, uniform in the coupling. With $N_0=3n^3$ take the stationary law of
$Z=\sqrt\beta(X+X')$ for $\beta\ge1$. Use the orbit distance in the Euclidean product norm under common gauges, translations and flat signs. For a sufficiently small absolute $\delta>0$, a discrete label whose conditional support lies a.s. in an orbit ball of radius $\delta\sqrt{N_0}$ for each value satisfies
$$
                 H_{\rm stationary}(D)\ge c N_0                    \tag{4}
$$
for large $n$. Randomized labels are allowed. In particular charging by the log count on this raw input cannot give (3). The assertion does **not** lower-bound $I_{\mathcal R}(D;Y)$.

Use $\asymp n^3$ edge-disjoint elementary spatial squares on one slice, for instance the $1,2$ squares rooted at sites with all three coordinates even. Select the outgoing first-direction link at the root of each. Call a square good when all four link lengths of $Z$ are $\ge c_0\sqrt\beta$ for a sufficiently small fixed $c_0$. With probability at least $3/4$ at least half the squares are good. To verify this first at large $\beta$, in a finite periodic Wilson box of four-volume $V$ restrict all links to a ball of radius $\beta^{-1/2}$ about the identity. Probability Haar costs at most $C V(1+\log\beta)$ in negative log and $\beta\sum h_p\le C V$ there, with $h_p=1-\operatorname{Re} U_p$. Nonnegative relative entropy therefore bounds the full expectation of $\sum h_p$ by $CV(1+\log\beta)/\beta$. Each orientation has translation-invariant nonnegative terms. The time-like plaquette is $1-X_e\cdot X'_e$ in temporal gauge across this step, so the probability of a small sum is uniformly small at large $\beta$. The finite periodic pair after temporal gauge on this single crossing has density proportional to $T_{\rm raw}(x,x')(\Pi_{\rm gauge}T_{\rm raw}^{M-1})(x',x)$ for time period $M$. The complementary arc tends after normalization to the Perron projection in Hilbert–Schmidt norm at fixed $n,\beta$, so by Cauchy the pair law tends to $q$ in total variation. This passes the event estimates to stationary time first. For $1\le\beta\le\beta_0$ condition on all links except that one spatial link. Its probability Haar density is proportional to $e^{\beta a_e\cdot x}$ with $|a_e|\le6$, so taking $c_0$ small bounds the probability of the antipodal cap uniformly. Apply the union bound per square and Markov to the bad fraction.

Condition on all links other than the selected ones in the original slice. The selected variables are independent since no plaquette contains two. One may fix the time links in this step to identity using only nonselected variables. We need a uniform estimate for a single variable $x$ with density proportional to $e^{k v\cdot x}$, $|v|=1$, $0\le k\le6\beta$, with the opposite link $x'$ fixed. Put $y=(x+x')/|x+x'|$ and take $U$ any fixed unit quaternion. For any interval of length $l$ the probability that
$$
       |x+x'|\ge c_0,\qquad \arccos(\operatorname{Re}(Uy))
                 \text{ belongs to that interval}
$$
is at most $C\sqrt\beta\,l$. The same holds with $y$ inverted. Indeed the $x$ density is at most $C(1+k)^{3/2}e^{-k|x-v|^2/2}$ by integrating a radius $(1+k)^{-1/2}$ cap about $v$. The change $x=2(y\cdot x')y-x'$ on the allowed hemisphere has bounded Jacobian and a Lipschitz inverse at the fixed lower cutoff. Choosing an allowed point minimizing the distance of $x$ to $v$ bounds the resulting density by $C(1+k)^{3/2}e^{-c k|y-y_*|^2}$ there. On the sphere of polar angle $\theta$ in $S^3$ the integral of the last exponential against the surface element is $\le C/(1+k)$ uniformly. Indeed the parallel two-sphere has radius $\sin\theta$, its area in any Euclidean ball of radius $r$ is at most $Cr^2$ by the cap formula, and integration of the exponential gives the bound. This proves the estimate.

Now fix a proposed orbit center. On a good square where all four entry errors after alignment are at most $\epsilon$ with $\epsilon<c_0/2$, the conjugacy angle of the product of normalized links differs from the corresponding center angle by at most $C\epsilon/\sqrt\beta$. This follows by normalization, telescoping the product and using the spherical distance to the identity. A flat twist cancels, and gauges only conjugate the product. A zero entry in the center makes this comparison event impossible. Once the spatial translation is specified, the preceding interval test thus bounds each conditional probability by $C'\epsilon$. Reversing link orientation or cyclically ordering a square does not affect the proof. If the field is within the proposed ball, at most $\delta^2 N_0/\epsilon^2$ squares can have such a large error on an edge. On the high-probability event above this leaves at least a quarter of the squares good with all small errors, for $\delta$ sufficiently small. Sum over subsets and $n^3$ translations. Choosing $\epsilon$ small first bounds the probability of this intersection with **any fixed ball** by $e^{-cN_0}$. Condition on the high-probability event. Every label has conditional probability at most $(4/3)e^{-c N_0}$, which proves (4) by conditioning entropy on the event indicator.

For $0<\tau<1$ the same obstruction holds for small balls of radius $\delta\sqrt{\tau(1-\tau)N_0}$ even under the **tilted** path at any occurrence of $W_\tau$. Given the neighboring $X,W_1$ in (1), introduce the other raw slice privately using its conditional law. Brownian bridging then leaves spherical Gaussian noise of variance $\tau(1-\tau)$ around the conditional mean of the bridge, also with the endpoint tilt since this interior conditional law is unchanged. At the other occurrence use the reversed orientation. Each independent four-coordinate block's Euclidean norm has a density at most $C/\sqrt{\tau(1-\tau)}$ uniformly in the center. This follows by the same spherical cap integration in dimension four, with surface measure in a ball bounded by $Cr^3$. The $N_0$ norms must lie in one real $N_0$-ball up to $n^3$ translations. Its volume at the indicated radius is at most $(C\delta\sqrt{\tau(1-\tau)})^{N_0}$ by Gaussian integration. This proves the small-ball assertion. It is a reason to keep information instead of paying for all coordinates. For example an independent label can have arbitrarily large entropy with zero information.

### Why global control on small terminal fields alone will not close the other route

This is a separate observation of recordmain51 using the actual two-step model of [the nonidentity control on main][small] and its [original disintegration][partial]. Use that note's notation in this paragraph. After conditioning on $U_1$, every retained terminal link kernel has probability Haar density
$$
 \frac{\exp(\kappa u\langle V_e,M_e\rangle)}{Z(\kappa u|M_e|)}
                    \ \ge e^{-2\kappa u}
$$
since $|M_e|\le1$. On the terminal four-torus of side $m$ choose at least $N=\lfloor m/2\rfloor^2m^2-7$ edge-disjoint elementary squares avoiding the seven deleted edges, at large $m$. Pair coordinates consecutively in the two active directions. Let $0<4\epsilon<2$ and $b_\epsilon={\rm Haar}\{U:|1-U|>4\epsilon\}>0$. If a single gauge can put every retained link within $\epsilon$ of identity, each of these plaquette holonomies has distance at most $4\epsilon$ from identity by telescoping and conjugacy invariance. Given the other three links, each plaquette test fails with probability at least $b_\epsilon e^{-2\kappa u}$. The terminal links are conditionally independent, so under the unconditioned terminal marginal
$$
 \Pr(\text{this globally small event up to gauge})
             \le(1-b_\epsilon e^{-2\kappa u})^N .                   \tag{5}
$$
It tends to zero in the volume limit at **fixed** finite $u$. The bound alone does not give that limit if $u$ grows with $m$. If a further product kernel of the same form at strength $\kappa u$ is inserted, each old edge entering at most $D$ new factors, condition also on its entire output. The old single-link conditional density given all other old links and the hidden input is at least $e^{-4\kappa u(1+D)}$, by bounding both numerator and normalizer. Use one distinguished link per square and successively condition on all the other links to get (5) with that smaller factor, without asserting independence. This extension requires precisely that bounded participation and kernel hypothesis.

The compact conditional theorem on main is unaffected. Its derivative estimate is on a restricted set of fields. For fine observables the unrestricted covariance splits into the mean conditional covariance **and** covariance of the conditional means. The latter still needs control, and the conditional calculation keeps the derivative of the normalizing denominator. Equation (5) makes precise the cost of trying to work only on the globally small set in the stated volume order.

## 5. Consequence for choosing a trajectory

The [unsmoothed probe bound RH41 (1)–(2)](rh41.md) and the [other notebook's (493)][schedule] cannot both support a common positive unsmoothed signal at comparable resolution. If the physical mesh of that schedule obeys $d_j\asymp m$, its selected inverse coupling is $O(\log m)$ in the fundamental convention up to constant rescaling, whereas a fixed MC35 reflected squared norm $q>0$ forces $\liminf\beta_m/m>0$. This conditional comparison needs no empirical running law. It does not identify the two limits. The positive-crossing calibration remains a separate experiment. Sections 1–2 of this note apply without carrying over its signal. They leave the stationary component estimates on the actual matched trajectory and the reconstruction obligations open.

[Finite checks](bridge51.py) · [output](BRIDGE51.txt). The thermal recursion, normalized charge, shell and cell comparisons are diagnostic. No simulation or formal standing. For source comparison see [the other branch's directly checked pressure identity][compare] and its [alternative conditional covariance budget][cube]. The latter adds and divides by $\sqrt2$ at a Gaussian cut. The new input in (1) is a component comparison and path charge on the stationary pair at **all** dyadic scales in one of the two stated orders.

[seed]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/mass-gap/library/gap-crux-restate.md#L170-L219
[limit]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/mass-gap/library/gap-seed-limit.md#L182-L207
[ev]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/mass-gap/library/gap-flux-exercise.md#L449-L517
[def]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f469b373d4e344aa797dc94ad054986e2d90c176/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L52501-L52507
[area]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f469b373d4e344aa797dc94ad054986e2d90c176/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L26702-L26717
[mono]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f469b373d4e344aa797dc94ad054986e2d90c176/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L26662-L26669
[past]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f469b373d4e344aa797dc94ad054986e2d90c176/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L53119-L53184
[pressure]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f469b373d4e344aa797dc94ad054986e2d90c176/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L55128-L55153
[schedule]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f469b373d4e344aa797dc94ad054986e2d90c176/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md#L8085-L8095
[compare]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f469b373d4e344aa797dc94ad054986e2d90c176/.claude/science/physics-loops/ym4d-hard-route-20261030/library/check-november-pressure-carbon.md#L194-L217
[cube]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f469b373d4e344aa797dc94ad054986e2d90c176/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cube-test-astra63/solution.md#L1713-L1743

[small]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/mass-gap/su2-aligned-response/SU2_NONIDENTITY_COMPACT_CONTROL_BOUNDED_THEOREM_NOTE_2026-11-09.md#L32-L67
[partial]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/.claude/science/physics-loops/su2-gauge-aligned-response-20261108/parts/partial-terminal-normalization.md#L26-L82
