# LC47. A direct vacuum filter and a count of occupied momentum boxes

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lagcritic47, same-family exploratory reading of [SL47](lag47.md) at [e2b8c06c](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/e2b8c06cc3a3765f3755d6b2d25dc5c5c3c89609). I found no failing step in the stated conditional SL47 implications. Here is an alternative that drops the short heat hypothesis for simplicity and a separate sufficient test for the edge. The Wilson estimates at the crossing, matching and independent verification are open.

## 1. Two distinct low-spectrum tests

Use the Wilson setting of SL47 §1, including the actual stationary cylinder, even $n$ and bounded local marks. Here $D=1+\log Z_{n/2}$, $S=L/D\to\infty$, and the period need not be logarithmic. For a chosen even period $j$ with $T=j/m\ge1$ and a threshold $0<\eta<1$ take **distinct** neutral eigenvalues $z\in(\eta,1)$ of $X=\Pi_0 R^j$. Put
$$
 s=\#\{z\},\qquad B=\sum_z\log\frac{1+z}{1-z},\qquad
 k=\left\lceil\frac{B+b}{|\log\eta|}\right\rceil,\qquad b\to\infty .
$$
Both $\eta$ and $T$ may vary. A sufficient test for simplicity on the matched bounded local completion is
$$
                    (s+k)T D(D+B)=o(L).                         \tag{1}
$$
For instance choose $j$ the smallest even integer at least $m$ and $\eta=e^{-T\gamma}$ for fixed $\gamma>0$. Then $s\lesssim_\gamma B$. It suffices that $D+B=o(\sqrt S)$ by choosing $b$ slowly divergent. Only the distinct energies below $\gamma$ enter $B$. This imposes no short heat bound above $\gamma$.

Indeed take
$$
 P(x)=x^k\prod_z\frac{x-z}{1-z}.
$$
Its sum of absolute coefficients is at most $e^B$. It has value one at the simple vacuum, vanishes at the listed levels, and is at most $e^B\eta^k\le e^{-b}$ in modulus on the rest of the spectrum, by the spectral theorem including zero. Thus SL47 (6) and this filter give for independent copies $G,G'$ of a sparse row and sets $A,C$ at distance $\delta>0$,
$$
 \Pr(G\in A,G'\in C)
 \le e^{-b}+4e^B Z_{n/2}\exp(-c\delta^2 M).                      \tag{2}
$$
The left side is the pairing with the vacuum projection since each insertion has expectation equal to its vacuum matrix element. Use SL47 (4) with $s+k$ replacing its degree. That proof only needs $2d+(s+k)j<n/2$ and the spacing there. These follow from (1) and the residue split below.

For fixed $t\ge1$ use the [ZC46 (7)](zcritic46.md) cube with side in grid points $r_0\asymp L/(D+t)$, with the small constant and fixed pitch there. Split its rows into residue classes as in SL47 §4 with the new degree. Each has $M\gtrsim_{\delta,t} S/((s+k)T)$, so the right side of (2) vanishes by (1). Partition the value range into intervals of diameter $\delta<1/4$. This bounds $\limsup 2\operatorname{Var}(G)$ by $9\delta^2$ uniformly. Convexity carries it to the full cube average, which is independent of $\delta$. Send $\delta$ to zero. Project onto the initial slice and invert the averaging multiplier as in SL47. The original prediction now satisfies
$$
 \limsup \nu_g((0,c_3/r_0])\le C e^{-t}.
$$
The open endpoint removes exactly $|PF|^2$ in SL47's probability notation. Above this interval the physical wait $S^2$ costs $e^{-c_3 S^2/r_0}=o(1)$. Send $t$ to infinity. By ZC46 (1), the return at $S^2=o(S^3)$ detects the full limiting atom under positive-time Gram matching. This proves simplicity and uniform **absolute** control of the centered return after that wait. The initial, unsmoothed norm need not converge.

**Edge.** Let $\omega_i=e^{i\theta_i}$ denote the eigenvalues for one-link spatial shifts. Choose $p$ the fixed even pitch of ZC46 §2, $r=\lfloor cS\rfloor$ with small fixed $c>0$. For every fixed $\epsilon>0$, any center $\phi\in(\mathbb R/2\pi\mathbb Z)^3$ and joint spectral measure $\mu_g$,
$$
 \mu_g\{x\ge\epsilon,\ \max_i |p\theta_i-\phi_i|_{2\pi}\le 1/(4r)\}
                      \le C_\epsilon S^{-3}.                      \tag{3}
$$
Here the condition includes **all** aliases. Replace $F_r$ in ZC46 by
$r^{-3}\sum_{\ell\in\{0,\ldots,r-1\}^3}e^{-i\ell\cdot\phi}U^{p\ell}F$.
Its translates use the same coefficients. The fourth-power expansion in ZC46 (3) has two conjugated labels and two ordinary labels at each slot. The absolute bound for each fixed list discards all the phases. The half-time comparison still applies to the real product of squared moduli. Thus ZC46 (2)–(5) give the identical bound $O(S^{-3})$ on the mean square of its normalized eighth time difference. Projection to the initial cut multiplies the averaged prediction by $2^{-8}(1-R^h)^8$ with $h/m$ bounded away from zero. This is bounded below on the band. Each geometric sum of phases divided by $r$ has real part at least $\cos(1/4)$ on its arc. This proves (3).

One can strengthen (3) to
$$
 \int_{\max_i |p\theta_i-\phi_i|_{2\pi}\le 1/(4r)}
                    \min(1,x)\,d\mu_g \le C S^{-3}.                \tag{4}
$$
Apply [ZC46 §3 (6)](zcritic46.md) to the modulated average. To verify that step, use cosine and sine weights separately on the even and odd parts of $F$ under reflection about $d/2$. All four real averages have the eighth-difference bound above. The parity and contact calculation depends only on the common time width and the sign under reflection, so bounds their individual first moments with the same constant. Combine them by the squared triangle inequality and invert the multiplier on the arc.

Consequently, if the joint physical translation and energy measures also match on compact sets, the limiting spatial marginal weighted by $\min(1,x)$ has a bounded density on $\mathbb R^3$. Indeed in unfolded physical coordinates $\mathbf P=m\theta$, a cube of side $a>0$ maps into at most $C(1+ar)^3$ such boxes since $p/m$ is bounded. Apply (4) on that cube, first testing with compact continuous functions inside the cube and a bounded energy interval, then exhaust the open set. The limiting bound is $Ca^3$. Cover by open cubes. In particular any positive-energy band bounded away from zero with a singular spatial marginal has zero weight. This says nothing against a mass shell with a regular spatial projection.

For any fixed $\gamma>0$ an edge at least $\gamma$ follows if, for each $0<\epsilon<E<\gamma$, the neutral spectrum in $[\epsilon,E]$ occupies $o(S^3)$ such boxes. In particular this holds for $o(S^3)$ distinct momenta, regardless of degeneracies or the number of energies per momentum. Apply (3), sum and pass compact continuous tests using positive-time Gram matching. Together with (1) this implies SL47 (11) with $\gamma$ in place of $3/C_*$, for arbitrary waits in the limit. Neither a count of distinct energies nor one of momenta substitutes for the other. The spatial argument omits zero energy and the scalar filter ignores multiplicity.

## 2. Reading SL47

* [NT39 §1](tensor39.md), [DT40 §2](diagonal40.md), [CE43 §2](cone43.md), [GA30.3](activation30.md). A level is $x_0\pm x_1$ modulo $n$. With even anchors the separation in positive steps is at least $p/2$. The two paths of a crossing plaquette have common ordered endpoints fixed by the reflection. Integrating their private Gaussian restores the weight, including the constant $e^{-\beta}$ from the split of $e^{\beta s\cdot t}$. The two-level transfer is a half step times its adjoint. The closing tangential shift commutes with the empty powers. Removing it for the norm gives periods $n(e_0\mp e_1),(n/2)(e_0\pm e_1)$, hence pure spatial period $2n$ and time period $n/2$ with a shift. Dropping this last unitary costs the plain positive trace and doubling in space costs at most a square. With radii $p/16$ the gaps retain at least $3p/8-w$. The dyadic padding leaves positive real lengths with exactly the needed reciprocal sum. The mixed Cauchy order is one per variable, with no growing factorial. The seam can stay in a gap throughout.
* For the probability bound one can instead use $e^{tX_i}\le e^{4t^2}(1+tX_i)$ at $|t|\le1/4$, expand and apply Chernoff. With $t=\delta/32$, $C_0 b/p\le\delta/8$, the exponent is at most $-\delta^2 M/128$. The [TR42 (1)](tensor42.md) square root cancels the $Z_n$ denominator. Shift the second diagonal event back by stationarity before that comparison. In (6) the left insertion uses its **terminal** conditional expectation. This retains common links at contact. The union of marks need not lie in one contractible patch, since each constituent is flat invariant separately.
* A second derivation of (7) uses the exact recursion $x^v-z^v=(x-z)\sum_{a=0}^{v-1}z^a x^{v-1-a}$. Repeat on the remaining powers of $x$ with the next node. The exponent lists have total $v-i$ at order $i$ and the vacuum exponent has one possible value. This also works at ties, or one can delete identical spectral values altogether. An unlisted nonzero point in the remainder consumes one more actual node. Its product error is bounded by the product of the first $k-1$ nonvacuum nodes. The estimates are uniform in the lag, so taking infinite delay at fixed cutoff is legitimate.
* Under (2b) of SL47, $D=O(\log L)$ using [J9](joint9.md) and $H_j-1\le A(q)$. Hence $L^2=o(S^3)$ and the exception in ZC46 (7) can be made small **after** the cutoff limit. [RR46 (1)–(2)](rows46.md) applies at $\delta_{\rm RR}=0$ since the ordinary short log heat is $O(\log L)$. Subtract the vacuum using Gram matching also with the constant reading. The [JC46 (1)](lastcritic46.md) deletion needs real translation signs, even $m$, all support margins and the finite root. With [SP46 (1)](swap46.md), $Y=O(1)$ guarantees bounded heat for either approximate threshold. For the exact half threshold bounded heat follows first, forcing bounded $Y$. At fixed $C_*$ the loss log is then at most $O(\log L)$. None of this transports the crossing to another side.

## 3. A sharp limitation of the row probability input

Here is a comparison with a collapsing level, simple finite vacuum, bounded heat, zero spatial momentum and SL47 (4), (6) for the tested mark, losing its **entire** limiting atom by a delay with $\log(1+B)=O(\sqrt L)$. It even obeys the ZC46 low-band estimate for that mark. This disproves extending the little-oh conclusion from those inputs alone. It is not a Wilson measure. I give a failure of (5) below.

Put $u=\sqrt L$ and take on $[-u,u]$ the stationary reflected diffusion with generator $f''+2\alpha\operatorname{sgn}(x)f'$ and invariant probability proportional to $e^{2\alpha|x|}dx$, $\alpha>0$. Equivalently use the Neumann form $\int |f'|^2d\pi$ on $H^1[-u,u]$. Integration by parts gives the generator with continuous derivative at zero. The closed form is Markov by clipping, has compact resolvent by the finite interval, and its kernel consists of constants. Sample the semigroup at $1/m$ and copy the reading $F(x)=\max(-1,\min(1,2x/u))$ identically in space. All sectors are neutral here. One may take dyadic $m$ and $L=m^2$.

Under multiplication by $\sqrt{d\pi/dx}$ the energy operator on the positive half is $-\partial_x^2+\alpha^2$ with $g'(u)=\alpha g(u)$. Even modes have $g'(0)=\alpha g(0)$, odd modes $g(0)=0$. Besides the vacuum, the only level below $\alpha^2$ for large $u$ is odd,
$$
 \lambda_1=\alpha^2-\kappa^2,\qquad
 \kappa\coth(\kappa u)=\alpha,\qquad
 \lambda_1\sim4\alpha^2 e^{-2\alpha u}.
$$
Indeed the even solution below threshold forces $\kappa=\alpha$, while the odd solution is proportional to $\sinh(\kappa x)$ and the left side of its equation increases from $1/u$ to infinity. Then $\kappa\to\alpha$ and $\alpha-\kappa=2\kappa/(e^{2\kappa u}-1)$ gives the asymptotic. Above threshold the wave numbers are $l\pi/u$ and the roots of $w\cot(wu)=\alpha$ in $(l\pi/u,(l+1/2)\pi/u)$, one each for $l\ge1$. The linear threshold solution fails the boundary conditions for $\alpha u>1$. Thus the remaining trace at physical time $T$ is at most $C u T^{-1/2}e^{-\alpha^2T}$ by Gaussian integration. For $\alpha^2 C_*>1/2$ and $T\sim C_*\log L$ the heat tends to two.

The reading has mean zero and squared norm tending to one. Its first energy moment is at most $4u^{-2}\pi([-u/2,u/2])=O(u^{-2}e^{-\alpha u})$, which gives ZC46 (1) directly. Hence all fixed physical returns tend to one, whereas at $\exp((2\alpha+\varepsilon)u)$ the return is bounded by the exponential of minus this delay times $\lambda_1$, tending to zero. The repeated-period cost has a term asymptotic to $2\alpha u$. This does not violate SL47 (3).

For every physical duration $t>0$,
$$
 \Pr(|F(X_t)-F(X_0)|\ge\delta)\le 2\exp(-\delta^2 L/(16t)).
$$
In fact the tilted semigroup $e^{-aF}P_t e^{aF}$ has norm at most $\exp(4a^2t/u^2)$ for real $a$. Differentiate the squared norm, pairing the form on $e^{aF}v,e^{-aF}v$ at the tilted output $v$. Its real part is $\int(|v'|^2-a^2|F'v|^2)d\pi$. Integrate and test on constants, then optimize both signs of $a$. This implies (4) because $M\le n/p\lesssim L/t$. Formula (6) is ordinary stationarity, including the offset for a padded instantaneous reading. Only this reading and its rows are tested. Arbitrary recodings need not pass (4).

**Where the stronger Wilson input fails.** Take the periodic time law of length $L$ using the normalized heat trace in this comparison. At physical separation one take two intervals of length one starting at $u/8$ and $u/8+\sqrt u$. Let $A,C$ be their multiplication projections. The periodic probability is
$\operatorname{Tr}(A P_1 C P_{L-1})/\operatorname{Tr}P_L$.
Keep the two bottom modes of the final factor. Both contributions are nonnegative since the odd mode has one sign on the positive half. The discarded trace costs $O(e^{-\alpha^2(L-1)})$ in absolute value. The vacuum term alone is at least
$\exp(-O_\alpha(u))$.
Indeed in the ground-state coordinates the two vacuum amplitudes each exceed $c_\alpha e^{-\alpha u}$ there. Kill the path at the endpoints of $(0,u)$ to bound the remaining time-one kernel below by its Dirichlet version on that interval. The latter is $e^{-\alpha^2}$ times the Gaussian kernel with reflected images subtracted, at least half the free term times $e^{-\alpha^2}$ here for large $u$. To see this, all negative images have distances $|x+y+2lu|$, the closest at least $u/4$ versus $\sqrt u+1$ for the free term. The remaining Gaussian tail is summable.

Use $s=2\lfloor c u/2\rfloor$ even row sites at even pitch $p=2\lfloor n/(2s)\rfloor$. Since $kj=O(mu)$ for the SL47 degree, small fixed $c>0$ gives the required spacing even with its full degree and any fixed $\delta\in(0,1/4)$. Each diagonal difference at $b=m$ is the same scalar and has magnitude at least $u^{-1/2}$ on the event. Thus the absolute $s$-th moment to power $1/s$ is at least $c' u^{-1/2}$ for a positive constant $c'$ independent of $u$. SL47 (5) would bound it by $C_0 b/p$ times a factor tending to one, of order $O(1/u)$. This fails. Thus retaining simultaneous product bounds beyond the resulting probability estimate could matter.

[Finite controls](lagcritic47.py) · [output](LAGCRITIC47.txt). I reused the [round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md) and the listed proof steps. Main code and open PR searches for “spectral interpolation heat trace” returned no hits. A targeted literature screen for reversible Markov off-diagonal hitting times, determinant interpolation and heat trace furnished no imported result. All comparison calculations here use the displayed finite-interval model.
