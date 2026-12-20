# TC114. A nonnegative two-cut formula at the original heat scale

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor114. Working argument on the supplied model at 26cf3066d. Same lineage, independent and formal verification open. Continue [TC113](tensor113.md), [CI62](circle62.md), [MC113 §2](match113.md) and [GA30](activation30.md). No empirical or framework input.

**Result.** Two ordinary circles give a sum of nonnegative local terms between $G_B$ and $(1-B/L)^{-1}G_B$. Use lag $B/2$ on both circles, of periods $B$ and $L$. The longer one supplies all earlier observations. At $L=s$ this costs a relative $O(\log S/S)$ in the early test. A term comparing the two periods is indispensable even when their one-row laws agree. The physical upper remains open.

## 1. Choosing the ordinary comparison

Use isotropic four-dimensional pure Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr} U_p/2)$, spatial side $s\ge4$, $N=3s^3$ links per row and $\beta\ge2$. Include the two spatial half actions and all temporal integrations in the symmetric positive semidefinite transfer $T$. Write $R=T/\|T\|$, $K_t=R^t$, $Z_t=\operatorname{Tr}K_t$, $G_t=\log Z_t$ and $\eta_t(x)=K_t(x,x)/Z_t$. Take integer $B=2d\ge4$, $L\ge3d$. With respect to product row Haar put
$$
 P(x,z)=K_d(x,z)^2/Z_B,\qquad
 Q(x,z)=K_d(x,z)K_{L-d}(x,z)/Z_L.
$$
These are ordinary two-row densities. The square is pointwise. Let $D$ denote relative entropy in nats, $I$ mutual information and
$$
 \mathcal F_L=D(Q\Vert P)+I_Q(X;Z).
$$
Then
$$
 \boxed{\quad G_B\le\mathcal F_L\le
 G_B+\frac{B}{L-B}\left(G_B-G_L-D(\eta_L\Vert\eta_B)\right).\quad}       \tag{1}
$$
In particular $\mathcal F_{2B}\le 2G_B-G_{2B}=\Delta$ in [TC113 (2)](tensor113.md). Neither estimate uses $G_{B/2}$. [MC113 (3)](match113.md) addresses whole separated slabs. Here the pair of boundary rows suffices to go in **both** directions, with the same early period.

For the lower bound, the finite-alphabet principle is Amos Lapidoth and Christoph Pfister, [Two Measures of Dependence, Lemmas 6 and 8, (122)–(126) and (131)–(134)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7515307/), order $1/2$. Here is the argument on these continuous spaces. For any pair density $U$ of finite cost use its marginal product $a\otimes b$. Relative entropy against the normalized geometric mean gives
$$
 D(U\Vert P)+I_U\ \ge -2\log\langle\sqrt a,K_d\sqrt b\rangle+G_B\ \ge G_B.
$$
Equality is possible for $U(x,z)=\psi(x)K_d(x,z)\psi(z)$, with $\psi$ the positive unit Perron function. Its marginals are $\psi^2$. This proves an exact infimum. It does not identify a sampler for $\psi$.

For the upper bound expand the two logarithms under $Q$. The short arc cancels exactly, giving
$$
 \mathcal F_L-G_B
 = E_Q\log\frac{K_{L-d}(X,Z)^2}{K_L(X,X)K_L(Z,Z)}.
$$
First use the product of the two corresponding diagonal entries at $L-d$ as upper bound for the numerator by positivity. Next, with $\theta=d/(L-B)$,
$$
 K_{L-d}(x,x)\le K_B(x,x)^\theta K_L(x,x)^{1-\theta}.
$$
Indeed $K_t(x,x)$ for integer $t\ge2$ is the $(t-2)$-moment of the spectral measure of the vector $R(x,\cdot)$, so Hölder applies. Averaging the two logarithms uses $\int\eta_L\log(K_B(x,x)/K_L(x,x))=G_B-G_L-D(\eta_L\Vert\eta_B)$. This proves (1), including at $L=3d$.

**Replication on the same field.** For integer $r=L/B\ge2$ there is another bound exposing the excess. Read $2r$ consecutive rows at spacing $d$ on one $L$ circle under law $U$, grouping consecutive pairs $W_j=(X_{2j},X_{2j+1})$ for $0\le j<r$. Extending [CI62 §1](circle62.md), cyclic translation cancels the expected log kernels in
$$
 rG_B-G_L=D(U\Vert P^{\otimes r})
 =rD(Q\Vert P)+(r-1) I_Q+E_r .                                      \tag{2}
$$
Indeed the residual $E_r$ is the sum over $j\ge1$ of $I(W_j;W_{<j})-I(X_{2j};X_{2j-1})\ge0$ by the chain rule. Here $P^{\otimes r}$ means genuinely independent short circles. In particular $D(Q\Vert P)+E_r\le G_B-G_L$ by (1). Even if one keeps all earlier pairs as predictors, this entire excess costs at most $G_B/(r-1)$ per additional pair. Treating the observed pairs as independent would remove the information term itself.

## 2. Two kinds of local change

Use any independent observation channels on the two rows, the same channels under $P,Q$. Denote the two finite lists of binary observations by $A,C$ and the resulting laws by $\widehat P,\widehat Q$. Fix any order on each list and an interleaving $Y$ preserving the orders. At prefix $Y_{<k}$ let $q_k,p_k$ predict $Y_k=1$ under $\widehat Q,\widehat P$, respectively. At $v=(A_{<i},C_{<j})$ let $w_{ij}$ be the four-entry table of $(A_i,C_j)$ under $\widehat Q$ and $u_{ij}$ the product of its two marginals at **that same prefix**. By the two entropy chain rules,
$$
 \widehat{\mathcal F}_L
 =\sum_k E_{\widehat Q} D(\mathrm{Ber}(q_k)\Vert\mathrm{Ber}(p_k))
  +\sum_{ij} E_{\widehat Q} D(w_{ij}\Vert u_{ij}).                   \tag{3}
$$
Here $\widehat{\mathcal F}_L$ means the same functional of the two observed laws. To get the second sum expand $I(A;C)$ first along $A$, then along $C$ at each earlier $A$ list. The first sum compares two posterior laws. A fresh short circle there is conditioned on the long circle's actual earlier values. No comparison uses independently sampled prefixes.

Generate every bit by a fixed binary test of one link, flipped independently with probability $1/4$ on each reading. Write $c_{ij}=\operatorname{Cov}_{\widehat Q}(A_i,C_j\mid v)$ and
$$
 \mathcal E=\sum_k E_{\widehat Q}(q_k-p_k)^2+\sum_{ij} E_{\widehat Q} c_{ij}^2 .
$$
The two lists can be arbitrarily long with repeated tests. Each conditional bit probability lies in $[1/4,3/4]$, each entry of $w,u$ in $[1/16,9/16]$, and $w-u=(c,-c,-c,c)$. Thus
$$
 \mathcal E\le\widehat{\mathcal F}_L\le32\mathcal E.                  \tag{4}
$$
For either table use Taylor's formula for negative entropy,
$$
 D(w\Vert u)=\sum_a(w_a-u_a)^2\int_0^1\frac{1-t}{(1-t)u_a+t w_a}\,dt.
$$
It also gives the exact weights for (3).

**Restoring the exterior.** Given $v$ take disjoint sets of field links around the two tested links so that no plaquette meets both sets, and retain their full common exterior $H$. Single links suffice since both time separations are at least two. The conditional Wilson densities in the two sets factor, including earlier bit likelihoods, which are functions of individual links. Consequently
$$
 c_{ij}=\operatorname{Cov}_{H\mid v}
 \big(E_Q[A_i\mid H,v], E_Q[C_j\mid H,v]\big).                        \tag{5}
$$
Expectations here include the private coins. More generally add the expected inner covariance if the chosen sets interact. For single links each inner mean is the integral of its noisy test under the six-staple density times the earlier likelihoods on that link, divided by its own integral of the weighted density. The directing field in (5) has the **joint** posterior including both normalizing integrals. Conditioning on an exterior and dropping the covariance of the means would give zero for every such Wilson cell. Independent exteriors also give zero. The squared response is taken after this signed covariance. For example it equals one quarter of the expectation of the product of two independent copies of $(a(H)-a(H'))(b(H)-b(H'))$ given $v$, where $a,b$ are these means and $H,H'$ are independent draws of the full common exterior.

## 3. A finite Wilson implementation

For any $0<\epsilon\le1$, lists of length
$$
 M=O\left(N\left[\beta+\log^2(2\beta N/\epsilon)\right]\right)
 \quad\text{on each row give}\quad
 0\le\mathcal F_L-\widehat{\mathcal F}_L\le\epsilon .                 \tag{6}
$$
No lower bound on a rare row probability enters.

Use the four coordinates of each unit quaternion rescaled to $[0,1]$. At depth $j=1,\ldots,J$ repeat the test of its $j$-th binary digit an odd number $l_j$ of times. Use fixed conventions at endpoints. Decode by majority to a dyadic midpoint, then nearest-point projection onto the quaternion sphere after undoing the rescaling. For one link the error in Euclidean distance is at most
$$
 C\left(2^{-J}+\sum_{a=1}^4\sum_j2^{-j}1_{\{\text{wrong digit }a,j\}}\right)
$$
by triangle inequality and nearest-point projection. Conditional on the rows these errors of the digit decisions are independent with probabilities $\le e^{-l_j/8}$ by the elementary Bernoulli tail bound.

Apply the following argument twice, to $(U,V)=(Q,P)$ and $(Q,\eta_L\otimes\eta_L)$. In both cases $f=\log(U/V)$ changes by at most $12\beta$ times the distance moved in one link. Each ordinary marginal density has log change at most $6\beta$ times that distance, by the six incident full faces and integration of the same pointwise bounds. Let $f'$ be $f$ on the decoded rows. For an absolute $K$ the total error $|f'-f|$ is at most $W=K\beta$ times the sum over all $2N$ links of the parenthesis in the last display. For either law, uniformly given the rows,
$$
 \log E[e^W\mid X,Z]
 \le 2NK\beta 2^{-J}+8N\sum_{j=1}^J e^{-l_j/8}\big(e^{K\beta 2^{-j}}-1\big)
 \le\epsilon/4
$$
by taking $J=\lceil\log_2(16NK\beta/\epsilon)\rceil$ and $l_j$ the next odd integer above $8(K\beta 2^{-j}+\log(64NJ/\epsilon))$. The count gives (6). In detail, entropy against the observed reference is at least $E_U f'-\log E_V e^{f'}\ge D(U\Vert V)-\epsilon/2$ by the normalized exponential tilt and the two error bounds. Data processing gives the other direction. For the second application the observed reference is exactly the product of the two observed marginals.

**Draw cost.** Let $J_0=2M+M^2$. One uniform term of (3) can be sampled with bounded second moment and a bounded expected number of exact conditional draws. Generate its prefix from one ordinary long draw. At that prefix estimate each difference $w_a-u_a$ twice independently by differences of indicators, sampling $u$ by independent conditional draws for the two coordinates of a product. For the first sum use the two respective conditional periods. Independently take $t$ uniform on $[0,1]$ and count fresh trials to the first success with probability $(1-t)u_a+tw_a$ by a new mixture coin and fresh conditional draws each trial. Multiply the two differences by this count and by $1-t$, then sum over the entries. The count has mean the reciprocal and second moment at most $512$. Reusing a difference would add a variance bias. Multiplication by $J_0$ gives an unbiased total, with $O(J_0^2/\eta^2)$ independent repetitions sufficient at constant confidence for absolute error $\eta$ by Chebyshev. This prices an oracle. Haar proposals with the shifted Wilson weight and earlier-bit likelihoods accept with probability at least $\exp(-12\beta Ls^3)4^{-2M}$ for either period. This gives no practical mixing-time guarantee. On $b$ genuinely independent copies the entropies add, and cross-copy cells vanish. Estimating a sum by $b$ independently sampled estimates multiplies variance by $b$, sharing one estimate multiplies it by $b^2$. Products of independent normalized positive estimates with relative variance $v$ after averaging have relative second moment $(1+v)^b$.

## 4. What this changes and what fails

On [the original crossing](sources113-slow.md), take $B/m\sim C\log S$, $L=s$, $s=m^{12}$ and $S=s/m$. Equations (1), (3) and (6) give
$$
 (1-B/s)\widehat{\mathcal F}_s\le G_B\le\widehat{\mathcal F}_s+\epsilon .
$$
Thus the early $o(S)$ target is equivalent to $\mathcal E=o(S)$ with $\epsilon=1$. At the separate late $B=s/4$, $L=s$, use $\epsilon=o(1)$ and $\mathcal E=o(1)$ for an equivalent test of $Z_{s/4}\to1$. The lists and shorter posterior change with the period. There is no absolute sum of signed swap cells. These tests require no favorable-history frequency hypothesis and no prior exclusion of a single hidden state. They still require a dynamical estimate.

* For the growing-alphabet gapped dimers of [TC113 (7)](tensor113.md), the sum of all nonnegative terms, even for exact raw observations, is $O(S^{-1})$ by (1), in contrast with order $S^3$ after taking absolute values there. Grouping or reordering cannot increase the total beyond (1). This also holds for a decomposition of the raw information by the two site lists.
* The change of period costs something. On $M_0$ symbols let $\Pi$ be uniform averaging, $R=\Pi+e^{-E/m}(1-\Pi)$, $x=e^{-Ed/m}$ for fixed $E>0$ and $M_0=\lceil x^{-2}\rceil$. At the early scale $G_B=\log(1+(M_0-1)x^2)\to\log2$. Both marginals are uniform for every period. For $Q$ the probability of equality of the two symbols is
$$
 t_L=\frac{(1+(M_0-1)x)(1+(M_0-1)e^{-E(L-d)/m})}
 {M_0(1+(M_0-1)e^{-EL/m})}.
$$
  Conditionally on inequality all ordered unequal pairs are equiprobable. Hence $I_Q$ is binary divergence of $t_L$ against $1/M_0$, tending to zero for $L=s$ since $t_L\sim x$. By (1), $D(Q\Vert P)\to\log2$. On the short circle $t_B\to1/2$, so $I_P\sim(\log M_0)/2$. With $\lfloor S/\log S\rfloor$ independent copies $G_B=o(S)$ while $I_P$ costs order $S$. With $\lfloor S\rfloor$ copies $I_Q=o(S)$ while $G_B$ costs order $S$. Neither dropping the period change nor using only the short-circle information suffices for an equivalence.
* Conversely one symmetric binary sign of energy $S^{-2}$ has $G_B\to\log2$ and $I_Q\to\log2$ even at $B=s/4,L=s$, since both symbols then agree with probability tending to one. To see $D(Q\Vert P)\to0$ directly, for this binary model the unequal probabilities are $(1-e^{-d/(mS^2)})(1-e^{-(L-d)/(mS^2)})/[2(1+e^{-L/(mS^2)})]$ and its $L=B$ counterpart. Both vanish with bounded ratio at this late scale. The first term alone misses the sign. For the massless Bose product without the zero oscillator, order $(S/\log S)^3$ modes have $BE/m\le1$, so the lower inequality in (1) forces failure at the early scale. The controls are outside Wilson theory.

## 5. Source decisions

I used the saved [tensor reading](reading-openai.md) and [TC113 §6](tensor113.md) and reopened the following original OpenAI TeX proofs at d8a83e95f. No number-theoretic conclusion is required.

* [Euclidean geometry, amplification, lines 67–93](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L56-L106) reweights a binomial error tail separately from implementing the retained corrections. Equation (6) spends an exponential moment for each possible wrong digit. An estimate of the typical reconstruction error alone would not bound the tilted expectation.
* [Arithmetic tensor geometry, lines 2381–2417](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2432) projects by constrained signs and common permutations and pays $\lceil\delta^{-2}\gamma^{-2b}\rceil$ independent samples for cosine $\gamma$ on $b$ copies. Its spectral conclusion assumes a modular flat. Here the ordinary $L^2$ product cosine is optimized exactly as in Lapidoth–Pfister. Averaging the pressure costs and multiplying amplitudes have different replication laws.
* [Adelic comparison, lines 5840–5895](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L5812-L5900) uses the common complement of changed seams and geometric crossing decay through auxiliary layers. In (5) the direct response conditional on the complement vanishes, yet the common complement can carry the full answer. No Wilson counterpart of the geometric hitting estimate is supplied.
* [Simultaneous comparison, lines 2243–2279](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L2215-L2280) restricts assignments at a common point, retaining the cost of exceptional frequencies under body factors. Equation (2) similarly isolates the cost of changing the law, here by the actual relative entropy. The uniform assignment hypothesis would miss the growing-alphabet control.
* [Dedekind application, lines 3080–3088 and 3119–3136](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L3078-L3136) distinguishes an already decodable value from an additional reveal and retains the original diagonal in its degeneration. Earlier bit values are fixed in (3). A fresh conditional field is not decodable from them and must be drawn separately.

A targeted main search for Wilson conditional mutual information gave no match. Open-PR search included [#10133](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10133) and [#10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114). No crossover or continuum estimate was imported. [Finite tests](tensor114.py) check the entropy, conditioning, replication and adverse cases.

**Decision.** Keep the joint law in (5) and both nonnegative sums. Next try to estimate the change in a next-link prediction when only the closing arc is lengthened, first at fixed prefix then in mean square under the long law. If that comparison were negligible one would still need the common-exterior covariance. No Wilson upper, matching, vacuum or physical gap claim follows yet.

## 6. The gap test can drop the change-of-period term

For the **positive edge**, an upper on $G_B$ is stronger than needed. Keep the actual $s^4$ circle in every axis. With $d=B/2\le s/2$ set
$$
 I_d=I(X_0;X_d)
$$
for the two raw spatial rows at this lag, so $I_d=I_Q$ of §1 when $L=s$. For any two complete path slabs $A,D$ in that axis separated in **both** directions by at least $d$,
$$
        G_s\le I_d,\qquad I(A;D)\le 2 I_d-G_s.                       \tag{7}
$$
In particular the change-of-period term in (3) can be omitted in the application to [EP113](endpoint113.md). This is a statement about the bounded physical readings, not an equivalence for $G_B$.

**Proof.** With expectation under the actual circle, put
$$
 \ell_j=E\log K_j(X_0,X_j),\quad 1\le j\le s,\qquad
 e(t)=\ell_{s-t}-\ell_s,\quad 0\le t<s,\quad X_s=X_0 .
$$
For $0<t<s$ apply just the variational lower bound of §1 to the pair at lag $t$ and reference $K_t^2/Z_{2t}$. The lower bound only needs the two positive kernels and their normalizations. It holds for $t=1$ and even for $2t>s$. Expansion gives $2e(t)\ge0$. Also $e(0)=0$.

Let $h(t)$ be entropy relative to product row Haar of $X_0,\ldots,X_t$ on the same circle. All these entropies are finite since the fixed-cutoff kernels are positive continuous. Integrating the unused arc gives
$$
 h(t)=G_s-t\ell_1-\ell_{s-t}.
$$
Stationarity and conditioning give nonincreasing successive differences of $h$. Thus $e$ is convex on the integer interval and nondecreasing. With $I_j$ defined at any lag as above, expansion of the row pair entropy gives
$$
                  I_j=G_s+e(j)+e(s-j).
$$
For slabs of lengths $a,b\ge0$ and intervening gaps $v,w\ge d$, $a+b+v+w=s$, the interior transfer factors cancel in the joint to marginal ratio, giving
$$
 I(A;D)=G_s+\ell_v+\ell_w-\ell_{s-a}-\ell_{s-b}
        =G_s+e(s-v)+e(s-w)-e(a)-e(b).
$$
This includes all temporal link variables, since given their row endpoints the slab interiors have the same bridge factors in each likelihood. It includes single-row slabs. The right side is at most $G_s+2e(s-d)\le2I_d-G_s$. This proves (7). Functions with separate private randomness inherit the upper. In fact $I_j$ decreases up to half the circle, by convexity and symmetry.

**Consequence at the original crossing.** In [EP113 (1)–(4)](endpoint113.md) replace $K=H_m^2 G_B$ throughout the positive-edge proof by $H_m^2 I_d$. Every invocation of [MC113 (3)](match113.md) there has two gaps of at least $d$ and can use (7), with the old constants still sufficient. The line estimate and both endpoint bounds use no heat hypothesis. The two axial applications of [LM113 §§2–3](motion113.md) therefore also give $I_d\ge c J_B$ on those moving inputs, with the same range and possibly a different constant. For the very short periods in its final comparison use monotonicity of $I_j$ just proved. In particular at $B/m\sim C\log S$, $CE<2$, the current test must fail at the actual calibration even with the period-discrepancy term dropped. A bound $I_d=o(S)$ would yield the EP113 edge $2/C$ above the kernel for bounded families. To conclude simplicity and volume-first matching by [CR113 §5](critic113.md) still keep the separate $Z_{s/4}\to1$ input. In detail, use EP113 (4) with difference stride $wm$ at fixed sufficiently large dyadic $w$, as allowed by its (3). CR113 §5 under its (7) controls the missing raw label strip at this stride, with no early trace in that control. Outside it, divide by the bounded-away-from-zero difference multiplier within the same spectral sum. The outer comparison and volume comparison of FT112 §5 use the late trace. This is the [round 113 handoff](sources113-slow.md) application with the new information bound in the array step.

This weakening can be strict for positive transfers. In the $M_0$-symbol control of §4 take $\lfloor S\rfloor$ copies. Then $I_d=o(S)$, $G_B\asymp S$, and $G_{s/4}\to0$ by the explicit spectrum. This control tests the two hypotheses and makes no assertion of four-axis Wilson symmetry.

## 7. Logarithmic readings per link, including erasures

Take [RP114 §2](period114.md)'s code, with no change of geometry, $V=s^3$, $r$ fixed-in-advance omitted triangular links and $u$ omitted wrap seeds on each row, and $0<\epsilon\le1$. Require the moment hypotheses of [RP112 (3)](period112.md) on both periods, for instance $\log\beta\le BV$ at $L\ge3d$. Use $O(\log(2\beta V/\epsilon))$ noisy bits per retained link and $I^{\rm obs}=I_{\widehat Q}(A;C)$. There are two different estimates.

**For the physical test (7)** one has
$$
 0\le I_Q-I^{\rm obs}\le C(\epsilon+r+u\log(2\beta)).                 \tag{8}
$$
Thus at the crossing omit the three seeds and any prescribed $r=o(S)$ closing links. The *second sum alone* of (3) on the $s$ circle is $o(S)$ exactly when $I_d=o(S)$. Equivalently use $\sum E_{\widehat Q}c_{ij}^2=o(S)$ by (4) applied to that sum. This comparison concerns the mean on the ordinary long circle. It avoids both rare favorable histories and the entire short-circle posterior. All earlier observations on the long circle remain in (5).

To prove (8), write one row as $(R_0,E_0)$ for retained and omitted links and let $Z$ be the other raw row. The lost information $I(E_0;Z\mid R_0)$ is bounded by the mean relative entropy of the conditional law of $E_0$ given $R_0,Z$ against **any** reference probability given just $R_0$, by the chain rule. Use independent Haar on omitted seeds and the product of normalized weights $\exp(-H_i/6)$ on the omitted triangular links, with $H_i$ their actual closing costs. This is normalized by reverse triangular integration given $R_0$. Each normalizing integral is at most $C\beta^{-3/2}$. By the usual six-face cap the true joint conditional density is at most $(C\beta^{3/2})^{r+u}$, by successive integration or prediction. The logarithms of the powers cancel on the triangular links. The expected remaining sum of costs is $O(r)$ by RP112 (3) on the **ordinary $L$ circle**. This proves the claimed erasure charge for one row. Repeat for the other, using data processing for any already reduced argument.

For the retained rows the log joint density and log marginal densities oscillate by $O(\epsilon)$ on products of the RP114 mesh cells by the six-face bound, also after integration of omitted links. Thus replacing retained values by cell indices costs $O(\epsilon)$ in information, by comparing the continuous likelihood ratio to the cell-averaged one. Finally, for a single symbol $J$ with any prior and noisy word $W$, Jensen gives
$$
 H(J\mid W)\le 2\log E[P(J\mid W)^{-1/2}]
 \le2\log\big(1+\sum_{i\ne j}\langle L_i,L_j\rangle\big).
$$
Here $L_i$ are the square-root channel columns. Indeed expand the expectation as $\sum_{i,w}\sqrt{P(i,w)P(w)}$, bound $\sqrt{P(w)}$ by the sum of the square roots of the joint probabilities and use the diagonal term one. The RP114 Gram bound gives $O(\epsilon/V)$ per retained symbol. Subadditivity bounds the full cell uncertainty by $O(\epsilon)$ per row, proving (8).

**For the original heat itself**, at $L\ge3d$, the full sum (3) with the same short code satisfies, for $0<\delta\le1/2$,
$$
 (1-\delta)G_B-C\{\epsilon+r\log(2/\delta)+u\log(2\beta)\}
 \le\widehat{\mathcal F}_L\le\mathcal F_L .                         \tag{9}
$$
If $r=0$, take $\delta=0$, omitting the $r$ term. At $r=u=0$ the loss in the lower bound is at most $2\epsilon$. This replaces the long code in (6) for estimating heat. It need not approximate the two separate entropy terms to additive precision.

Indeed let $A_t$ be RP114's affinity with **arbitrary** unit nonnegative vectors on the two output lists in place of both square roots of the ordinary output marginals. All the column bounds in that proof are uniform for such vectors by the operator norm, with one vector used on each side. Write $H=K_d/\sqrt{Z_B}$ and $D_0$ for the sum of omitted closing costs on one row. The tilted amplitude is $H_t=H\exp[-t(D_0(X)+D_0(Z))]$. For $t=\delta/24$ the integral over each omitted triangle in the squared norm of the tilted test is bounded by $C(t\beta)^{-3/2}$, by radial Haar integration, while the six-face cap remains $C\beta^{3/2}$. Therefore the calculation of RP114 (4) gives
$$
 A_t\le e^{\epsilon-G_B/2}(C\delta^{-3/2})^r(C\beta^{3/2})^u .
$$
The reverse tilt $-v$ with $v=(1-\delta)/24$ has $A_{-v}^2\le E_P e^{2v(D_0(X)+D_0(Z))}\le C^r$ by Cauchy and the ordinary $B$-circle moment. Hölder inside each output and over the outputs gives $A_0\le A_t^{1-\delta}A_{-v}^{\delta}$. When $r=0$ use the untilted estimate directly. Take the supremum over the two unit vectors, then apply the variational lower of §1 on the output alphabet to get (9). The upper is data processing. For example if $r=o(S)$ one can take $\delta=\sqrt{r/S}$ for $r>0$, making $r\log(2/\delta)=o(S)$.

**Decision.** For the early bounded gap implication prioritize (7)–(8). For a true normalized trace estimate retain both kinds of terms in (9). The late trace and interacting continuum identification remain open.

[Reproducible output](TENSOR114.txt). The coefficient two in (7) cannot be uniformly reduced. For the stationary binary sign transfer $\Pi+\lambda(1-\Pi)$ with $\Pi$ uniform averaging and $0<\lambda<1$, take two fixed gaps $d$ and let both slab lengths diverge. The two endpoint pairs become independent across gaps since both long powers converge to $\Pi$. Each pair retains the same positive mutual information, while $G_s\to0$.
