# CT135. A product on actual antipodes for Wilson heat

21 December 2026 UTC. Same-family working argument. No independent verification. This gives a stationary identity without [BT134 (2)](tensor134.md)'s prefix collision sampling and a finite version on ordinary histories. It bounds the cost of resolving the conditional forecasts. Section 5 gives an unbounded sum for the logarithmic criterion. The decisive small-loss estimate remains open.

## 1. Two choices of reference

Use ordinary isotropic four-dimensional Wilson SU(2), probability Haar, face action $\beta(1-\operatorname{ReTr}U_f/2)$, full gauge projection, all temporal links, both spatial half weights. On even spatial side $s\ge4$ write $R=T_s/\|T_s\|$, $K=R^t$ in Haar coordinates, $M=2t\ge8$ divisible by four, $Z_j=\operatorname{Tr}R^j$, $D_x=K^2(x,x)$ with the operator square. Let $\psi$ be the unit positive Perron vector. Draw ordinary antipodes $(x,y)$ from $F=K(x,y)^2/Z_M$. Given $x$ the actual law of $y$ is $P_x=K(x,y)^2dy/D_x$.

Choose a strictly positive unit vector $h$ independently of $y$ given $x$ and set
$$
 \nu=h^2dy,\qquad Q=K(x,y)h(y)dy/(Kh)(x),\qquad
 A=(Kh)(x)^2/D_x,\qquad L=dQ/d\nu .
$$
Condition throughout on $x$ and the choice of $h$. Then $dP_x/d\nu=A L^2$, $0<A\le1$. The two choices used here are

* **Stationary.** Take $h=\psi$. Then $Q$ is exactly the conditional row after $t$ steps of the stationary Perron-conjugated transfer started at $x$. The actual history still has law $P_x$.
* **Finite.** Draw $b$ independently of $(x,y)$ from $D_b\,db/Z_M$, using one row of another ordinary circle. Take $h=K(b,\cdot)/\sqrt{D_b}$. Then $\nu=P_b$. The law $Q$ is the middle row of an ordinary bridge from $x$ to $b$ of length $M$. Only one of the two arms changes. In both laws keep the same strict prefix of $y$ and integrate the remaining links.

Reveal a complete record of $y$ in successive reports, allowing auxiliary uniforms with the same independent laws under $\nu,Q,P_x$. At report $i$ write $r_i$ for the conditional density ratio of $Q$ to $\nu$, $c_i=E_\nu[r_i^2\mid\text{past}]$, $W_j=\prod_{i\le j}c_i^{-1}$. Use positive densities and a finite list including the exact residual as in §2. Then
$$
 E_{P_x}W_{\rm end}=A,\qquad
 E W_{\rm end}=
 \begin{cases}
 1/Z_M &\text{stationary},\\
 Z_{2M}/Z_M^2 &\text{finite}.
 \end{cases}                                                     \tag{1}
$$
Indeed $L_j=\prod_{i\le j}r_i$ is the restricted likelihood and $L_j^2W_j$ is a mean-one martingale under $\nu$. At the end $L_{\rm end}=L$. In the first case average $\psi(x)^2/D_x$. In the second average $K^2(x,b)^2/(D_xD_b)$ over the two **independent** pins, where the outer square is scalar. Reusing $x$ for $b$ returns one identically.

On a fair binary report under $\nu$, let $d_i$ be the next sign mean under $Q$ at that past. Then $r_i=1\pm d_i$ and $c_i=1+d_i^2$. In general put $J=\sum_i(c_i-1)$. Pointwise,
$$
 (1\wedge J)/2\le J/(1+J)\le 1-W_{\rm end}\le1\wedge J.           \tag{2}
$$
This follows by expanding the denominator product and using the union bound. The score lies in $[0,1]$ on the **actual** history. An exceptional set for the finite version costs its probability under two independent ordinary circles. See [RM135 (4)](methods135.md) for the same mean on a different proposal path. Squaring a fitted conditional mean or integrating separately under its two arms need not give the prescribed score.

## 2. A logarithmic number of fair bits even with the wrong pin

Let $N=3s^3$, $0<\eta\le1/4$ and $z=\eta/100$. Put $a=z/[N(1+12\beta)]$. Use $J_0=O(a^{-3})$ positive-Haar cells of spherical diameter at most $a$ on each quaternion sphere, for example Voronoi cells of a maximal $a/2$ packing. The count follows from disjoint balls of radius $a/4$ and their Haar volume lower bound $c a^3$. Choose
$$
 D=2^B\ \text{the first power of two}\ \ge 2N(J_0+1)z^{-6}.
$$
At each link with the previous links known **exactly**, partition $[0,1)$ consecutively in the conditional cell probabilities of $\nu$. At the actual cell choose the point with an independent uniform relative coordinate. Rotate modulo one by a fresh **public** uniform shift revealed first. Reveal the first $B$ bits, retaining the relative coordinate privately until after those bits. Given the past and shift, the bit word is uniform under $\nu$. Call its bin ambiguous if it contains a rotated interval boundary, including the cut. Finally reveal the raw link and private coordinate. Continue in any fixed order.

Define $W^*$ to be zero on any ambiguous bin. Otherwise multiply just the $NB$ binary factors $(1+d_i^2)^{-1}$ from (1). Then, for either choice of reference,
$$
 \left|E W^* - E W_{\rm end}\right|\le 4z,
 \qquad B=O\!\left(\log\frac{(1+\beta)N}{\eta}\right).             \tag{3}
$$
The same error holds conditional on $x,h$. In particular no lower bound on the least conditional cell mass is paid. This saves the additive $O(\beta)$ bit budget in [BT134 §2](tensor134.md) for this bounded test. Exact preceding links and the allowed zero score on ambiguous bins matter.

**Local oscillation.** Both current raw laws given preceding links are mixtures of densities proportional to $e^{v\cdot u}$ with $|v|\le6\beta$, by conditioning on the other links of the bridge. For the stationary pair and marginal the same bound follows from the two half weights and Perron equation as in BT134 §2, or by taking the fixed-box infinite-time limit. Thus $\log(q/\nu)$, writing $q,\nu$ for the two conditional densities, has oscillation at most $12\beta a\le z/N$ on a cell. Once a bin determines a cell, the residual likelihood ratio is this ratio divided by its conditional mean, since the channel for the private coordinate is common. It is in $[e^{-z/N},e^{z/N}]$. The omitted residual product on a good path lies in $[e^{-2z},1]$.

**Cost of discarding.** Stop just after the $B$ bits of the first flagged link, before its residual, or at the end. Flag every ambiguous bin and optionally other events decidable there. For an event $E$ of this stopped record,
$$
 \begin{split}
 E_{P_x}[W_{\rm end}1_E]
  &= A E_\nu[L_\tau^2 W_\tau 1_E]\\
  &\le\min\{e^{2z/3}\nu(E)^{1/6},\ e^z Q(E)^{1/3}\}.              \tag{4}
 \end{split}
$$
The equality uses the martingale above. At a fair bit $E_\nu[r_i^4\mid\text{past}]=1+6d_i^2+d_i^4\le c_i^6$ and $E_\nu[r_i^3\mid\text{past}]=1+3d_i^2\le c_i^3$. Through the stop every residual paid is good. Iterating, with the factors frozen after stopping, gives
$E_\nu L_\tau^4 W_\tau^6\le e^{4z}$ and $E_\nu L_\tau^3 W_\tau^3\le e^{3z}$. Also $E_\nu L_\tau^2\le1/A$ by conditional Jensen. Apply Hölder to $(L_\tau^2)^{2/3}(L_\tau^4W_\tau^6)^{1/6}1_E$ for the first bound, and to the cube root of $L_\tau^2(L_\tau^3W_\tau^3)L_\tau 1_E$ for the second. Under $\nu$ ambiguity costs at most $N(J_0+1)/D$. Combining (4) and the good residual bound proves (3). Under the actual law alone a tiny reference bin need not be rare.

## 3. Raw conditional samples suffice in the finite version

Here is a polynomial, deliberately loose bound in the number of **conditional field draws**, using only exact pins of earlier raw links. It removes the need to evaluate conditional probabilities or condition on rare dyadic prefixes. Put
$$
 H=NB,\quad \lambda=z^3/(2ND),\quad u=z\lambda/[16(H+1)],\quad
 \rho=zu/[32ND(J_0+2)],\quad k=\left\lceil2NJ_0/(z\rho^2)\right\rceil.
$$
At each actual prefix draw $k$ independent current cells from each of the two conditional bridges, with all pilots independent given the actual data. Form empirical cell vectors $\widehat\nu,\widehat q$. Construct the same rotated intervals using $\widehat\nu$ and the same auxiliary uniforms as in §2. The forecast under $\widehat q$ of any final bin is obtained by the interval overlap fraction in each cell times its $\widehat q$ mass, summed over cells. Collapse a zero-length interval to its endpoint. Parent forecasts are sums over bins. Zero the score on any empirical ambiguity or observed bin of empirical forecast below $\lambda$. Otherwise multiply the $H$ factors using the empirical sign means, dividing each signed child difference by its parent probability. Call the result $\widehat W$. Then
$$
 0\le\widehat W\le1,\qquad
 \left| E\widehat W - Z_{2M}/Z_M^2\right|\le\eta.                   \tag{5}
$$

**Proof.** Each empirical vector has expected squared $\ell^1$ error at most $J_0/k$ by Cauchy and the sum of multinomial variances. Except on probability at most $z$ all $2N$ errors are $\le\rho$. At each link, every interval endpoint and every point with a fixed relative coordinate then moves by at most $\rho$ before rotation. The pilots can all be taken before the rotations. Over the independent rotations, the probability that any observed bin or boundary changes bin is at most $2ND(J_0+2)\rho$. The mean $\ell^1$ error of each final-bin forecast vector over rotation is at most $\rho+4D\rho$. Indeed first change the mixing masses at cost $\rho$, then couple the same relative coordinate and charge twice its chance of changing bin. Thus, except on additional probability at most $z$ in total, all observed bins and ambiguity indicators agree and every bin vector has $\ell^1$ error at most $u$, by Markov and the union bound.

On this event any retained bit has empirical parent mass at least $\lambda$. Its sign mean changes by at most $2u/\lambda$ by subtracting the two fractions. The change of the whole binary product is at most $4Hu/\lambda$ by telescoping. An additional rejection needs a true final-bin forecast below $2\lambda$. Stop at the first ambiguity or such bin in the **true** construction. The latter flag has $Q$ probability at most $2ND\lambda$ by conditioning at each link and summing the bin masses. Use (4) for the two first-flag events separately. In particular loss of the exact full score is at most $e^{2z/3}z+e^z z$. Add $2z$ for omitted good residuals and $2z$ for the exceptional empirical events. This proves (5). Rotating the intervals is important when tiny reference cells carry large forecast probability.

The $2Nk$ draws here are polynomial in $(1+\beta),N,1/\eta$, separately from the two input circles. A conditional field still can cost up to $e^{12\beta M s^3}$ independent Haar proposals in mean by the full Wilson action bound, using fixed endpoint rows and the pinned middle prefix. This is no efficient path sampler. The stationary version needs its true stationary conditional laws.

**With sign access instead.** For known coding and ideal independent conditional sign draws, [RM135 (1)](methods135.md) gives $E U=d^2$, $E U^2\le24(d^2+t_J)$ for $H$ positions. Independently count fresh sign pairs through the first agreement, inclusive, and divide this count by two to get $V$. Its geometric parameter is $(1+d^2)/2$, so $EV=1/(1+d^2)$ and $E V^2\le3/2$. Average 144 independent copies of $UV$ at the same prefix to get $B_i$. Then $E(1-B_i)=1/(1+d_i^2)$, $E(1-B_i)^2\le1+t_J/4$, since $d_i^2/(1+d_i^2)\ge d_i^2/2$. Independent reports given the path, zeroing the product on ambiguity, estimate $W^*$ exactly at second moment at most $e^{Ht_J/4}$ with $O(H\log^2(2H/\eta))$ expected signs. The signed estimate need not lie in $[0,1]$. This alternative counts a stronger oracle than (5). Reusing one draw in a sign pair would force agreement.

## 4. What would decide the comparison

With $S=Z_M-1$, the purity in (5) lies between $(1+S)^{-2}$ and $\min\{(1+S)^{-1},(1+S^2)/(1+S)^2\}$ by the positive spectrum. At $M/m\to A_0>0$, $s=2M$, a sufficient **open** bound on just this period is
$$
 \eta=10^{-4},\qquad E(1-\widehat W)\le 43/1000 .                   \tag{6}
$$
Indeed $43/1000+\eta<88/2025$. The purity bound first gives $S<1$, then $S\le1/44$ by monotonicity of $2S/(1+S)^2$ there. For the exact stationary version $E(1-W_{\rm end})\le1/45$ suffices directly. Apply [HD54 (1), §3](hard54.md) and [DL133 (4)](delay133.md) on their respective inputs. Every positive physical rate below $(\log44-3.775)/A_0$ would hold eventually on every larger periodic cube and on the specified centered phase limit. This is a norm bound, hence includes arbitrary prior waits. At $M=A_0 m\log m+O(m)$ a bound $O(m^{-b_0})$ with $\eta=O(m^{-b_0})$ gives every positive rate below $b_0/A_0$. Both tests saturate at large heat. For the weaker growing allowance of [GA30 (5)](activation30.md) see §5.

For one binary weight $w$, the two losses in (1) are $w/(1+w)$ and $2w/(1+w)^2$. A physical energy tending to zero forces losses at least $1/2-o(1)$ at fixed physical time even if stationary mass of the second state tends to zero. Indeed a reversible chain with stationary masses $(1-\epsilon,\epsilon)$ and transfer $r I+(1-r)\Pi$ for independent redraw $\Pi$ has $w=r^M$. Under stationary pair histories the rare state has probability $\epsilon$ at each end, whereas the ordinary first row has rare-state probability $[\epsilon+(1-\epsilon)w]/(1+w)$. Replacing the actual histories by stationary ones would lose that control. The first nonzero oscillator of the zero-deleted massless gas of [DL133 §4](delay133.md) already forces limiting losses at least $e^{-\pi}$ and $2/(1+e^\pi)$, respectively. Independent factors multiply the survivals. The massive gas passes for large enough fixed $A_0$ after refinement on those inputs. A finite heat test can exclude modes that would disappear in a local continuum limit.

**Decision.** Keep the mixed bridge until after averaging its signed next-bit response. Try (6) on the actual two-circle histories, or the stationary threshold when equilibrium conditionals are available. The estimates remove prefix collisions and the least-cell probability charge. They supply neither physical cancellation nor a matched interacting construction.

## 5. A finite sum for the log heat, also when it grows

A third choice gives a different conclusion. Set $h(y)=\sqrt{D_y/Z_M}$, so $\nu=F_Y$ is the actual marginal. Keep the same coding with the same exact preceding raw links. Increase $D$ if necessary to the first admissible dyadic size also satisfying $D\ge24(1+\beta)N(J_0+1)/z$. This preserves the logarithmic bound on $B$. Use every one of the $NB$ bit responses, including those on ambiguous links. Write $g_M=\log Z_M$ and $I_M=D_{\rm KL}(F\Vert F_X\otimes F_Y)$ for the raw mutual information. Then
$$
 g_M-\eta \le E_F U_M\le 6I_M-2g_M,\qquad
             U_M=\sum_{\rm bits}d_i^2.                            \tag{7}
$$
This $Q$ uses a square root of an integrated density. It requires different conditional forecasts from the two ordinary bridges in §3.

Indeed (1)'s conditional identity still holds. Averaging $A$ gives $\|Kh\|^2/Z_M\le 1/Z_M$. Thus $g_M\le E_F[-\log W_{\rm end}]$ by Jensen, averaging auxiliary randomness as well. At a bit $\log c_i\le d_i^2$. At each residual the conditional raw likelihood has log oscillation at most $12\beta$ times the chord diameter, since $K(x,y)$ and $\sqrt{D_y}$ each have one-link log Lipschitz constant $3\beta$ by the four spatial half faces and one temporal face. This persists through positive integration. Hence the residual $\log c_i$ is at most $24\beta$ even in an ambiguous bin, using $E_\nu r_i=1$ conditionally, and at most $z/N$ on a good bin. Under $F$, after forgetting $x$, each link's bit word is uniform given previous raw links and shift. The coding depends on these data alone besides the current link and its private uniform. The mean sum of omitted terms is therefore at most $z+24\beta N(J_0+1)/D\le 2z$.

For the upper, at each bit
$$
 \left(E_\nu[\sqrt{r_i}\mid\mathrm{past}]\right)^2
 =\tfrac12(1+\sqrt{1-d_i^2})\le e^{-d_i^2/4}.
$$
At every other report the root mean is at most one. Iteration gives $E_\nu[\sqrt L\exp(U_M/8)]\le1$ at fixed $x$. Jensen under $P_x$ after changing density gives
$$
 E_{P_x}U_M\le8 D_{\rm KL}(P_x\Vert\nu)-4 E_{P_x}\log L
 =6D_{\rm KL}(P_x\Vert\nu)+2\log A .
$$
Average over $x$ and use $E\log A\le-g_M$ to prove (7).

A bound at **every** period follows as well. With $\iota=\log(dP_x/d\nu)$, the root argument gives $E_F\exp(U_M/8-3\iota/4)\le1$ since $A\le1$. Apply [GE131 (1)](geometry131.md) in its raw form at $\alpha=1/2$, then Hölder with weights $2/5,3/5$. This gives
$$
 \log E_F e^{U_M/20}\le \tfrac35(g_{M/2}-g_M/2).
$$
Consequently for **any** change of the actual histories and randomizers of relative entropy at most $u$ from their original law, the mean of the unchanged $U_M$ is at most $12g_{M/2}-6g_M+20u$, by Jensen with the change of density. On [JH132i (1)](joint132i.md)'s inputs at $s=2M$ and $\log(1+\beta)=O(\log M)$, the mean **per link** is $O(M^{-1/11}+u/N)$, with $1/10$ on the stronger inputs. In particular the same power holds on any event of probability at least $\exp(-N M^{-1/11})$ for the first exponent. This gives a power for the integrated Wilson forecasts even under selection. Their total can still grow with volume.

On [GE131 §1](geometry131.md)'s raw interpolation input, at one fixed spatial side and coupling, for $n\ge8$ divisible by four,
$$
 \sum_{j=n+4,n+8,\ldots}\frac{4(E_F U_j+2g_j)}{j(j-4)}
       \le 6g_n/n .                                                \tag{8}
$$
Here each expectation uses its own period. Indeed the raw moment there with $\alpha=4/j$ and Jensen give $4I_j/[j(j-4)]\le g_{j-4}/(j-4)-g_j/j$. In the first $r$ candidate periods some mean is at most $6g_n(1+n/(4r))$ by summing the weights. Conversely (7) prices the log trace at the tested period. For [GA30 (5)](activation30.md) a mean at most $L_{\rm phys}^{\delta+o(1)}$ at its prescribed logarithmic period, $0\le\delta<1$ and $L_{\rm phys}$ its physical side, suffices on the bounded-probe and matching premises there. Rounding a period up to a multiple of four is harmless by monotonicity when starting from a heat upper. Conversely the mean allowance follows somewhere within a relative $o(1)$ increase from the heat allowance by (8), for example taking $r=\lceil n/\sqrt{\log L_{\rm phys}}\rceil$. The spatial differences of GA30 miss a spatially invariant binary factor. Its bounded heat cost can fit this growing allowance. This route alone gives no simplicity statement.

## 6. Readings and limits

Continued [the initial reading](reading-openai.md), [ST32](simultaneous32.md), [SD130](adelic130.md), [GE131](geometry131.md), [TW132](tensor132.md) and [BT134](tensor134.md) with the following steps in the original OpenAI TeX at revision d8a83e95f2784780115951f4e26343f0de305676. These are selected arguments, without a full audit or any arithmetic premise for Wilson theory.

* [Euclidean geometry, prices.tex 87–131](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L87-L131) groups tensor powers by the number of copies of a block. The count $\binom nj$ survives as a shared index. Bounding the sum by $n+1$ times its largest block works after taking roots. In (1) even a constant error in a sum can change the seed. Each binary split retains both weights through the exact second moment.
* [Arithmetic tensor geometry, main.tex 2492–2523, 2556–2566](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2492-L2566) distinguishes absolute error from a potentially large divisible term. In the line case the absolute Frobenius error relative to the identity is at most $2^{-7E/2}$ by counting entries. A robust rank bound is still invoked for the other error. In (3) oscillation controls the good residual only. Probability of an unresolved interval must be charged separately and no rank bound handles it.
* [Adelic comparison, main.tex 14653–14718](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14653-L14718) uses full rank with bounded integer determinant to bound a kernel, then charges discarded lower digits in conditional entropy. The reverse conditional entropy uses equality of the two reading laws. Here $P_x$, $Q$ and $\nu$ generally differ. The two powers in (4) are proved under a common stopped likelihood, with no equality of the three laws.
* [Simultaneous comparison, main.tex 10839–10880](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10839-L10880) truncates a high ghost component modulo $p^L$. Changing the lift at position $i$ by a multiple of $p$ changes its weighted term by a multiple of $p^{m+1}$, sufficient because $m\ge L-1$. In §3 changing an interval by an arbitrarily small amount can move most of the forecast across a bin edge. Averaging the rotation before charging the displacement replaces the missing uniform stability.
* [Dedekind zeta application, main.tex 7657–7711](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7657-L7711) bisects a list of sectors by count. Its two wall functions simultaneously exceed zero on arcs of total measure $O(D_0/L)$, with minimum bounded by $2D_0$. Thus the overlap costs $O(D_0^2/L)$ irrespective of the smallest angle. In §3 moving each projected point costs the measure of shifts that cross a grid edge. This estimate is independent of the smallest cell probability. It yields no cancellation of the mixed bridge response itself.

For comparison T. Choulli and T. R. Hurd, [§4, Theorem 4.1](https://doi.org/10.3390/e3030150), discuss a predictable process for likelihood powers strictly between zero and one. Here the square is compensated multiplicatively in discrete time by direct conditioning. Searches of main and open PRs for stationary collision, reciprocal heat, Wilson bridge collision and conditional purity and literature searches on sequential likelihood powers and Wilson antipodal heat supplied no dynamical estimate used above. [Exact finite checks](tensor135.py) test both references with a nonuniform Perron vector, the stopped moments, independent pins, a concentrated rare interval and displacement across a grid edge.
