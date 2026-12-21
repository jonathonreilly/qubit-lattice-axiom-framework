# ST134. One ordinary period with a bounded price for each history

21 December 2026 UTC. Working argument, pure isotropic four-dimensional Wilson SU(2), probability Haar and cost $\beta(1-\operatorname{ReTr}U_f/2)$ per face. Use [DL133](delay133.md)'s **full** transfer with both half weights, gauge projection, all temporal links and its actual Perron divisor. No assumption on the temperature dependence of a gap.

## 1. Retain the whole past, clip only the total loss

At even side $s\ge4$ and period $n=2p$ divisible by four, $p\ge4$, write $R=T_s/\|T_s\|$, $K=R^p$ in spatial Haar coordinates, $Z=\operatorname{Tr}R^n$, $g=\log Z$. Let $F=K(x,y)^2/Z$ be the two antipodal rows and $H=F_X\otimes F_Y$. Reveal all of $X$ and then the $N=3s^3$ links of $Y$ in any fixed order. Write $f,h$ for the conditional densities of link $i$ given the strict prefix under $F,H$. Equivalently use the **same** ordinary circle with and without the pins on $X$, retaining the previous $Y$ pins either way. Set
$$
 v_i=\int\frac{(f-h)^2}{2(f+h)},\qquad
 C_n= E_F\left[1\wedge\sum_{i=1}^N v_i\right].
$$
Then
$$
 \boxed{\qquad (1-e^{-g/2})/6\le C_n\le
       \min\{1,171g/4\}.\qquad}                                      \tag{1}
$$
This uses neither a longer comparison circle nor a distribution conditioned on earlier successful tests. An exceptional set of complete histories of probability $\eta$ under **this ordinary law** costs at most $\eta$, independently of the number of links or $\beta$. Its probability must still be paid.

**Proof.** As in [PL131 §1](period131.md), the affinity $a=\int\sqrt{FH}$ lies between $Z^{-3/2}$ and $Z^{-1/2}$. Indeed pair $K/\sqrt Z$ with the two marginal roots. Its norm gives the upper. For the lower, each root dominates the unit positive Perron vector divided by $\sqrt Z$ by the spectral diagonal, and the kernel is pointwise nonnegative. For the entire triangular discrimination in our convention,
$$
 D=\int (F-H)^2/[2(F+H)],\qquad 1-a\le D\le2(1-a)
$$
by comparing the two squared distances pointwise.

Let $z$ be the preceding likelihood $H_{<i}/F_{<i}$ including $X$, initially one. This is a positive martingale under $F$, with next value $z'=zh/f$. For $b(z)=2z/(1+z)$ direct subtraction gives
$$
 b(z)-E_f b(z')=\frac{2z^2}{(1+z)^2}\int\frac{(h-f)^2}{zh+f}.
                                                                    \tag{2}
$$
The sum of expected drops equals $D$. Each drop lies in $[0,4v_i]$, and is at least $4v_i/9$ if $1/2\le z\le2$, by comparing the two denominators. All formulas hold with continuous positive Wilson densities, including at extreme pins.

Stop **before** the first link at which the predictable cumulative cost including that link would exceed one. The drops paid up to the stop total at most $4C_n$ in mean. On crossing, the conditional remaining expected drop is at most two since $0\le b\le2$, and the crossing probability is at most $C_n$. Thus $D\le6 C_n$. Conversely stop **after** the first likelihood exit from $[1/2,2]$. The expected sum of costs through that link or the end is at most $9D/4$. The convex function $(z-1)^2/[2(1+z)]$ has final expectation $D$ and is at least $1/12$ on exit. Conditional Jensen bounds the exit probability by $12D$. Therefore $C_n\le57D/4$, proving (1).

For comparison see [Jayram's one-sided Hellinger bound, Theorem 1 in Yihong Wu's notes](https://www.stat.yale.edu/~yw562/teaching/SDS677/chainrule-H2.pdf#page=2), where conditional costs are summed without clipping. Equation (2) is a direct proof for the triangular cost in both directions with stopping. It does not equate the true law to PL131's successive survivor laws. It saturates when the **total** heat is large, so it cannot be used for a small density alone.

## 2. A fixed-window test of the slowest signal

At spacing $1/m$ choose $M$ a multiple of four, $M/m\to A\in(0,\infty)$, $s=2M$. A sufficient estimate on just this period is
$$
                         C_M\le1/550 .                              \tag{3}
$$
Indeed $1-6/550>\sqrt{44/45}$. By (1), the full excited trace is below $1/44$. Apply [HD54 (1), §3](hard54.md) at every large cutoff, then [DL133 (4)](delay133.md) with its phase, information, tail and common refinement hypotheses. Every $g_*<(\log44-3.775)/A$ with $g_*>0$ is a lower physical rate on all periodic cubes of side at least $2M$ eventually and on the indicated centered phase limit. The norm loss over any further physical time $u$ is at least the fraction $1-e^{-g_*u}$ after **arbitrary** waits, rounding steps up. This implication includes all levels on the cubes. The interacting identification is separate.

At the longer $M\sim A m\log m$, $s=2M$, one needs a power, for instance $C_M=O(m^{-b})$ for any fixed $b>0$. Then $Z-1=O(m^{-b})$ and every positive rate below $b/A$ follows on the same inputs. The earlier entry estimate need not be used. The price is that the clipped sum only helps at the **output** of [DL133 (2)](delay133.md) unless one has a stronger comparison. On either scale, even **one** binary level with physical energy tending to zero forces $C_M\ge(1-1/\sqrt2)/6-o(1)$ on the first scale or $C_M\ge m^{-o(1)}$ up to a constant on the second. For the zero-deleted massless free gas the mode with $ME\to\pi$ alone gives $\liminf C_M\ge(1-\sqrt{1-e^{-\pi}})/6>1/550$, where $E$ is in lattice units. Conversely the massive free gas of fixed positive physical mass has $g\to0$ as $A\to\infty$ after refinement on the first scale, by summing the exponentially decreasing momentum shells, so it can pass. These tests require the corresponding full row densities or, for the spectral bounds alone, just their heat.

## 3. A uniform Wilson cutoff for the current link

Only the current forecast pair needs to be resolved. Set $B=1+6\beta$, $0<\epsilon<1/2$, $L=\log(100 N B^2/\epsilon)$. It suffices to keep real polynomial degrees through
$$
     k=\left\lceil 8\left(\sqrt{BL}+ L/\log(2+L/B)\right)\right\rceil .       \tag{4}
$$
The resulting clipped mean differs by at most $\epsilon$. In particular the degree at polynomial precision is $O(\sqrt{(1+\beta)\log m}+\log m)$ on the polynomial couplings and sizes above. Unlike a relative approximation at an arbitrary nearly forbidden pin, this assertion is about a bounded discriminant.

Indeed each law is a mixture of $\phi(u)\propto e^{t a\cdot u}$ on unit quaternions, $|a|=1$, $0\le t\le6\beta$, from the six incident faces. Let $J$ be the difference of two independent Poisson counts of means $t/2$. Then
$$
 e^{t(\cos\theta-1)}=E\cos(J\theta),\qquad \cos\theta=a\cdot u .
$$
Discard $|J|>k$, obtaining a polynomial by the cosine recurrence. The uniform error is at most $2e^{-2L}$ before normalization. For $L\le B$, use the exponential moment $\exp[t(\cosh v-1)]$ at $v=\sqrt{L/B}\le1$ and $\cosh v-1\le v^2$. For $L>B$, take $v=\log(2+L/B)$ so $t(\cosh v-1)\le B e^v/2\le3L/2$. Each exponent $kv-t(\cosh v-1)$ exceeds $2L$. The original normalizer in this convention is at least $B^{-3/2}/25$ by integrating the Haar density $(2/\pi)\sin^2\theta$ out to $B^{-1/2}$, using $\sin\theta\ge2\theta/\pi$ and the exponential lower $e^{-1/2}$. Keep this normalizer, then average the truncated polynomial over the **actual** staple posterior for each forecast. Thus the error is at most $50 B^{3/2} e^{-2L}$ per density. Take the positive part of each approximation before evaluating the integrand, defining zero over a double zero. Both partial derivatives of $(x-y)^2/[2(x+y)]$ have absolute value at most $3/2$ in the positive quadrant. Summing the errors proves the assertion, with no change to earlier links.

For a check on resolution, the mixture against $1+\operatorname{Re}(a_1+i a_2)^j$ at radius $B/2$ in [LP132 §5](lifts132.md) and the uniform law agree on all moments of degree below $j$. Yet their triangular cost is at least
$$
 [1+(4j+4)/B]^{-2j}/[12(j+1)]
$$
by that note's multiplier lower and orthogonality. Here $B\ge2$. For example at $B=m$ take $j=\lfloor\sqrt{m\log m}/4\rfloor$. This lower is $m^{-1-o(1)}$ or larger. This is a test of the mixture argument, without claiming realization of that prior by Wilson pins.

## 4. What has to cancel

At a prefix propose $u$ under $(f+h)/2$. Given $u$ the posterior mean of its fair source sign is $d=(f-h)/(f+h)$. Thus $v_i=E d^2$. Equivalently $d=\tanh(X/2)$ with the exact four-completion integral of [WS133 (2)](score133.md) for this same period and these pins. Keep the sign inside the integral before taking the hyperbolic tangent. Independent sign draws given the same prefix and proposal have product mean $d^2$. Reusing one gives one. Clipping must be applied to the sum of **means**, not to one signed realization.

### A square-root number of fresh signs

Here is a bounded-second-moment test which avoids estimating the conditional means to high precision. Given the entire ordinary history, take fresh, independent proposals at its $N$ prefixes, one mixture draw per prefix. At fixed proposal and prefix draw $k\ge2$ independent posterior signs with mean $d$, and use
$$
 A_i=\frac{1-\bar\sigma_i^2}{1-1/k},\qquad T=1-\prod_{i=1}^N A_i .
$$
The proposals and signs are auxiliary. The revealed link for the next prefix still comes from the original history. Conditionally on a proposal,
$$
 E A_i=1-d^2,\qquad
 E A_i^2=\left(1+\frac{2}{k(k-1)}\right)(1-d^2)^2+
                  \frac4k d^2(1-d^2)\le1+\frac2{k(k-1)}.          \tag{5}
$$
Indeed $1-A_i$ averages the products of **distinct** signs. Subtract $d$ from each sign. The part linear in the centered signs has variance $4d^2(1-d^2)/k$, and the centered pair products are mutually orthogonal and orthogonal to the linear part. Their variance contribution is $2(1-d^2)^2/[k(k-1)]$. Use $4/k\le2$. Thus
$$
 (1-e^{-1}) C_n\le E T= E_F[1-\prod_i(1-v_i)]\le C_n,\qquad
 E T^2\le 2E T+\exp(2N/[k(k-1)])-1.                                \tag{6}
$$
Use the union bound and $1-\prod_i(1-v_i)\ge1-\exp(-\sum_i v_i)$. At $k=1+\lceil\sqrt{2N}\rceil$ this gives bounded variance. At identical forecasts the second moment is exactly $(1+2/[k(k-1)])^N-1$, so $k=o(\sqrt N)$ fails even there for this estimator. Sampling the same hidden completion twice breaks (5). Individual reports may be negative.

In fact $E T$ can replace $C_M$ directly in (3), without the constant loss in (6). Write $M_i=\prod_{j\le i}(1-v_j)$. Since $M_i\in[0,1]$, $D\le1-E_F[M_N b(z_N)]$ with $z_N$ the final likelihood. The conditional drop of $M_i b(z_i)$ is $M_{i-1}$ times the sum of $(1-v_i)$ times (2) and $v_i b(z_{i-1})$, hence at most $6M_{i-1}v_i$. Sum and telescope to get $D\le6E T$.

The expected number of conditional field draws per history is at most $N(1+kC B^{3/2})$ by [PL131 §3](period131.md)'s rejection for a posterior label. The one-link Haar density conditional on all other links is at most $25 B^{3/2}$ by §3. Propose a fair label and sample its conditional field without pinning the current link. Accept with probability the full one-link conditional density at the proposed $u$ divided by this bound, integrating out the sampled link in that density. The mean number of tries at $u$ is the bound divided by the mixture density, so integration over the proposal gives the bound itself. Each field drawing from free Haar links with its pins fixed still costs up to $e^{12\beta n s^3}$ proposals in expectation. These are ideal costs. No efficient sampler follows.

### Common periods and the two arithmetic sources

Reused [the saved reading](reading-alpoge.md) and [PL131 §4](period131.md). In Levent Alpöge's [outline](https://alpo.ge/remark.pdf) p. 1 and p. 4 items 8–10, 12, 14–16, square-root chain length, multiplicity, level and divisibility costs, a shared Bessel period and further averaging play distinct roles. In the [November mirror][nov] the weighted chain and product of denominators are in Formalism/ThetaLiftIndependence/Statement.lean 10–45. Under Development/AbelianVarietyTheory/Proofs, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 takes a tower and three rung hypotheses. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 multiplies both normalization factors, uses rapid decay before and after the first step and exchanges finite sums under the indicated hypotheses. Here (5) uses orthogonality on repeated signs at **one** proposal, and (6) pays for multiplication across links at a **common** period. The square-root depth follows from the variance formula, without any analogue of divisibility or new spectral multiplicity.

Separately consulted the December Alpöge–Anonymous–Claude [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), target table and build. In the [December mirror][dec] M40988.lean 12–36 defines the clipped integral and the separate truncated inequality, M71675.lean 30–48 includes weighted constraints and rational approximation, and M98999.lean 46–109 pays for a high tail and displacement separately using nonnegative shares. Here (4) pays absolute angular truncation before summation and (1) controls a different clipping in probability. Neither arithmetic release is used as a physics estimate. These are selected source readings, without archive byte comparison or Lean replay.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P

**Decision.** Try (3) by bounding the sum outside an exceptional set of **histories** whose probability plus the retained mean is below $1/550$. There is no factor $N$ multiplying that exceptional probability. This avoids a sixfold recurrence but requires a new dynamical upper even at the first fixed window. Another path keeps the delayed comparison where an earlier small heat density is available. Neither upper has been obtained. [Finite checks](stopped134.py) compare direct and sequential costs, including rare histories, omitted normalization and repeated labels.
