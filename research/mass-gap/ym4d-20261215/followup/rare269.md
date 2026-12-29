# RS269. A uniform static test for rare readings of the scalar action

29 December 2026 UTC. Same-family working argument, OpenAI GPT-6.3 Astra at max, on [PS269 (1)–(2), (11)–(12)](physical269.md) and its inputs. [Exact finite controls](rare269.py). No independent or formal verification.

## 1. What transfers to unbounded raw units

Use [PS269 §1](physical269.md)'s unselected isotropic Wilson SU(2) law $\mu$ in four dimensions, probability Haar and action $\beta(1-\operatorname{Tr}U_p/2)$ per positive face. Take stationary time with both spatial halves, integrated time links and the true Perron divisor, then local spatial limits through sides divisible by eight at each cutoff. Write $\mathcal I$ for the joint translation invariants. Use the same arbitrary finite orthonormal face rows $w$ and PS269's centered reading $W=W_w$, origin-cell scalar sums $U=W_v$, differences $d=w-v$, and boundary prediction $M$. The grid side is $\lfloor\beta^{1/160}\rfloor$. No scalar frequency, pressure curvature or support budget is imposed.

Allow a probability $\rho$ with bounded nonnegative $\mathcal I$-measurable density relative to $\mu$. There is no common density bound. For a record $X$ let
$$
  a_\rho(X)=\sup_f \frac{\operatorname{Var}_\rho(E_\rho[f(X)\mid\mathcal I])}
                              {\operatorname{Var}_\rho(f(X))},
        \qquad A(X)=\sup_\rho a_\rho(X).
$$
Use real functions of finite positive variance, with value zero for an empty supremum. If the record includes fresh randomness keep the same invariant algebra of the original field, with the independent randomization unchanged under every reweighting. For ordinary local readings on $\mu$, [VG264 §2](vacuum264.md) identifies the numerator with the reflected zero-energy weight after centering, unchanged by every forward wait. In particular this tests all raw second-norm units including standardized indicators of arbitrarily rare events.

Let $\epsilon$ be the uniform total variation upper at the given cutoff in the respective PS269 comparison. We obtain
$$
  a_\mu(W)\le A(W)\le A(U)+C\sqrt\epsilon
             \qquad(k\le\beta^\gamma,\ 0<\gamma<3/2240),             \tag{1}
$$
and
$$
  |A(W)-A(M+W_w^0)|\le C\sqrt\epsilon,\qquad
  A(W)\le A(M)+C\sqrt\epsilon
             \qquad(k\le\beta^\gamma,\ 0<\gamma<3/1400).             \tag{2}
$$
At **fixed** $k$ there is an equivalence, with no tightness assumption. Define $\Delta_M^{\rm BL}$ as the supremum over two positive-mass invariant restrictions of $\mu$ and all real $h$ bounded by one with Lipschitz constant at most one, of the absolute difference in expectations of $h(M)$. Then
$$
                       A(W)\to0\quad\Longleftrightarrow\quad
                                   \Delta_M^{\rm BL}\to0 .         \tag{3}
$$
All three claims hold along arbitrary sequences on the stated inputs. The stronger uniformity in $A$ is important. Equation (3) supplies a sufficient condition for the original unselected law. It does not turn a failure on another weighting into a failure on $\mu$.

## 2. Binary restrictions with their own probabilities

For disjoint positive-mass $D,F\in\mathcal I$, denote the laws of $X$ under $\mu(\,\cdot\,|D)$ and $\mu(\,\cdot\,|F)$ by $P,Q$. Use the same letters for their densities in an arbitrary common dominating measure $\zeta$. For $0<p<1$ set
$$
 J_p(P,Q)=p(1-p)\int\frac{(P-Q)^2}{pP+(1-p)Q}\,d\zeta
         =1-\int\frac{PQ}{pP+(1-p)Q}\,d\zeta                         \tag{4}
$$
with zero integrand on a joint null set. The equality follows by expansion after putting the second integral over the same denominator and using $\int P=\int Q=1$. We claim
$$
                       A(X)=\sup_{D,F,\ 0<p<1} J_p(P,Q).           \tag{5}
$$
This uses no pointwise probability on a singleton component. The zero convention applies if there is no disjoint pair.

For the lower, give $D,F$ respective masses $p,1-p$, using the original conditionals on them. This is an allowed density even if one of the sets is tiny. The variance explained by just this partition is $p(1-p)(E_P f-E_Q f)^2$. Its supremum divided by the raw variance is exactly $J_p$ by Cauchy in $pP+(1-p)Q$ with the centered testing function $(P-Q)/(pP+(1-p)Q)$. When this function vanishes, $J_p=0$. Conditioning on all of $\mathcal I$ can only increase the numerator.

For the upper it suffices to use bounded $f$ by truncation and contraction. For a fixed $\rho$, its numerator is the supremum of the variances explained by finite invariant partitions, by approximation of the conditional mean by simple functions. Approximate the density of $\rho$ in first norm by nonnegative normalized simple invariant densities. For the fixed partition and bounded $f$, both the raw variance and the finite explained variance converge. A part with mass tending to zero contributes at most that mass times $\|f\|_\infty^2$ to the second moment of the conditional mean. Refine the partition by the level sets of each simple density, increasing the explained variance. The resulting conditional laws on its positive-mass parts are the original restricted laws.

For these finitely many laws write $m_i,s_i$ for the mean and standard deviation of $f$, and $\pi_i$ for their new weights. Put $a$ equal to the right side of (5). If $a=1$ there is nothing to prove. Otherwise for each pair and every $0<p<1$, the two-part calculation above gives
$$
 (1-a)(m_i-m_j)^2\le a\left(\frac{s_i^2}{1-p}+\frac{s_j^2}{p}\right).
$$
The infimum of the parenthesis is $(s_i+s_j)^2$, also when a variance vanishes by taking endpoint limits. Thus the intervals with centers $m_i$ and radii $s_i\sqrt{a/(1-a)}$ intersect pairwise. Their largest left endpoint is at most their smallest right endpoint, giving one common point $c$. Hence
$$
 \operatorname{Var}_\pi(m_i)\le \sum_i\pi_i(m_i-c)^2
                              \le \frac a{1-a}\sum_i\pi_i s_i^2.
$$
The raw variance is the sum of the between-part variance and $\sum_i\pi_i s_i^2$. This proves (5).

For $\Delta_X$ the total variation diameter over all positive-mass invariant restrictions, (4)–(5) imply
$$
                         \Delta_X^2\le A(X)\le\Delta_X.             \tag{6}
$$
The upper uses $PQ/(pP+(1-p)Q)\ge\min(P,Q)$. For the lower one may take disjoint restrictions in computing the diameter. Given a measurement event, the difference across any restrictions is at most the essential oscillation of its invariant conditional probability. Disjoint upper and lower level sets approach this oscillation when positive. Give the two sets equal mass. Their indicator test has raw variance at most $1/4$ and between-part variance one quarter the squared probability difference.

## 3. Stability after optimizing the binary probability

Suppose another record $X'$ in the same measurement space has laws within $\epsilon$ in total variation of those of $X$ on **each** positive-mass invariant restriction. In (4) take $p\in[\delta,1-\delta]$ with $0<\delta<1/2$. The two partial derivatives of $PQ/(pP+(1-p)Q)$ are bounded respectively by $1/(1-p)$ and $1/p$, extending the Lipschitz estimate by continuity at zero. A common dominating measure for four laws thus gives
$$
                   |J_p(P,Q)-J_p(P',Q')|\le4\epsilon/\delta .
$$
The price of trimming $p$ is at most $\delta$ in the supremum. Indeed for $p<\delta$ the new denominator at $\delta$ is at most $\delta/p$ times the old one. The first formula in (4) yields
$$
                  J_\delta(P,Q)\ge\frac{1-\delta}{1-p}J_p(P,Q).
$$
The other end follows by exchanging the restrictions. Thus (5) gives
$$
                     |A(X)-A(X')|\le C\sqrt{\epsilon}               \tag{7}
$$
by taking $\delta=\sqrt\epsilon$ for small positive errors, with exact equality at zero. Trimming is in the auxiliary mixture **only**. There is no truncation of the measurement or lower bound on the original probabilities of $D,F$.

Adding independent noise to a record never increases $A$. Average a test over the noise conditional on the record. This preserves its invariant conditional mean and can only lower the raw variance. Apply (7) to PS269 (2) with $X'=U+W_d^0$ and to PS269 (1) with $X'=M+W_w^0$, dropping the exterior. This gives (1) and (2) above.

For (3) use (6). By PS269 (1), a unit-bounded test of $W$ costs at most $2\epsilon$ in expectation on each restriction to replace by $h(M)$ with $h(x)=E_0 f(x+W_w^0)$. The independent reference smoothing in PS269 §6 approximates $h$ uniformly, with arbitrarily small fixed error and uniformly bounded Lipschitz constant at that error for all sufficiently large cutoffs. Thus $\Delta_M^{\rm BL}\to0$ implies $\Delta_W\to0$. Conversely PS269 (12) and (1) give
$$
         \Delta_M^{\rm BL}\le C_k/T+C_k e^{C_kT^2}(\Delta_W+\epsilon)
                                      \qquad(T\ge1).
$$
Take the cutoff limit before $T\to\infty$. This proves (3).

On the [SH229 §3](shell229.md) inputs, at $\beta\asymp\log m$ on the same fixed physical boxes, vanishing of the right side of (3) for every allowed fixed-rank sequence suffices for simple vacuum on their closed buffered span, including their varying raw second-norm units. Indeed (1)–(3) and VG264 §2 bound the centered zero-energy weight by $o(1)$ there and the positive weight through physical $q\le1$ by $Cq^2$. Positive buffers preserve these bounds, and finite sums and then closure preserve the limiting orthogonality to extra invariant vectors. No uniform scalar bound on the actual Wilson law or totality of this span is inferred.

## 4. Sharpness and the original prior

For a two-sign input, revealing the sign with probability $u$ and otherwise erasing gives $\Delta_X=u$ and $J_p=u$ for every nondegenerate mixture. A symmetric flip with probability $(1-u)/2$ has the same diameter and $J_p=u^2(1-r^2)/(1-u^2 r^2)$ at input mean $r=2p-1$. Its maximum at equal weights is $u^2$. Thus (6) has two sharp ends.

For Bernoulli output probabilities $x,y$ under the two inputs, writing $t=px+(1-p)y$, (4) gives $J_p=p(1-p)(x-y)^2/[t(1-t)]$ for $0<t<1$. Dividing its denominator by $p(1-p)$ and minimizing over $p$ gives
$$
      \sup_p J_p=(\sqrt{x(1-y)}-\sqrt{y(1-x)})^2 .
$$
Indeed the denominator after division is $x(1-y)+y(1-x)+[p/(1-p)]x(1-x)+[(1-p)/p]y(1-y)$. Use the infimum of the last two terms by the arithmetic-geometric mean inequality, including limits at zero. Taking $x=1/2$ and changing $y=0$ to $y=\epsilon$ changes the optimized answer by $\sqrt{\epsilon(1-\epsilon)}$. The order in (7) is sharp.

For the original prior there is **no** such two-sided stability from uniform conditional total variation alone. Take $x=1$ and the same perturbation of $y$, at the same original $p=\epsilon^2$ in both experiments. The static fraction changes from one to $p(1-\epsilon)/(p+(1-p)\epsilon)$, tending to zero. The latter experiment still has diameter $1-\epsilon$. These are probability controls outside Wilson theory. Additional independent frozen signs or signs with transfer eigenvalues $e^{-1/(jm)}$, $j\ge1$, leave all recorded laws unchanged. With only $j=1$ the extra factor has edge one, while the product over $j$ has simple vacuum and zero edge on the finite-product completion. No measured upper by itself sees such factors.

**Method and decision.** I inspected Or Ordentlich and Yury Polyanskiy, [Strong Data Processing Constant is Achieved by Binary Inputs, v2, Theorem 1 and proof p. 1 and Theorem 2 p. 2](https://arxiv.org/pdf/2010.01987). Their proof fixes a likelihood ratio, then uses convexity on a simplex cut by one moment constraint. They state a countable input alphabet. Here the invariant algebra may be nonatomic. Finite invariant partitions and the common interval point above avoid an extremal prior on null labels. The new comparison uses the continuity cost in (7) and the Wilson approximations of PS269. Targeted main searches for Dobrushin scalar Wilson, Wilson binary input invariant and reweighting rare invariant returned no code hits. The open PR query for Wilson with Dobrushin returned a conditional crossover reduction. Compare [CC248 §1](crit248.md), [OC268 §§2–3](corner268.md) and [RB268 §5](rare268.md). Retain the sparse conditional scalar in (3) for the robust vacuum test. For the original prior a failure there requires an additional label-weight calculation. The surviving scalar, total interacting match, simple unselected vacuum there and a fixed physical loss on the entire complement after every wait remain open.
