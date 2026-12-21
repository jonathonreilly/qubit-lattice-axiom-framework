# WK138i. How many walk proposals the actual prefix law needs

21 December 2026 UTC. OpenAI Codex. Working calculation reconciling [the strip handoff](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap--defect-strips.md) at 500958214 and [the paired test §§1–2](replicas138.md) at 86ceed18f with this pass. The full Wilson two-walk proposal in that test has a genuine lower cost on the physical sequence, regardless of whether the desired gap exists.

## 1. Premature hits

Take either sign law there, isotropic Wilson SU(2), same cap, common proposed link, exact earlier pins and independent trials with freshly drawn fields and labels. Assume $s\asymp m\to\infty$ and $n\asymp m^3$ remaining elementary closings, each with its specified three earlier links, as in [FP136 §1](prefix136.md). Put $\ell=12\log(2Nm)$, $N=3s^3$, and $L=C\ell^{3/2}$ with a fixed valid constant as in the paired test. Let $b$ be the deterministic number of proposal rounds allowed **per gate**. For any positive coupling sequence and $8\mid M$,
$$
                 H_b\ge1-\exp\left[-\frac{c n}{\sqrt n+b/L}\right]-o(1).
                                                                         \tag{1}
$$
In particular $b=o(nL)$ gives a hit with probability tending to one even if the true stopped sum tends to zero. If $H_b\le1-\epsilon$ for any fixed $\epsilon>0$, then
$$
 b\ge c_\epsilon n L,\qquad
            E[\#\text{ conditional fields}]\ge c'_\epsilon n L\log n . \tag{2}
$$
Count proposals as in the unmodified two-walk test. Thus its $O(n\log^{5/2}m)$ expected bound with vanishing slack has the right order on sequences where the test succeeds. This is a statement about that algorithm only. It is no lower bound on arbitrary methods or on the true clipped cost.

**Conditional lower.** Use $q=v(f+h)/2$ on the cap of Haar volume $v$, with reference $\nu$ uniform there. Extend the same formula for $q$ to the group. It is a mixture of six-face tilts multiplied by $v$ and bounded by $L$ everywhere, by the cap volume and the global one-link supremum. We claim that with outer probability $1-o(1)$ at least $n/2$ gates have
$$
                 \nu\{q\ge n^{-1/2}\}\ge c_0>0 .                    \tag{3}
$$
Choose $\delta=10^{-4}$. If $\beta\le\delta\log n$ the whole group is used and Haar domination gives (3) at all gates. Otherwise use angular radius $r=(\delta\log n/\beta)^{1/2}\le1$ about the plaquette prediction. This ball is inside the cap and has $\nu$-mass at least $c_0$ by the spherical volume formula, since $\ell\asymp\log n$ and a whole-group choice requires $\beta\le100\ell$.

Outside this ball $\beta h_p\ge 2\delta\log n/\pi^2$ for the plaquette action without its coupling $h_p$. The unconditional first moment of $\beta h_p$ is bounded by the partition argument of [NY138i (7)](noisy138i.md), including projected row domination. Averaging either forecast at actual outer histories gives the same one-row marginal. Markov twice shows that the probability of a forecast mixture assigning less than $1/2$ to the ball is $O(1/\log n)$, and the fraction of such gates tends to zero in probability. No simultaneous conditional bound on the pins was assumed.

At any remaining gate some point $x$ of the ball has $q(x)\ge1/2$. Along every unit-speed great circle the second derivative of $\log q$ is at least $-6\beta$, by differentiating the positive mixture and keeping the score variance. Since $q\le L$ globally, follow the gradient at $x$ for distance $|\nabla\log q(x)|/(6\beta)$ to get $|\nabla\log q(x)|\le\sqrt{12\beta\log(2L)}$. Thus at every point of distance at most $2r$ from $x$,
$$
             \log q\ge-\log2-2r\sqrt{12\beta\log(2L)}-12\beta r^2
                          \ge-\tfrac12\log n
$$
eventually. This proves (3).

**Survival floor.** At fixed proposal $U$ the no-return probability after $j$ accepted steps is minimized at zero bias by the first-return series in the paired test. There it is $\binom{2d}d/4^d\ge c/\sqrt{1+j}$ with $d=\lfloor j/2\rfloor$, by the central binomial estimate. The lazy count at $k$ proposal rounds has binomial mean $kq/L$. Jensen and independence of the two walks therefore give the following conditional probability of reaching the cap and surviving $k$ rounds on a visit:
$$
      p_i(k)\ge c\int\frac{q}{1+kq/L}\,d\nu
                      \ge \frac{c'}{\sqrt n+k/L}                     \tag{4}
$$
at every gate satisfying (3). The cap entry in this formula is the **initial** draw. The zero-bias floor still applies when the two accepted step counts differ. Conditional on the outer history successive gates use independent randomness. Multiply $1-p_i(b)$ and apply (3) to prove (1).

For (2), the probability of no hit on a fixed history is its product of the failure probabilities. Every visit probability is at least this product. On histories satisfying the count in (3), sum the visit probabilities times $\sum_{k=0}^{b-1}p_i(k)$ over the good gates. This bounds the mean proposal cost below, even counting only one field per round. Now (1) gives $b\ge c_\epsilon n L$. The sum in (4) costs at least $c''_\epsilon L\log n$ per good gate by integration. The expectation of the no-hit product on these histories is at least $\epsilon-o(1)$. This proves (2). Ignoring visits after a successful pair without this product factor would give an invalid lower bound.

## 2. A solved regime of the actual hit test

At the small fixed couplings of [CW138i (3)](window138i.md), take its critical window with $\tau\to\tau_0$, full caps, and **all** gates, or omit any $o(V)$ fixed positions in a raw link order while keeping the earlier pins. Take $b/(VL)\to\infty$. Then
$$
                     H_b\longrightarrow 1-e^{-\Lambda},
       \qquad \Lambda=A_\beta m_*^{3/2}e^{-\tau_0}.                   \tag{5}
$$
Indeed [GT138i (1)](gate138i.md) bounds the mean omitted cost by $o(V)b_s(M)=o(1)$. The full sum converges in probability to $\Lambda$. Its largest term vanishes uniformly by [PF138i (1)](pins138i.md). For the retained gates the conditional hit probabilities differ from $v_i$ by between zero and $4L/(b+1)$ by the paired-test return calculation. Their sum thus has the same limit, and their maximum vanishes. The no-hit product converges in probability to $e^{-\Lambda}$ by expanding its log, hence also in mean. The paired-test calculation works with the entire group for every gate since the six-face bound holds there at fixed coupling, enlarging $L$ if needed. One may additionally omit all tree steps at zero true cost by NY138i.

The limit in (5) is a hit probability, whereas the corresponding clipped sum has limit $\min(1,\Lambda)$. The use of $1-e^{-1}$ in the paired-test lower comparison is sharp when $\Lambda=1$ in this full-list Wilson regime. Such a sequence exists by choosing the nearest even side to the solution of $\log V-\tfrac32\log\log V=M m_*-\tau_0$ with $8\mid M$, and $\tau_0=\log(A_\beta m_*^{3/2})$. Its aspect and coupling are different from [AP138](application138.md).

At the physical crossing, (1) rules out a cheap truncation and (2) only prices the original simulation if successful. The requested $1/5000$ ordinary or $1/80$ projected hit upper with the stated budget remains open. No field sampling or independent check.
