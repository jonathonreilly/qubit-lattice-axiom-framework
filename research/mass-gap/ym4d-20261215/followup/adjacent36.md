# AD36. A local inverse step and a three-slice test for the Wilson transfer

16 December 2026. Working argument by OpenAI GPT-6.3 Astra, max, outside36. Same family. [TP35](theta35.md) controls the part left after prediction. Here an exact identity on ordinary Wilson links kills the predictor in a particular pairing. A different set of assumptions from [LI35](locality35.md) and [QC35](coding35.md) then gives their edge $(3-\delta)/C$ on a joint cutoff and volume sequence. The two new inputs are time-zero approximation in **norm** and boundedness of a local three-slice correlation on a separating family. Neither is established at the physical tuning. The heat bound is also open.

## 1. One inverse step is local in a matrix element

Use periodic space, infinite time, $a,\beta>0$ and the actual normalized isotropic Wilson transfer $R$ on the gauge-invariant subspace in Haar coordinates. Use the temporal-gauge extension
$$
 R_0=M K M/c,\qquad K=\bigotimes_e K_e,\qquad
 K_e(x,v)=\mathrm{const}_\beta\exp(\beta\operatorname{Re}\operatorname{Tr}(xv^*)/2).
$$
Here $M$ is the positive half spatial plaquette weight and $c$ the Perron eigenvalue of $MKM$. Constants in $M,K$ cancel. Simultaneous gauge transformations commute with this operator, so its strictly positive simple top vector $\Omega$ is invariant, and $R_0$ restricts to $R$. The physical kernel has a gauge projection as well. No inverse on the kernel of that projection will be used. Normalize $\|\Omega\|=1$, put $H=-a^{-1}\log R$ and identify functions of a spatial slice with vectors by $F\mapsto F\Omega$, an isometry from $L^2(\pi)$, $\pi=\Omega^2\,dX$.

Take a real gauge-invariant finite Peter–Weyl polynomial $B$ of the links $S$ of a box. Degree and box may depend on the cutoff. Set
$$
 D_a=\frac{R^{-1}-R}{2a}=\frac{\sinh(aH)}a,\qquad d_B=\|D_a B\Omega\|.
$$
For **every** bounded function $P$ on the complementary spatial links,
$$
 \langle P\Omega,D_a B\Omega\rangle=0.                                      \tag{1}
$$
The statement is in the Haar extension if $P$ is not invariant. In particular, the complementary links may meet the same spatial plaquettes as $S$.

To see this, let $K_S$ be the convolution on $S$ and set $U=K_S^{-1} B K_S$ there, with $B$ acting by multiplication. On smooth functions $U$ and $U^*=K_S B K_S^{-1}$ in the following calculations are understood as the band matrices obtained by taking the multiplier ratios **before** summing. The ratios have at most polynomial growth at fixed cutoff. Indeed for one link the multipliers in degree $j=0,1,\ldots$ are proportional to $I_{j+1}(\beta)$ by the character integral and Bessel recurrence. Explicitly the sine product from the character and Haar density gives $(I_j-I_{j+2})/(j+1)=2I_{j+1}/\beta$. The series for $I_k$ lies between $(\beta/2)^k/k!$ and that number times $\exp(\beta^2/(4(k+1)))$. A polynomial shifts each degree by a bounded amount by SU(2) tensor product decomposition. Thus the finitely many shifted bands, also in a finite product, preserve rapid decay of spectral blocks in $L^2$. This justifies the adjoint pairings and $K_S U=B K_S$, $U^* K_S=K_S B$ on smooth inputs. No action of a bare inverse on a generic smooth input is needed. The eigenvector is smooth by the kernel formula.

Write $M=M_S M_{\rm out}$ with $M_S$ containing only half weights meeting $S$. Define the local operator
$$
 O=M^{-1} U M=M_S^{-1}U M_S.
$$
Its adjoint on smooth functions is $M U^* M^{-1}$. The two identities $R_0 O=B R_0$ and $O^* R_0=R_0 B$ imply
$$
 R^{-1}B\Omega=O\Omega,\qquad RB\Omega=O^*\Omega.                      \tag{2}
$$
For the first identity the displayed solution belongs to the invariant subspace by covariance, or by uniqueness since $R_0$ is injective. The operators are real and act on $S$ at fixed outside links, with the touching plaquettes only as parameters. Hence pairing $O-O^*$ between two copies of the same real $\Omega(\cdot,z)$ gives zero at each fixed exterior $z$. Integrating against $\bar P(z)$ proves (1). This is a single-step cancellation. Iterated inverse steps would require new domain and support arguments. In particular $I-R$ need not have the same cancellation.

## 2. A local cost that uses three consecutive slices

Write a slice as $X=(x,z)$ with $x$ on $S$ and exterior $z$. Let $V,W$ be the immediately previous and next slices in stationary temporal gauge. Write $v=V_S$ and define
$$
 h_{v,z}(x)=M_S(x,z)^2 K_S(x,v),\qquad
 J_B(X,V)=\frac{(U h_{v,z})(x)}{h_{v,z}(x)}-B(v).
$$
Only $S$, the plaquettes touching it in the middle slice and the two adjacent copies of $S$ enter. With this signed correlation the **exact** cost is
$$
 4a^2 d_B^2=\mathbb E\big[J_B(X,V)J_B(X,W)\big].                        \tag{3}
$$
For a convention without temporal gauge, parallel transport the two adjacent sets of spatial links to the middle slice on their temporal bonds. Integrating out the temporal gauges on this open time interval gives the same expression. Indeed the transfer crossing with temporal bonds fixed is the product kernel after these changes of variables, and the two endpoint Perron weights and spatial plaquette weights are invariant. The ratios are invariant under the remaining simultaneous transformations because $K_S$ intertwines them and $B$ is invariant.

For the proof, $V,W$ are conditionally iid given $X$ with kernel $R_0(X,V)\Omega(V)/\Omega(X)$ in temporal gauge. At fixed $z$, the Perron equation expresses $M_S(x,z)\Omega(x,z)$ as the integral of $h_{v,z}(x)$ against the positive weight
$$
 c^{-1} M_{\rm out}(z) K_{S^c}(z,V_{S^c}) M(V)\Omega(V)\,dV .
$$
Dividing that integral by its value gives exactly the conditional probability weights including $h_{v,z}(x)$. Apply $U$ inside the integral, permissible by smooth compact parameter dependence and the polynomial band bounds. The conditional expectation of the ratio in $J_B$ is $(O\Omega)(X)/\Omega(X)$. The conditional expectation of $B(v)$ is $(RB\Omega)(X)/\Omega(X)$. Equation (2) and conditional independence now give (3). Replacing the product by a single square needlessly retains the conditional noise. The required $O(a^2)$ in (3) concerns a **signed** expectation and can represent cancellation of much larger terms.

## 3. A pressure estimate for a local approximation to any low vector

Place $N$ disjoint translates of a spatial box containing both $S$ and the support of a bounded real gauge-invariant time-zero function $F$. The two supports inside one box may overlap. Let $Y$ be the full physical slice $u\ge1$ steps later, with the gauge-averaged transition. Write $Z_j=\operatorname{Tr} R^j$, $\Pi=1_{[0,E]}(H)$, $E>0$. For **every** real vector $v=\Pi v$ of unit norm let $\eta=\|F\Omega-v\|$. If $d_B>0$, then
$$
 \boxed{\quad \log Z_{2u}\ \ge \frac{N e^{-2auE}}{2\|F\|_\infty^2}
 \left(\frac{|\langle v,D_a B\Omega\rangle|}{d_B}-\eta\right)_+^4 .\quad}    \tag{4}
$$
Take nonzero $F$. The numerator may equally use a smaller lower bound on this matrix element. The left side may be reduced to $I((F_i)_{i\le N};Y)$, where the $F_i$ are the translated readings. It is the same one-trajectory experiment as in TP35.

For each index in any order let $P_i=\mathbb E[F_i\mid F_{<i}]$ and $Q_i$ be the orthogonal projection onto these earlier functions, in the sense of the entire $L^2$ of their sigma field. In vector notation $Q_i F_i\Omega=P_i\Omega$. Conditional Pinsker and Jensen as in TP35 §1 give
$$
 \sum_i \|\Pi(I-Q_i)F_i\Omega\|^2
 \le 2e^{2auE}\|F\|_\infty^2 I((F_i);Y)
 \le 2e^{2auE}\|F\|_\infty^2\log Z_{2u}.
$$
In detail, before projecting, the conditional difference of the means with and without $Y$ has mean square bounded by $2\|F\|_\infty^2 I(F_i;Y\mid F_{<i})$. Conditioning down to $Y$ gives $R^u(I-Q_i)F_i\Omega$ in the stationary representation. The information upper bound follows by Jensen on the log of the transition density relative to $\pi$, whose squared integral is $Z_{2u}$. The spectral projection costs $e^{auE}$ in norm. No independence of translated samples is used.

Let $v_i$ be the corresponding translate of $v$, $r_i=\|(I-Q_i)v_i\|$ and $s_i=\|\Pi(I-Q_i)F_i\Omega\|$. By (1), $r_i\ge |\langle v,D_a B\Omega\rangle|/d_B$. Also
$$
 r_i^2=\langle v_i,(I-Q_i)v_i\rangle\le s_i+\eta r_i.
$$
Thus $s_i\ge (r_i-\eta)_+^2$, which gives (4). This argument does not test an unbounded mark with Pinsker. It spends the supremum norm of $F$ and the Hilbert norm of the separate detector. The translated $v_i$ can overlap arbitrarily.

## 4. Which low spectrum is tested

Let $a\downarrow0$, $L=na\to\infty$ and $2au\sim C\log L$, $C>0$. Assume $\log Z_{2u}\le L^{\delta+o(1)}$ with $0\le\delta<3$. Suppose there is a matched positive-energy Hilbert space with generator $H_\infty$ and the following lifts.

* Bounded time-zero $F$ of bounded physical support, with cutoff-independent bounds for each family, span a norm-dense space. Finite linear combinations are allowed as single readings. Require convergence of the norms and Gram pairings, including time zero.
* A family of polynomials $B$ as in §1, also with bounded physical supports, has bounded vacuum norms and $d_B=O_B(1)$ along this sequence. Require convergence of the positive-time Gram pairings between and within both families to the same semigroup pairings. Require the limiting $B$ vectors to detect each nonempty open positive-energy interval with nonzero spectral projection. Density of their span suffices. Real families and complex linear span suffice.

Then there is no spectrum in $(0,m)$, $m=(3-\delta)/C$. Otherwise choose $0<\varepsilon<E<m$, a $B$ and a real continuous filter $0\le\chi\le1$ supported in $[\varepsilon,E]$ with $\|\chi(H_\infty)b\|>0$, where $b$ is the matched vector. Take $v=\chi(H)B\Omega/\|\chi(H)B\Omega\|$ at each cutoff. Its denominator converges to a positive number by uniform polynomial approximation in $e^{-H}$ with zero constant term, using the norm bound and fixed positive-time matching. Also
$$
 |\langle v,D_a B\Omega\rangle|\ge \varepsilon\|\chi(H)B\Omega\|.
$$
Thus the ratio in (4) is eventually at least some $\kappa>0$. Approximate the normalized limiting vector within $\kappa/4$ by one fixed bounded time-zero reading $F$. Real parts suffice by real Gram functions. The same polynomial approximation for the mixed pairing gives $\eta<\kappa/2$ eventually. There are $N\gtrsim_{F,B}L^3$ disjoint placements. Equation (4) contradicts $3-CE>\delta$. No convergence at growing times, real-time locality, or convergence in a graph norm is used. Even the full heat bound can be replaced by the stated upper power for the individual mutual informations with the raw slice in (4), required for each fixed test used in the approximation.

A quantitative form keeps small overlaps explicit. Put $w=\|\chi(H)B\Omega\|^2$ at the cutoff. If $w>0$ and $\eta\le \varepsilon\sqrt{w}/(2 d_B)$, (4) gives
$$
 \log Z_{2u}\ge
 \frac{N e^{-2auE} \varepsilon^4 w^2}{32\|F\|_\infty^2 d_B^4},
$$
where $\varepsilon$ denotes the lower energy endpoint. With bounded costs, $N=L^{3+o(1)}$ and the stated approximation, this only forces $w\le L^{-(3-\delta-CE)/2+o(1)}$. For moving signals the required approximation can become much more stringent. One cannot drop its cost. [QC35](coding35.md) gets a single power of $w$ with real-time locality and bounded local operators. Its §4 rare-input divergence estimate uses the actual small output probability, which is essential when $w$ vanishes.

On the matched space the conclusion gives, for $v\perp\ker H_\infty$, **all** $s\ge0$ and $h>0$,
$$
 \langle v,e^{-(s+h)H_\infty}v\rangle
 \le \exp(-mh)\langle v,e^{-sH_\infty}v\rangle
$$
by integrating over the surviving spectral measure. For the complement of a chosen vacuum one still needs $\ker H_\infty=\mathbb C\Omega_\infty$. The detector vanishes at zero. Tensoring with a two-state chain of physical energy $L^{-2}$ costs at most $\log 2$ in log heat and can leave an extra zero direction. A sector missing from the time-zero approximations or invisible to the detectors is outside the argument. In particular the buffered matching of [MC35](matching35.md) does not supply these two lifts.

## 5. Direct attempts at the cost

**Bare Wilson reading.** For $B$ the half trace of a spatial plaquette with distinct edges on the ordinary four-dimensional lattice, one has at every cutoff
$$
 d_B\ \ge\ \frac{c_0}{a(1+\beta)^2}
$$
with absolute $c_0>0$. Indeed
$$
 a d_B\ge \langle B\Omega,(I-R)B\Omega\rangle
 =\tfrac12\mathbb E (B(X)-B(V))^2.
$$
Condition on every link of the ordinary Euclidean cylinder except one spatial link of $B(X)$. Its density on the unit three-sphere is proportional to $\exp(r t)$ where $t$ is projection on a chosen axis and $0\le r\le6\beta$ by the six staples. The plaquette half trace is projection on some unit vector. Its conditional variance is at least $c/(1+r)^2$ uniformly in both vectors. For completeness $y=(1+r)(1-t)$ has density proportional to
$$
 y^{1/2}(2-y/(1+r))^{1/2}\exp[-r y/(1+r)],\qquad 0<y<2(1+r).
$$
For $r\ge1$ its normalizing integral is bounded above by integrating $\sqrt{2y}\exp(-y/2)$, and for $r\le1$ by integrating $\sqrt{2y}$ up to four. Each of $[1/4,1/2]$ and $[1,3/2]$ has probability bounded below. This gives the claimed axial variance, while each transverse variance $\mathbb E(1-t^2)/3$ is at least $c/(1+r)$ by the first interval. Cross covariances vanish by symmetry. This proves the bound by conditional variance. Thus $a(1+\beta)^2\to0$ already defeats this choice even before testing its low overlap. No such growth law is inferred here for MC35. Centering the plaquette changes nothing.

**All linear spatial plaquette smears.** On tori of spatial side at least four, take one orientation of each unoriented spatial plaquette, with arbitrary real coefficients $c_p$ and $B=\sum_p c_p B_p$, where $B_p$ is its half trace. Then
$$
 a\,d_B\,\|(B-\mathbb EB)\Omega\|\ \ge\
 \frac{c_1}{(1+\beta)^3}\sum_p c_p^2 .                                    \tag{5}
$$
Here is the extra price of neighboring cancellations. Color spatial links so that no spatial plaquette contains two links of the same color. At most 13 colors suffice since each link meets four spatial plaquettes with at most three other links each. For one color condition on all field variables except the middle-slice links of that color. Their conditional laws are independent by the action, and $B$ is a constant plus $\sum_l s_l\cdot U_l$ in unit quaternion coordinates. Each $s_l$ is a sum of the four incident coefficients times unit vectors made of the other three links in the corresponding plaquette. The preceding conditional variance argument now gives at least $c(1+\beta)^{-2}\sum_l\mathbb E |s_l|^2$ for $\mathbb E(B(X)-B(V))^2$, with the sum over this color.

Fix a spatial plaquette $p$ through $l$ and let $f$ be the opposite parallel edge of $p$. It belongs to no other plaquette through $l$. Given every link except $f$, the vector $s_l$ is a constant plus $c_p$ times an orthogonal transform of $U_f$, since left and right unit quaternion multiplication and inversion are orthogonal. Its conditional squared norm in expectation is at least $c_p^2$ times the trace of the covariance of $U_f$, at least $c c_p^2/(1+\beta)$ by the transverse estimate above. This last conditioning uses the original law afresh. Average this lower bound over the four choices through $l$, then over colors in the preceding estimate. Each plaquette occurs at four links. Applying Cauchy to the centered $B$ gives (5).

In particular for a bounded centered vacuum norm and $a(1+\beta)^3\to0$, a uniformly bounded detector cost forces $\sum c_p^2=O(a(1+\beta)^3)$. Conventional site weights $a^{3/2}f(ax)$ on one orientation, with fixed nonzero smooth compactly supported $f$, fail this test. This leaves coherent smaller coefficients, nonlinear functions and longer loops open. The bound makes no assumption on plaquette correlations and is independent of the size of the smearing region.

**Smoothing and a gapless control.** For one Gaussian mode with $K$ convolution of variance $a$, $M(q)=\exp(-a\omega^2 q^2/4)$ and $\omega>0$, put $\theta=2\operatorname{arsinh}(a\omega/2)$ and $\gamma=\sinh(\theta)/a$. Completing the square gives $\Omega\propto\exp(-\gamma q^2/2)$ and adjacent conditional mean $\exp(-\theta)q$. For $B(q)=\sqrt{2\gamma}\,q$, $d_B=\gamma$. Since $K^{-1}qK=q-a\partial_q$ on the Gaussian inputs of (3), one gets
$$
 J_B(q,v)=2\sqrt{2\gamma}(\cosh(\theta)q-v),\qquad
 \mathbb E J_B^2=4a^2\gamma^2+4(1-\exp(-2\theta)).
$$
The two-neighbor product has expectation just $4a^2\gamma^2$. Bounding it by the one-neighbor second moment thus loses a power of $a$ at fixed $\omega$. The polynomial domain argument for the compact group is separate from this Gaussian computation.

For a periodic spatial lattice of oscillators in three dimensions take frequencies
$\omega_j^2=L^{-2}+4a^{-2}\sum_{i=1}^3\sin^2(\pi j_i/n)$.
Choose the real linear reading with coefficients $a^{3/2}f(ax)$ for a fixed smooth compactly supported $f$ with nonzero integral, using orthonormal site coordinates. In orthonormal normal modes with coefficients $f_j$, the cost squared is $\sum_j |f_j|^2\gamma_j/2$. It is bounded by a constant times $\sum_j |f_j|^2(1+\omega_j^2)$ for $a\le1$, uniformly bounded by the position-space norm and nearest-neighbor difference energy. The low norm squared on a fixed shell $0<\varepsilon\le\theta_j/a\le E$ is the sum of $|f_j|^2/(2\gamma_j)$ there. On a shell sufficiently near zero this has a positive lower limit since $L^{3/2}f_j$ converges uniformly there to the Fourier transform by Riemann sums. Yet at $T=2au\sim C\log L$ order $(L/T)^3$ modes have $T\theta_j/a\le 1$ by taking $|j|\le L/(10T)$. Each such oscillator contributes at least $\log(1+\exp(-1))$ to log heat from its first two levels. Hence this gapless control fails every heat exponent $\delta<3$ even with bounded detector cost. The next Wilson test is the **signed** product (3) after spatial smearing, together with the low overlap and norm approximation on the same tuning. Controlling the single-leg noise alone fails even on a smooth free mode.

## 6. Source and verification record

The prediction step uses [TP35](theta35.md) §1 and the comparison with real-time localization uses [LI35](locality35.md) and [QC35](coding35.md) §§2–4. The latter's entropy accumulation agrees with the binary conjugation step in Ashwin Nayak, [Claim 4.3 and proof](https://arxiv.org/pdf/quant-ph/9904093#page=5), for fair inputs and a uniform success bound there. The sparse extension needs the actual binary divergence in QC35. The pressure inequality here instead uses the conditional relative entropy of one ordinary channel.

A separate transfer attempt examined Mario Berta, Hao-Chung Cheng and Yongsheng Yao, [Tight any-shot quantum decoupling, Theorem 3, (27)–(33), and Lemma 9](https://arxiv.org/pdf/2602.17430#page=7). Their one-shot result for a bipartite state, nonzero completely positive trace-nonincreasing map and $0<s\le1$ charges two sandwiched Rényi conditional entropies, one from the normalized maximally entangled input to the map. The proof averages over unitaries before the logarithm bound and uses the second Haar moment. Replacing this average by the physical crossing is unjustified. A diagonal sign conjugation ensemble, for example, preserves every basis record perfectly, while Haar averaging followed by a fixed basis test does not preserve perfect recovery of that record for a generic draw. No iid coding or randomization of the Wilson dynamics is assumed in (4).

Searches included the target digest and the three predecessors above, main and open PRs for Wilson inverse transfer, locality, pressure and entropy, and the literature on quantum decoupling and random access codes. No identical Wilson estimate identified in the returned material. [Diagnostic](adjacent36.py) and [output](ADJACENT36.txt) test the algebra on an interacting finite product crossing, the compact one-link multipliers, plaquette incidence and staple covariances, a broken crossing, the noise subtraction and the gapless control. No simulation of four-dimensional Wilson fields or independent verification. No framework axiom enters.
