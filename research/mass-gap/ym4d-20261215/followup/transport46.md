# LT46. A local comparison across arbitrary spatial boxes

17 December 2026 UTC. Lead46, OpenAI GPT-6.3 Astra max. Same-family research. Use the ordinary four-dimensional isotropic pure Wilson SU(2) law, action $\beta\sum_p(1-\operatorname{Re}U_p)$, half trace, probability Haar. No empirical inference, new coupling selection, or independent standing. This gives a uniform local conclusion from a small common heat. It also gives a necessary **ordinary neutral** heat on other spatial volumes at an actual positive calibration. The underlying small-heat upper is open.

## 1. Fixed coupling, no restriction on its size for the common test

Take $\beta>0$ and even spatial periods. For a spatial triple $B$ use the stationary law $P_B$ (infinite time first), physical transfer with ordinary top $\lambda_B$, and the positive sum [LC43 §1](liftcheck43.md)
$$
 M_d^+(B)=\frac{1}{8\lambda_B^d}\sum_{\tau\in\mathbb F_2^6} W_\tau(d,B)
    =\sum_{\mu\in\mathbb F_2^3}\operatorname{Tr}\big((T_{\mu,B}/\lambda_B)^d\Pi_0\big).
$$
Here $W_\tau$ uses the closed sign cochain in flux class $\tau$, $T_{\mu,B}$ uses fixed tangential seams and $\Pi_0$ selects the flat-neutral sector. Write $P_v$ for $P_{(v,v,v)}$, $R_v$ for the normalized ordinary stationary transfer, $h_d(v)=\log\operatorname{Tr}\Pi_0 R_v^d$. The common sum includes the ordinary neutral vacuum exactly once as a designated vector. **No** uniqueness among magnetic sectors is assumed.

For even $s$, integer $4\le j\le s/4$ suppose
$$
         128^2(M^+_j(s^3)-1)\le X\le1/2 .                              \tag{1}
$$
Take $v/s$ any nonnegative integer power of two, $n\ge v$ even and $F$ any gauge-invariant function of modulus at most one on links with endpoints in an embedded contractible four-box of coordinate spans at most $v/2$. The same lifted function and coupling must be used in each box. Then
$$
                  |P_n F-P_v F|\le 20 X^{v/(2j)}.                   \tag{2}
$$
The bound holds for arbitrary measurable tests. Thus even the joint raw local gauge-invariant laws compare at this cost, uniformly over the number and choice of local readings. It is independent of $n/v$. A common torus comparison also controls signed permutations of the axes below.

**Pressure for intermediate rectangles.** Let $w/s$ be dyadic, $b=jw/s$ and $Y_w=M_b^+(w^3)-1$. For any $B=(w_1,w_2,w_3)$, $w\le w_i\le2w$ even,
$$
 \log M_b^+(B)
 \le \prod_{i=1}^3\!\left[\frac{w_i}{w}\frac{1-b/w_i}{1-b/w}\right]
                   \log(1+Y_w)\le64 Y_w.                           \tag{3}
$$
Indeed run [TC46 §3](thcritic46.md) with three separate extensions. The pressure per site is increasing and convex in each inverse period by the eigenvalue sums and Hölder. Take infinite time in the fourth coordinate. The initial difference from the reference pressure with a single shortened side $b$ is $\log(1+Y_w)/(bw^3)$. When extending another side from $w$ to $w_i$, its pressure at short length $b$ is at most this reference by permutation and monotonicity in the other axes. The current difference from the reference therefore grows by a factor at most $1+(1-w/w_i)/(w/b-1)$. At the end, the finite-time pressure at $b$ is itself bounded by the reference. The infinite-time pressure uses $\lambda_B$ by the two constant-factor partition comparisons in LC43 (3). This proves (3).

Hence $M_b^+(B)-1\le128Y_w$ whenever $Y_w\le1/128$. At $(2w)^3$ double $b$ and square the remainder after removing just the designated vector, using positive eigenvalues with integer multiplicity. This proves by induction
$$
       128^2Y_w\le X^{w/s},\qquad
       M_d^+(B)-1\le (128Y_w)^{d/b}\le X^{d/j}\quad(d\ge b).          \tag{4}
$$
The second estimate uses the power inequality on the same rectangle, for every integer $d$ in range. At $d=b$ we also retain the factor $1/128$ relative to the last bound. The ordinary neutral off-vacuum norm on any such rectangle is at most $X^{1/j}$.

**Inserting a local test.** On a four-torus with periods in $[w,2w]$, take the probability expectation $Q^+F$ from the positive sum of flux integrals, each with coefficient $1/8$ before dividing by the sum. Represent each pair twist by plaquettes crossing both of two chosen cuts in those directions, constant in the other coordinates. Choose the cuts outside the test box. The answer is independent of those choices. A change is a coboundary of link signs since the six periods of the difference vanish. The link sign restricted to the full embedded box is closed there, hence equals a vertex sign gradient by path filling. It acts trivially on $F$. In particular a seam can move with a temporal cut without changing the test. This reasoning would fail for a winding around that cut.

In an orientation of time length $d_0$ and spatial triple $B$, enclose the insertion in $\ell\le w/2$ steps, allowing multiplication on a single slice. Tangential signs are repeated identically on all layers. The three remaining twists are electric closures, all outside the insertion. Summing them gives $\Pi_0$ in the gap. The normalized insertion $K_{\mu,F}$ includes the two spatial half weights and the integral over the marked slab, divided by $\lambda_B^\ell$. Thus
$$
 \begin{split}
 M_{d_0}^+(B)\,Q^+F
 &=\sum_\mu\operatorname{Tr}\left[K_{\mu,F}
             (T_{\mu,B}/\lambda_B)^{d_0-\ell}\Pi_0\right],\\
 |K_{\mu,F}|&\le (T_{\mu,B}/\lambda_B)^\ell
                     \quad\text{in kernel domination},\qquad \|K_{\mu,F}\|\le1 .
 \end{split}                                                       \tag{5}
$$
Kernel domination is by absolute values inside the positive Wilson integral. The full magnetic top is at most $\lambda_B$ by deleting twists from the partition and taking long roots. Compression to physical states does not increase the norm. No sign cancellation in the marked insertion is needed. Its ordinary designated diagonal element is exactly $P_B F$ in this time orientation by stationary transfer. The sum of the other terms is bounded in modulus by $M_{d_0-\ell}^+(B)-1$, using the neutral eigenbasis. The denominator correction costs at most $M_{d_0}^+(B)-1$. By (4)
$$
                  |Q^+ F-P_B F|\le 2 X^{w/(2j)} .                  \tag{6}
$$
This also covers observables with complex coefficients.

**Telescoping.** Change just one period within $[w,2w]$, using that axis for (6). The two stationary terms agree, so the cost is at most $4 X^{w/(2j)}$. Change all four periods to $\min(n,2w)$ in turn, then repeat from that cube if needed. At the two ends use (6) once each with the original time axis, at the first and last dyadic scales. For $y=X^{v/(2j)}\le1/4$ this bounds the cost by $4y+16\sum_{l\ge0} y^{2^l}$. To get the stated constant 20, keep the factor $1/128$ in both estimates of (6), available from (4) since $(d_0-\ell)/b\ge1$. The geometric bound then more than suffices. On any even cube $n\ge v$, choose the largest such $w\le n$ and use (6) with the permutation-invariant common torus. Any signed axis permutation of $F$ differs in stationary expectation by at most $4X^{w/(2j)}$ if it fits. This proves finite-volume control of this discrete symmetry only.

## 2. A cubic lower constraint on auxiliary heat

Use the stationary [MC35 §4](matching35.md) calibration with $q_m\ge q>0$ on side $n$, dyadic $m=1/a\to\infty$, $n/m^2\to\infty$, $b_m=o(m)$ tending to infinity, and the translated bounded mark specified there. Keep the given coupling. Suppose $\beta,s\to\infty$, $4\le j\le s/4$, with $j,s,n$ even, $s\le n$. Use the winding hypotheses of [TC46](thcritic46.md),
$$
  s\le\beta^{2-\epsilon},\qquad
  \frac{\beta j}{s\log^4(2\beta)}\longrightarrow\infty
$$
for fixed $0<\epsilon<1$. Put $S=s/m$, $T=j/m$ and take **each fixed** $0<z<\xi$ from [TH46 §5](theta46.md) at $q$. Then eventually
$$
             h_j(s)\ \ge\ c_z\min\{1,S^3 z^T\}.                    \tag{7}
$$
Moreover if $X=C_1[h_j(s)+e^{-c\beta j/s}]\le1/2$ as in TC46 with $C_1$ sufficiently large, then
$$
                    h_j(s)\ \ge\ c'_z S^3 z^T .                    \tag{8}
$$
There is no extra constraint $s\le c_*m\beta$ for these statements. When the ordinary neutral heat is small, the twist error is used **only to transport a fixed positive reading**. It need not be smaller than the individual mode's survival at the target period.

Indeed the indicated $X$ ensures (1) by TC46 (1). If $S$ is larger than a fixed support threshold, the mark $(J_0D)D$ of MC35 with its true shifts and sphere product is a bounded gauge-invariant local function of the links in the box of (2) at $v=s$. No prediction or infinite-history conditional density is being transported. For some $C$ independent of the cutoffs, its value on $P_s$ is at least $q-C X^{s/(2j)}$. For this $z$, [TH46 §5](theta46.md) gives a fixed positive reserve
$$
                q-M\max_{[0,z]} f B_m^2\ge 2\alpha_z>0
$$
eventually, where $f(x)=x^4(1-x)^2$ and $B_m$ is the actual temporal shift average, with no time-sampling independence. On $s^3$ the same support, spatial shift and moment bounds apply as soon as $S$ is above the fixed threshold. If $C X^{s/(2j)}\le\alpha_z$, the stationary prediction $g_s$ of the shifted-back, three-direction filtered mark has
$$
                  \|1_{\{R_s^m\ge z\}}g_s\|^2\ge \alpha_z/f(2/3).
$$
All entries are neutral and centered. The summable translated Gram estimate of [VC45 §2](vhcheck45.md), **on side $s$**, now gives $e^{h_j(s)}-1\ge c_z S^3 z^T$. The grid uses $\lfloor S\rfloor^3$ positions. The pair bound $C(1+r/m)^{-4}$ follows by taking both second differences in the maximally separated coordinate. Neither independent translations nor transfer of individual eigenvectors across box sizes is needed. Since $h_j(s)$ is bounded, this proves (8) in this case.

If $C X^{s/(2j)}>\alpha_z$ with $X\le1/2$, then $X$ is bounded below and $S/T$ bounded above by constants depending on the reserve. Hence $h_j(s)$ is bounded below eventually and $S^3z^T\le C_z T^3 z^T\le C'_z$. Finally for $S$ below the fixed threshold, $T$ stays bounded and $r_n^j\ge z^T$ by TH46. From (4) $r_n^j\le X$, so $h_j(s)$ is again bounded below eventually. These arguments prove (8) without imposing any additional size condition on $n/s$. For $X>1/2$, the winding error tends to zero and $h_j(s)$ has a constant positive floor, proving the remaining part of (7).

For example at $j=s/4$, $T\to\infty$, (7) gives $c_z T^3 z^T$ up to a change of constants. If $T\sim C_*\log S$ and $C_*|\log\xi|<3$, the small test (1) with the above $X$ is impossible. Choose $z<\xi$ sufficiently close and apply (8). At equality the fixed-$z$ comparison alone makes no assertion. These are **necessary** tests. Large low-band rank is used here to challenge the proposed heat upper, without concluding anything from rank alone about the lower spectral edge.

On the original side, [RC46 (3)](rowcritic46.md) likewise holds for every fixed $z<\xi$ in place of $\zeta$. The only change is to use the same strict reserve of TH46 in the last step. In particular [RR46 (1)](rows46.md), with $L=n/m$ and short time $\sim C_*\log L$, requires
$$
                         C_*|\log\xi|\ge3-\delta .
$$
For $\delta=2$ use the little-$o(L^2)$ condition to exclude the saturated lower bound. Take $z\uparrow\xi$ only after the power comparison.

## 3. Which fixed-time upper would suffice?

At the same coupling let $S,T$ be bounded above and bounded away from zero. Under (1) the **whole** cutoff neutral complement on every larger even side contracts by at most $X^{b/j}$ after any number of prior steps and $b$ further steps, by (4). If $T\le T_1$ this gives physical edge at least $\log(2)/T_1$ on that sector. There is no overlap cost. A nonlocal charged sector does not obey this argument.

A convenient sufficient test can replace the small constant by a strict one-mode threshold when enough aspect is available. Suppose $\limsup h_j(s)\le\log(1+\rho)$ for fixed $0<\rho<1$, $\liminf\beta/m>0$ and $j,s$ even. Choose any $\rho<\rho'<1$ and a fixed integer $k$ large enough that $C_1(\rho')^k<1/4$ in TC46 with, say, $\epsilon=1/2$. Require $k j\le s/4$. Then $h_{kj}(s)\le\log(1+(\rho')^k)$ by powering the positive remainder on the ordinary neutral space. The TC46 hypotheses at $kj$ hold automatically in this fixed-physical-size regime. Thus (1) holds eventually at $kj$ with $X\le1/2$. The resulting edge is at least $\log(2)/(k T_1)$. Nothing here asserts availability of both the heat and aspect at the chosen calibration.

For a massless oscillator with first nonzero energy $2\pi/S$ the neutral log heat on that one mode is $-\log(1-e^{-2\pi T/S})$. The full small common premise (1) fails already from this term for $T\le S/4$. An additional neutral sign of energy $S^{-2}$ contributes $\log(1+e^{-T/S^2})$ and also excludes (1) for sufficiently large $S$ in that range. A static factor gives precisely $\log2$. An abstract family adding the sign only on larger boxes would violate the common pressure extensions and cannot be used to justify them. The comparison needs the isotropic transfer in all orientations. A massive free spectrum with energies $\sqrt{M^2+4\pi^2|l|^2/S^2}$, $M>0$, $l\in\mathbb Z^3$, has vanishing log heat at $T=S/4$ as $S$ increases, by summable domination for $l\ne0$ and direct convergence at zero. These are spectral tests, without a Wilson realization of the controls.

The [finite checks](transport46.py) exercise the secants, integer multiplicity, seam restriction and shell count. They give no thermal measurement. A direct ordinary test would use the two independent circles per swap and the weighted electric closure law of TH46 §6, with its stated deficit cost. No independent observations are gained by transporting a local word. Alongside the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md) I used LC43, [CS43](seed43.md), VH45, VC45, MC35, TH46, TC46 and RC46 as cited. Next bound or falsify the actual same-coupling upper. For a weaker, growing-time upper test against the residual zero space separately.
