# RM135. Exact loss and purity with random sign counts

21 December 2026 UTC. Same-family working argument. Take the full ordinary Wilson SU(2) transfer and its actual Perron divisor as in [ST134](stopped134.md). The test below gives the exact **mean** loss on the two-circle swap, with bounded second moment and nearly linear expected cost in conditional field draws. The dynamical upper on that mean and the interacting continuum identification remain open.

## 1. Choosing how many signs to repeat

Suppose independent signs have any unknown mean $d\in[-1,1]$. For a list of length $L\ge1$ and $0<\eta\le1$ set $J=\lceil\log_2(2L/\eta)\rceil$, $t_j=2^{-j}$, $z=d^2$. There is a signed read with
$$
 E W=z,\qquad E W^2\le24(z+t_J),\qquad
 E\,\#\mathrm{signs}\le130(J+1)^2.                                  \tag{1}
$$
The count can be drawn before any signs.

Draw $j\in\{0,\ldots,J\}$ with probabilities $q_j=t_j/2$ for $j<J$, $q_J=t_J$. At each $l<J$ through $j$, independently average $64(J+1)/t_l$ signs and test whether the absolute average reaches $\sqrt{t_l}$. The final level $J$ always passes. Let $I_j$ indicate that $j$ is the **first** passing level. For two further independent means $U,V$ of $1/t_j$ signs each, return $W=I_j U V/q_j$. Draw all budgeted signs even if $I_j$ is already determined.

Imagine drawing all pilots and let $H$ be the first pass. Summing over the sampled level gives $E W=z$ and
$$
 E W^2\le 2E[z^2/t_H+2z+t_H].
$$
Indeed $E U^2=z+(1-z)t_j$, and $I_j$ has probability $\Pr(H=j)$. With probability at least $1-2J e^{-8(J+1)}\ge1-t_J$ every pilot misses its mean by at most $\sqrt{t_l}/2$ by the sign tail in [AL134](alarms134.md). Then $t_H\le4z+t_J$ by passage and $z\le(9/2)t_H$ by previous failure, also when $H=0$. The exceptional contributions to $E[z^2/t_H]$ and $E t_H$ are at most $z^2$ and $t_J$ respectively. This proves (1), since $z^2\le z$. The count follows by summing the geometric pilot lengths and using $q_j\le t_j$.

For example, given one actual ST134 history and one fresh proposal at each prefix, use (1) on the independent posterior signs of that proposal. This retains the integrated response, with all six-face normalizers. With the averaging below, $1-\prod(1-\bar W_i)$ estimates ST134 (6)'s mean exactly in $O(L\log^2(2L/\eta))$ expected signs. [AL134 §2](alarms134.md) fixes the counts deterministically. Here only the mixture over counts is unbiased. See [CR135 §1](critic135.md) for the comparison in the nonadaptive sign model.

### Sequential pilots save one logarithm

Allow the sign count to respond to signs. The first two bounds of (1) still hold at expected cost $O(J+1)$, uniformly in $d$. Keep the sampled level, independent fresh means and final compulsory pass. Replace the earlier pilots by the following independent procedures.

At level $l<J$ write $t=t_l$, $a=\sqrt t$, $C=8(J+1)$, and $S_k$ for the sum of the first $k$ signs in that pilot. Stop when
$$
            a|S_k|-3kt/4\ge C\quad\text{or}\quad a|S_k|-3kt/4\le-8,
$$
or at $k=32 C/t$. Pass only on reaching the upper threshold. Let $T_l$ denote the count.

* If $|d|\le a/2$, the chance of a pass is at most $2e^{-C/2}$. For both choices of sign, $\exp((\pm a S_k-3kt/4)/2)$ is a nonnegative supermartingale by the centered sign bound $E\exp(v(\sigma-d))\le e^{v^2/2}$. Stop at the first upper crossing or the cap. For $kt\ge64$, continuing past $k$ requires $|S_k-kd|>ka/8$, of probability at most $2e^{-kt/128}$. Summing gives $E T_l=O(1/t)$.
* If $|d|\ge a$, orient toward the mean and write $Z_k=a\operatorname{sgn}(d) S_k-3kt/4$. Its drift $\mu\ge a|d|/4$ makes $e^{-Z_k/2}$ a supermartingale. The lower exit has probability at most $e^{-4}$. At the cap the unimpeded $Z_k$ has mean at least $8C$, so the chance that it is below $C$ is at most $e^{-49C/64}$. Thus failure probability is below $1/8$. Bounded stopping gives $\mu E T_l=E Z_{T_l}\le C+1$ by the maximum overshoot.

Consequently $E t_H\le4z+t_J+4e^{-C/2}\le4z+2t_J$, summing the small-bias passage terms. For $z\ge t_J$ take $i$ the first level with $t_i\le z$. Independent pilots imply $\Pr(H\ge i+k)\le8^{-k}$ for $k\ge1$, so $E[2^{(H-i)_+}]\le1+\sum_{k\ge1}2^{k-1}8^{-k}=7/6$. Thus $z^2 E[1/t_H]\le3z$, also directly for $z<t_J$. This proves the second moment as above.

A pilot is requested with probability $\Pr(j\ge l)=t_l$. Hence the small-bias levels cost $O(J)$ in mean, and the at most three intermediate levels cost $O(C)$ by the cap. The large-bias levels together cost at most $4(C+1)\sum_{a\le |d|}a/|d|=O(C)$ for $d\ne0$, by geometric summation. The independent means cost $O(J+1)$. This uses within-pilot stopping, outside the fixed-allocation hypotheses of CR135. For fixed $\eta$, compare [AD135 (1)](adaptive135.md) on actual adaptive sign costs for the ST product in that oracle model.

## 2. Exact square roots

Write $h=1-\sqrt{1-z}$. To estimate $h$, multiply $W$ by an independent read $B$ of mean $1/(1+\sqrt{1-z})$. A pair of signs disagrees with probability $p=(1-z)/2$. If the first fresh pair agrees, put $B=1$. Otherwise count fresh pairs through the next disagreement, inclusive, obtaining $K$, and put
$$
 B=1-\sqrt 2\sum_{j=0}^{K-1} b_j,\qquad
 \sum_{j\ge0} b_j y^j=\frac{(1-y)^{-1/2}}{1+\sqrt{2(1-y)}}.
$$
The denominator's reciprocal has nonnegative coefficients of sum one by geometric expansion in $1-\sqrt{1-y}$. The coefficients of $(1-y)^{-1/2}$ are $\binom{2j}j/4^j\le1/\sqrt{j+1}$ by induction, so the partial sum of $b_j$ is between zero and $2\sqrt K$. For $p>0$ use $\Pr(K>j)=(1-p)^j$ to obtain
$$
 E B=1-\frac{\sqrt{2p}}{1+\sqrt{2p}},\quad E B^2\le1+8p E K=9 .
$$
At $p=0$ the first pair agrees surely. At most two pairs are needed in expectation. The count for this multiplier is adaptive and its second moment need not be uniformly bounded.

Use either $h=z$ and $B=1$, or $h=1-\sqrt{1-z}$ and the multiplier above. Take $A$ the average of $864$ independent copies of $WB$ at the **same** proposal. In either case $z/2\le h\le z$, $E A=h$ and $\operatorname{Var} A\le(z+t_J)/4$. Hence $E(1-A)^2\le1+t_J/4$. Conditional on an entire proposed path of length $L$, draw these estimates independently and put $Y=1-\prod_i(1-A_i)$. For arbitrary dependence along the path,
$$
 D=E[1-\prod_i(1-h_i)]=E Y,\qquad E Y^2\le2D+e^{Lt_J/4}-1\le2D+\eta. \tag{2}
$$
For the ST134 product in §1 take $h=z$ and average over the independent auxiliary proposals given the original history. For $D\ge\eta$, averaging $\lceil3/(\rho^2\eta\alpha)\rceil$ independent runs gives relative error at most $\rho$ except with probability $\alpha$, by Chebyshev. Reports may be negative. Using only signs and independent randomization, an almost surely finite unbiased read of a nontrivial loss vanishing at the fair law cannot be nonnegative throughout the interior of the bias range. Every finite transcript of positive probability at any such bias has positive probability at the fair law, also after disintegration over the independent random seed.

## 3. Only one link needs a cell constraint

In either experiment refine each next link into binary splits and an **exact** final value. First use three bits for the largest absolute quaternion coordinate and its sign, resolving ties by index. In this chart the unit vector is the normalization of $(\pm1,x)$ up to permutation, $x\in[-1,1]^3$. Bisect each remaining coordinate
$$
 r=\lceil\log_2(24(1+\beta))\rceil
$$
times. The final cell has chord diameter at most $2\sqrt3\,2^{-r}$ by the derivative of normalization on the chart. Each link uses $4+3r$ reports. Earlier links are revealed exactly. The binary splits change the ST134 product but its proof of $1-e^{-g/2}\le6 E Y$ applies unchanged to the refined filtration since the final likelihood is unchanged. The following purity read is invariant in mean under this refinement.

For either next-report forecast $f,h'$ use the same prefix, and propose from $q=(f+h')/2$. To obtain a new sign of mean $(f-h')/(f+h')$ at the proposal, choose a fresh fair source and draw an independent conditional field at the prefix from that source. For a binary report repeat until it matches the proposal. This costs two fields on average over the proposal, even at extremely biased splits.

For the final report, condition the current link to its cell $C$. Given the other links the full local density relative to normalized cell Haar is $w(v)/\bar w$, $w(v)=\exp(b\cdot v-\sup_{a\in C} b\cdot a)$, $\bar w=\int_C w\,d\mathrm{Haar}_C$. The six faces give $|b|\le6\beta$, hence $1/e\le w\le1$. At proposed $u$ accept the field's label with probability $w(u)/(4\bar w)$, resampling the entire trial on rejection. This has mean cost four fields over the proposal. To implement the coin, repeatedly take fresh cell Haar $v$ and a uniform $a\in[0,1]$ until $a\le w(v)$, accepting precisely if $a\le w(u)/4$ on that draw. One can replace the supremum by $b\cdot v_0+|b|\operatorname{diam}(C)$ at a cell point by increasing $r$ by one. Chart Haar is proportional to $(1+|x|^2)^{-2}dx$ by the surface Jacobian, so uniform box rejection costs at most 16 chart trials.

The sequential sign budget has a uniform first-moment bound at every proposal by §§1–2. Each new request is decided before the new field trials begin, so the expected number of labels at fixed proposal multiplies the single-label mean cost there. Averaging over proposals gives a total expected count, including proposals, of
$$
                 O(L\log(2L/\eta))                                  \tag{3}
$$
conditional field draws, without a factor $(1+\beta)^{3/2}$. This uses the **additional** ability to constrain the current link to the active cell. A single field may still cost $e^{12\beta n s^3}$ product Haar trials in expectation at period $n$ and side $s$, using restricted Haar for the constrained link. These are ideal arithmetic counts. Neither practical generation nor a uniform second moment for the computational cost follows.

## 4. A one-period test including invisible levels

At even spatial side $s\ge4$ and $n\ge8$ divisible by four, write $R=T_s/\|T_s\|$, $Z_n=\operatorname{Tr}R^n$, $K=R^{n/2}$ in spatial Haar coordinates. Take the ordinary antipode law $F(x,y)=K(x,y)^2/Z_n$. Compare
$$
 P=F(x_1,y_1)F(x_2,y_2),\qquad P'=F(x_1,y_2)F(x_2,y_1).
$$
Draw the common $x_1,x_2$ marginal, then both $y$ rows in order, using each report's fair mixture of the two conditional forecasts **at the proposed prefix**, as in [PL131 §1](period131.md). This is a proposal path and need not have law $P$ or $P'$. Each forecast needs just one ordinary circle with the appropriate $x$ fixed and the same earlier reports for that $y$. Take $L=6s^3(4+3r)$, and use the square-root version of (2). Then
$$
 \boxed{\quad E Y=D=1-\frac{Z_{2n}}{Z_n^2}.\quad}                    \tag{4}
$$
Indeed $q\sqrt{1-d^2}=\sqrt{fh'}$ pointwise. The integrated product is the affinity of $P,P'$ by disintegration. The four nonnegative $K$ factors close to $\operatorname{Tr} K^4$. No approximation, eigenvector draw, stationary substitution or coupling of earlier histories enters. Compare the different log read in [BA109 (7)–(8)](balance109.md) and the quadratic-cost bounded-second-moment product in [OP110 §3](tensor110.md).

Put $S=Z_n-1$. Since $Z_{2n}-1\le\min(S,S^2)$, we have $D\ge S/(1+S)$ and $D\ge2S/(1+S)^2$. At $n=M\sim A m$, $s=2M$, the target
$$
                            E Y\le 88/2025                          \tag{5}
$$
would first give $S<1$ and then $S\le1/44$ by monotonicity. On the inputs of [HD54 (1), §3](hard54.md) and [DL133 (4)](delay133.md), every $0<g<(\log44-3.775)/A$ would therefore bound the physical rate from below on all larger cubes eventually and on the specified centered phase limit. After any prior wait, a further $\lceil m u\rceil$ steps retain at most $e^{-gu}$ of the centered norm. For $M=A m\log m+O(m)$, $D=O(m^{-b})$ instead gives every $g<b/A$ with $g>0$. The fixed-window estimate (5) is equivalent to a small full-trace requirement up to constants. These bounded-loss tests saturate for extensive heat and do not resolve [GA30](activation30.md)'s weaker growing log allowance.

For one binary excitation of weight $a=e^{-M E}$ the deficit is $2a/(1+a)^2$, so equality in (5) at $a=1/44$ cannot be improved using just the two sums. An extra independent binary level with physical energy tending to zero forces $D\ge1/2-o(1)$ on the fixed window, regardless of its overlap with a chosen observable. The zero-deleted massless gas in [DL133 §4](delay133.md) already gives $D\ge2/(1+e^\pi)-o(1)$ from one oscillator. The massive gas passes for large enough fixed $A$ after refinement since $Z_M\to1$ in the successive limits. Arbitrarily many modes of fixed positive mass can defeat (5) by multiplicity. Deficits of independent factors compose by multiplying $1-D$.

**Source and decision.** Searched the branch records, main and open PRs for Wilson conditional sampling and prefix Hellinger tests. Consulted Tomer Adar, [Tight Simulation of a Distribution Using Conditional Samples](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2026.32), §§3–5, in particular Definitions 24, 27, Lemmas 30–31 and Algorithm 1. For strings in $\{0,1\}^n$ the first free bit after a prefix is a marginal sample. For $T\sim\mathrm{Bin}(k,p)$ the estimated-to-true Bernoulli divergence has mean at most $1/k$, since the quadratic upper divides the variance of the sample mean by $p(1-p)$, with deterministic endpoints treated separately. The proof adds these costs under the estimated prefix law, drawing edges independently. Here the first-free-bit construction extends to exact continuous leaves by the six-face bound. The relevant quadratic error is at the posterior sign, where a fixed count $k$ leaves a null second-moment term of order $k^{-2}$. The random resolution in (1) pays for that term before multiplying. Adar's full-distribution simulation and point-mass lower bound are different tasks. Next bound (4) in mean on the indicated Wilson histories, retaining both conditional integrations before multiplication. [Finite checks](methods135.py) concern identities and control examples only.
