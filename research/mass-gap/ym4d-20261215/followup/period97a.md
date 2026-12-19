# PE97a. Recovering full Wilson log heat from two interlaced lists of ordinary circles

19 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-period97, from 2b4985f. Same-family working argument, no empirical or framework input, independent review open.

[AP75](alternate75.md) bounds the information lost on alternating pins by the **drop** of log heat. Add the divergence of just one row between periods and sum at two offsets. This recovers the entire log heat within absolute factors, with a finite stopping index even for an arbitrarily small signal. No lower bound on the overlap of a local operator with an eigenstate enters. No physical exponential upper is obtained here.

## 1. One period

Use the ordinary isotropic four-dimensional pure Wilson SU(2) measure, probability Haar, action $\beta\sum_p(1-\operatorname{ReTr}U_p/2)$, $\beta>0$, even spatial side $s\ge8$. Use the full positive symmetric transfer $T$ with spatial half weights and temporal links integrated, $R=T/\|T\|$, eigenvalues $1=r_0>r_1\ge\cdots\ge0$, $Z_b=\operatorname{Tr}R^b$, $G_b=\log Z_b$. Retain all gauge-invariant sectors. Use the strict positivity and Perron properties of [RT76 §1](rate76.md). Write $p_b(i)=r_i^b/Z_b$ on the nonzero spectrum, counting multiplicity. For even $b\ge4$ define
$$
 \mu_b(x)=R^b(x,x)/Z_b,\quad
 q_b(x,z)=R^b(x,z)^2/Z_{2b},\quad
 h_b(x,z)=\frac{R^b(x,z)}{\sqrt{R^b(x,x)R^b(z,z)}} .
$$
Thus $q_b$ is the ordinary opposite-pair density at period $2b$ with pointwise square, marginal $\mu_{2b}$ and $0<h_b\le1$. With natural logs, $D$ relative entropy, $I_b$ mutual information under $q_b$ and $S$ discrete Shannon entropy, put
$$
 J_b= E_{q_b}[-\log h_b]+D(\mu_{2b}\Vert\mu_b),\qquad
 \Delta_b=G_b-G_{2b}.
$$
The first term is $\Lambda_b/2$ in AP75. The point is the coefficient and the second term together. We have
$$
 \boxed{\quad
 \delta_b:=D(p_{2b}\Vert p_b)\ \le\ J_b
 =\delta_b+\tfrac12[S(p_{2b})-I_b]\ \le\ \Delta_b .
 \quad}                                                        \tag{1}
$$

In fact $2J_b=2G_b-G_{2b}-I_b$ by substituting the densities. The affinity of $q_b$ with $\mu_{2b}^{\otimes2}$ is at most $Z_{2b}^{-1/2}$ by the operator norm of $R^b$, hence $I_b\ge G_{2b}$ by log Jensen. Also
$$
 \delta_b=\Delta_b-b E_{p_{2b}}(-\log r_i),\qquad
 S(p_{2b})=G_{2b}+2b E_{p_{2b}}(-\log r_i).
$$

For the other sign use Holevo's measurement bound, as in [EA73](amplitude73.md) for a different mixture. Here is a direct proof covering infinitely many eigenvalues. The unit vectors $v_x(z)=R^b(x,z)/\sqrt{R^{2b}(x,x)}$ mixed with $\mu_{2b}$ have density operator $\sigma=R^{2b}/Z_{2b}$. Measuring their positions gives precisely the conditional law of $Z$ given $X=x$ in $q_b$. For a finite partition with multiplication projections $M_j$ put $a_j=\langle v_x,M_j v_x\rangle$, $c_j=\operatorname{Tr}(\sigma M_j)$. At $t>0$,
$$
 \langle v_x,(\sigma+tI)^{-1}v_x\rangle\ \ge\ \sum_j\frac{a_j^2}{c_j+t a_j}.
$$
Test the inverse quadratic variational formula on $A v_x$, $A=\sum_j a_j M_j/(c_j+t a_j)$, omitting null cells. Use $\langle A v_x,\sigma A v_x\rangle\le\operatorname{Tr}(A\sigma A)$. Subtract $1/(1+t)$, integrate over $t>0$ and average over $x$. Both differences are nonnegative by $\sigma\le I$ and scalar Cauchy. The left gives $S(p_{2b})$ by the log integral, the right the information with the partitioned position. Refining gives $I_b$ by continuity and strict positivity of the finite-volume densities. Finiteness follows from $Z_{2b-1}<\infty$. This proves (1).

A one-period corollary uses $d_b=Z_b-1\le1/3$. On every excited level $p_{2b}(i)/p_b(i)\le d_b(1+d_b)$. Thus
$$
 \frac{d_b}{12}\le
 [1-\sqrt{d_b(1+d_b)}]^2\frac{d_b}{1+d_b}
 \le\delta_b\le J_b\le d_b .
$$
Use $D(p'\Vert p)\ge\sum(\sqrt{p'}-\sqrt p)^2$. As $d_b\to0$, $J_b/d_b\to1$ for positive $d_b$, uniformly in dimension and eigenvectors. The smallness assumption can be removed by the next comparison.

## 2. Common periods and all multiplicities

For $4\mid B$, $B\ge4$, write $b_k=2^k B$, $c_k=3b_k/2$ and $L_K=\sum_{0\le k<K}(J_{b_k}+J_{c_k})$. Then
$$
 \boxed{\qquad L_\infty/2\le G_B\le4 L_\infty,\qquad
 \Delta_B\le J_B+\sum_{k\ge0}2^{-k}(2J_{c_k}+J_{2b_k}).\qquad}       \tag{2}
$$
Indeed extend $G$ to real $t\ge B$ using the **same** normalized spectrum. Differentiation is dominated by shorter trace powers. The second derivative is the variance of $-\log r_i$ under $p_t$. At fixed side the simple Perron top gives exponential decay of $G$ and its derivative at infinity by summability of squared eigenvalues. Hence
$$
 G_B=\int_B^\infty(t-B)G''(t)\,dt,\quad
 \delta_b=\int_b^{2b}(t-b)G''(t)\,dt,\quad
 \Delta_B=\delta_B+B\int_{2B}^\infty G''(t)\,dt .
$$
On $[2b_k,3b_k]$, $t\le4(t-c_k)$ and $B\le2^{1-k}(t-c_k)$. On $[3b_k,4b_k]$, $t\le3(t-2b_k)$ and $B\le2^{-k}(t-2b_k)$. Apply (1). The other side telescopes separately in each list. These costs are nonnegative and use no cancellation of a signed error per period.

There is a **finite relative rule**. Set $A=12\beta s^3$ and choose $K\ge1$ with
$$
 (2^K-1)B\ge e^{2A}(2A+\log16).
 \qquad\text{Then}\qquad L_K/2\le G_B\le8 L_K.                    \tag{3}
$$
The least such $K$ is $O(1+A)$. With the shifted action $e^{-A}\le T(x,y)\le1$ by counting the six plaquettes per spatial site per step. Thus $e^{-A}\le\|T\|\le1$, $G_B\le G_2\le2A$. The positive unit Perron vector satisfies $\psi\le1/\|T\|\le e^A$ by the eigenfunction equation and Cauchy. In particular $\|T\|\psi(x)\psi(y)\le e^A$. The Markov step $R(x,y)\psi(y)/\psi(x)$ dominates $e^{-2A}\psi(y)^2$ pointwise. Subtract this stationary component and renormalize to a stationary Markov contraction, giving $r_1\le1-e^{-2A}$. Therefore
$$
 G_{2^K B}\le e^{-e^{-2A}(2^K-1)B}(Z_B-1)\le G_B/16.
$$
The omitted sum is at most $2G_{2^K B}$, proving (3). The largest actual period can be exponential in $A$. A better terminal bound $G_{2^K B}$ can replace the minorization argument. This proof cannot discard the end of the sum merely by taking space first.

## 3. Consequences and adverse tests

* In [GA30 (5)](activation30.md) take $aB\sim C_*\log L$, $L=as\to\infty$, $a\downarrow0$, $B$ a multiple of four. Rounding up by fewer than four preserves a heat upper. The bound $L_K\le L^{\delta+o(1)}$ with $\delta<1$ suffices for the same conditional edge $3(1-\delta)/C_*$ on the differenced bounded family with the stated matching assumptions. The cost is the **sum**, not a single term or a mean without its factor $2K$. For the space-first drop in (2) division by $s^3$ gives a summable majorant at fixed $\beta$ using $G_2\le2A$. In particular an eventual exponential upper for the spatial limsup of $J_b/s^3$ at every even $b$ transfers to the same rate for $\Delta_B/s^3$. This last implication leaves a possible pressure residual.
* For every centered finite-cutoff vector and every normalized surviving wait $g=R^j f/\|R^j f\|$, $j\ge0$, at integer increment $u\ge1$,
$$
 \langle g,R^u g\rangle\le r_1^u\le\min\{1,(e^{8 L_K}-1)^{u/B}\}.
$$
This would give a full bound, including hidden modes, from $L_K\le e^{-m aB}/16$ at $aB\to\infty$. The much weaker GA30 allowance does not do this. A squared weight $\epsilon$ at energy $\epsilon$ next to weight one at energy one is invisible in a fixed-time limit, but dominates after wait $2\log(1/\epsilon)$ in the correlation. An independent factor of energy $L^{-2}$ contributes nearly $\log2$ at the GA30 period. It passes all the indicated positive-power upper allowances. A permanent extra zero state would invalidate the vanishing terminal term in (2). A nontrivial total matched continuum theory and a unique vacuum there remain separate.
* On a massive Bose control with energies $\sqrt{m^2+|2\pi j/L|^2}$, $m>0$, log heat at $T=C_*\log L$ is $o(1)$ if $m C_*>3$. Bound the energy below by $m-\epsilon+c_\epsilon|2\pi j/L|$ and sum geometric series. In the massless control omit the zero oscillator. Every $0<\|j\|_\infty\le L/(12T)$ contributes at least $-\log(1-e^{-1})$, defeating the GA30 upper. These are spectral controls only.
* For a diagonal transfer with eigenvalues $1,e^{-1}$, the overlap cost vanishes at every period while the marginal divergence equals $\delta_b$. For the symmetric two-state transfer with the same eigenvalues and uniform Perron vector it is the marginal cost that vanishes. Strictly positive approximants to the diagonal example follow by adding a small all-ones matrix and normalizing at the actual top. At any fixed finite set of periods continuity uses $x\log x\to0$.
* To see the need for overlapping scales in this general spectral argument, use a diagonal matrix with $M=\lceil e^{2B+\sqrt B}\rceil$ excited levels of energy one. Here $G_B\sim B$. At the first period $J_B=\delta_B=o(1)$ since both Gibbs laws are overwhelmingly excited, with probability of the vacuum at $2B$ at most $e^{-\sqrt B}$. The remaining unshifted list costs at most $G_{2B}=O(\sqrt B)$. An arbitrarily small positive perturbation preserves the separation by first controlling a finite prefix and bounding its tail by the first omitted heat. This tests a proposed shortening, without attributing that spectrum to Wilson theory.

## 4. A common normalization and independent repeats

Use the **unnormalized** ratios $k_l(x,z)=T^l(x,z)/\operatorname{Tr}T^l$. The alternative read is
$$
          J_b=E_{q_b}\log\frac{k_{2b}(X,X)}{k_b(X,Z)}.              \tag{4}
$$
This follows by canceling the two diagonal logs in expectation using the equal marginals. The numerator is a marginal. The denominator is an arc kernel divided by its own circle partition, not a two-row probability density.

Assume exact probability Haar proposals, real arithmetic and exact uniform coins. For fixed $x,z$ draw a fresh ordinary $l$-circle. In its two steps touching row zero, replace that row by $x$ on the outgoing step and by $z$ on the incoming step. Retain the temporal links and the two separate spatial half weights. The ratio of changed to original step products lies in $[e^{-2A},e^{2A}]$. Its expectation is $k_l(x,z)$ by cancellation before integration, since the remaining row-zero Haar integral is one. Thus multiplying by $e^{-2A}$ gives a valid conditional coin probability, with unconditional success $p=e^{-2A}k_l(x,z)\ge e^{-4A}$. The same multiplier works for both periods.

Use independent fresh circles and coins until first success at draw $W$. With $H_0=0$ and $H_n=\sum_{i=1}^n1/i$,
$$
 E H_{W-1}=-\log p,\qquad
 \operatorname{Var}(H_{W-1})=\sum_{i\ge1}(1-p)^i/i^2\le\pi^2/6.
$$
Indeed sum the tail probabilities. For the second moment the off-diagonal contribution $2\sum_{i\ge1}H_{i-1}(1-p)^i/i$ is the squared mean by differentiation in $1-p$ and the value at zero. At a fresh outer opposite pair $(X,Z)$ of period $2b$ subtract the independent harmonic reading at $(2b,X,X)$ from that at $(b,X,Z)$. The expected number of whole circles including the outer one is at most $1+2e^{4A}$. A circle of length $l$ costs at most $e^{l A}$ independent full Haar proposals in mean by shifted-action rejection, each costing $O(ls^3)$ local evaluations. Averaging lengths does not make this efficient.

Choose the period index uniformly from the two lists in (3) **before** the trial and multiply its answer by $2K$. The second moment is at most $(2K)^2(16 A^2+\pi^2/3)$ by conditional variance and the log range. Independent complete repeats numbering at least this bound divided by $\eta\epsilon^2$ suffice for absolute tolerance $\epsilon$ at failure probability $\eta$ by Chebyshev. No relative precision, reused history or access to an independent sampler at polynomial cost is claimed.

## 5. What to estimate next

Both summands in $J_b$ are expected posterior differences. [AP75 (1)](alternate75.md) supplies the first with factor $N=3s^3$ in front of its integral. For the second take one noisy row $U_t$ from period $2b$, independent round heat of time $t$ on its links, and let $F$ denote the full six-plaquette force there. Then
$$
 D(\mu_{2b}\Vert\mu_b)=
 \int_0^\infty E_{2b}\big|E_{2b}[F\mid U_t]-E_b[F\mid U_t]\big|^2\,dt .
$$
The second predictor uses the same displayed values with the short-circle posterior. This follows by translating the heat convolution, differentiating the two smoothed densities' relative entropy and integrating by parts on the sphere product as in [CI62](circle62.md). Both densities tend to one at fixed geometry. Test the **one-row** posterior change against the alternating integral before invoking the more expensive four-pin wiring. An independent hidden near-diagonal state would defeat dropping the one-row term. After space first, check separately the tail of the unweighted sum in (2), where invariant information could escape to periods diverging with side length. A positive rate in the weighted drop does not give this tail.

## Sources and checks

Levent Alpöge's [outline with Claude](https://alpo.ge/remark.pdf), p. 1 and p. 4 items 8–10, 12 and 14–16, describes gaining multiplicity by iterated theta lifts, pricing each lift and using a Bessel period common to character choices for further averaging. The separate December Alpöge–Anonymous–Claude project-zeros release is described in [Andrew Sutherland's verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), opening, whole build and ERH entry. Following [the branch reading](reading-alpoge.md), I inspected selected [unofficial mirror][mirror] files. M71675.lean 18–48 separates the finite family, number of repeats and approximation error. M34779.lean 96–149 charges successive additions including their scale. M04735.lean 48–76 and M60972.lean 31–55 define weighted exceptional sets and add their costs. M05796.lean 28–122 uses a common good choice in a distance estimate. The Wilson argument keeps one normalized spectrum under every repetition and pays for both lists. No arithmetic theorem is a hypothesis. No archive comparison or Lean replay.

Related sources include the [two-slab draft][two] (442), (727) for different observed entropy and arc comparisons, [QC35 §2](coding35.md) for the inverse quadratic method, and Alexander Holevo's information bound as described in [John Watrous, chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf#page=48), (5.260) and following discussion. Searched the branch handoff and selected earlier notes for entropy of the spectrum, opposite rows, purity, dyadic and common-period estimates, the repository's open PRs for Holevo plus Wilson and a targeted literature search on measurement and heat. No exhaustive search or priority claim. [Finite diagnostics](period97a.py) and [output](PERIOD97A.txt) test (1)–(4) and adverse replacements. The two-step change is exact rational arithmetic. The remaining finite comparisons use floating point with the tolerances in the script, without certified error bounds. These are author self-checks only.

[mirror]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md

## 6. An absolute threshold test on just one list

There is a simpler sufficient test for the **full** orthogonal complement. The threshold here is absolute on the entire volume. Let $K$ satisfy (3). Then
$$
 \max_{0\le k<K}J_{2^k B}<1/400
 \quad\Longrightarrow\quad
 J_B\le Z_B-1\le12J_B,\qquad r_1^B\le12J_B.                       \tag{5}
$$
No small terminal heat assumption is needed beyond the finite stopping rule. Indeed put $x=Z_b-1$, $y=Z_{2b}-1$. Then $y\le x^2$ by summing over the excited spectrum, and the proof of (3) gives $Z_{2^K B}-1\le e^{-2A}(Z_B-1)/16\le1/16$. If $Z_B-1>1/3$, some consecutive pair has $x>1/3$, $y\le1/3$. At this crossing the probability of the excited set drops by more than $1/20$. For $x\le1/2$ it drops from above $1/4$ to at most $1/5$ by $y\le x^2$. For $x>1/2$ it drops from above $1/3$ to at most $1/4$. But total variation is at most $\sqrt{\delta_b}$ by factoring the difference of squares of the root probabilities, Cauchy and the Hellinger bound in §1. Thus (1) precludes that crossing. Apply the one-period corollary of §1. This is also a rational check of the threshold, since $(1/4-1/5)^2=1/400$.

In particular, for a sequence of boxes, it suffices to bound the later costs separately by the same absolute threshold and the first by $e^{-g aB}/12$ at periods with $aB\to\infty$, $g>0$. Then $r_1^u\le e^{-g a u}$ for every integer $u\ge1$, uniformly after every surviving wait. This removes summation, the second list and an exponential accuracy requirement at every later period in this small-heat regime. It cannot replace (2) for general large heat. It leaves the actual Wilson bounds, the match of these boxes and nontriviality open.

For a check against an invisible sector take just a vacuum and one excited eigenvalue $r=e^{-a/L^2}$, and a symmetric two-state kernel with uniform Perron vector. The first cost satisfies $J_B\to0$ if $aB=o(L^2)$ despite $r^B\to1$. In this symmetric example use $J_B\le G_B-G_{2B}\to0$ and do not assume equality with $\delta_B$. Some later dyadic cost must exceed $1/400$ by the crossing argument. For a massive Bose control with $mC_*>3$ in §3, $G_B=o(1)$ makes the maximum small by (1). For the massless control the divergent $G_B$ forces a crossing on the infinite list for every sufficiently large finite box. These uses only need $\delta_b\le J_b\le\Delta_b$ and a simple top. For an abstract spectrum one may take $\delta_b$ itself as the cost. An additional exact vacuum would break the terminal argument.
