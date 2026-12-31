# PW312. A logarithmic average of ordinary purities counts stationary Wilson phases

31 December 2026 UTC. Same-family working argument with [exact finite controls](crit312.py). Uses [LF43 §1](lift43.md), [PV109 §§1–3](phase109.md) and, only for the physical band, [VG264 §§1–3](vacuum264.md). No empirical premise or independent verification.

Use isotropic pure four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\mathrm{Tr}U_p/2)$ on each positive face. Keep one $0<\beta<\infty$ throughout a comparison of sides. Write $W$ for the ordinary periodic partition, $p_n=n^{-4}\log W(n,n,n,n)$ and $p_\infty$ for the bulk pressure. Its existence follows by the bounded boundary cost as in [UD311 §2](unique311.md). Use both spatial half actions and integrated time links, with $Z_n(t)$ the trace of the $t$-th power of the full physical row transfer on side $n$ divided by the $t$-th power of its own Perron value. For $4\mid n$, $n\ge8$, put
$$
 A_n=n^4(p_n-p_\infty),\qquad
 \alpha_n=\frac{W(n,n,n,n)}{W(n/2,n,n,n)^2}
          =\frac{Z_n(n)}{Z_n(n/2)^2},\qquad L_n=-\log\alpha_n .
$$
Ordinary two-circle readings as in [L29 §1](lift29.md) have mean $\alpha_n$ after marginalizing the arcs. Take the log **after** the mean.

## 1. A finite list and an infinite-side consequence

For any integer $K\ge1$ take $S$ such that $n_i=S/i$ is a multiple of four at least eight for every $1\le i\le K$. Then
$$
 \boxed{\quad A_{S/K}\le D(S,K)
   =\frac1{K^4}\sum_{i=1}^K ((i+1)^4-i^4)L_{S/i} .\quad}                 \tag{1}
$$
The weights sum to $C_K=((K+1)^4-1)/K^4=1+4/K+6/K^2+4/K^3$. A weighted geometric mean of the purities with weights divided by $C_K$ strictly above $2^{-1/C_K}$ gives $D<\log 2$. This allows individual failures. The threshold tends to one half. The scale list is finite for every fixed strict common margin over one half.

For instance $K=100$ allows $\alpha_{S/i}\ge13/25$ at $2\le i\le100$ and $\alpha_S\ge1/4$. Indeed the former log losses are at most $\log2-1/26$ by $\log(26/25)\ge1/26$. Thus
$$
 D-\log 2\le(C_{100}-1+15/100^4)\log 2-(C_{100}-15/100^4)/26<-1/100
$$
using $\log2<7/10$ by the exponential series. This is a sufficient test on the indicated common coupling, with no claim that these values occur. A common multiple $S$ can be large even when the ratio of the largest to smallest side is only $100$.

At fixed $\beta$ define
$$
 d=\liminf_{k\to\infty}A_{4k},\qquad
 b=\liminf_{N\to\infty}\frac{1}{\log N}\sum_{k=2}^N\frac{L_{4k}}k .
$$
Then
$$
 \boxed{\quad d\le b,\qquad
 \#\{\text{translation-ergodic stationary Gibbs laws}\}\le
       \lfloor e^d\rfloor .\quad}                                      \tag{2}
$$
If $d<\infty$, **every** stationary Gibbs law is a mixture of this finite list. Each law in the list has weight at least $e^{-d}$ in any ordinary torus limit taken along a subsequence attaining $d$. In particular $b<\log2$ gives stationary uniqueness at this coupling. Stationary means invariant by all lattice translations. No cone, ergodic decomposition hypothesis, mixing rate or uniform gap is needed here.

**Proof of the pressure assertions.** For $n<m$ and $r=n/m$,
$$
 0\le A_n\le[(2-r)^4-1]L_n+r^4 A_m,\qquad A_n\le15 L_n.                 \tag{3}
$$
By the positive spectral list in each orientation, pressure is increasing and convex as a function of each reciprocal period with the others fixed, using the perspective of the log sum of exponentials. In particular $p_n\ge p_\infty$. At each of the four changes from $n$ to $m$, let $x$ be $n^4$ times the pressure drop accumulated since the start. The secant from $n/2$ to $n$ gives a further drop in these units at most $(1-r)(L_n+x)$, since the pressure at the shorter period with enlarged spectators is at most its initial value $p_n+L_n/n^4$. Thus $L_n+x$ grows by at most $2-r$ per step. This is the comparison in LF43, now terminating on a larger cube. Send $m$ to infinity for the terminal bound, since $r^4 A_m=n^4(p_m-p_\infty)\to0$. Use $n=S/i,m=S/(i-1)$ and multiply by $i^4$ to telescope, taking $m=\infty$ at $i=1$. This proves (1).

Write $a_i=A_{4i}$, $l_i=L_{4i}$, $r_i=i/(i+1)$ and $c_i=(2-r_i)^4-1$. For fixed $J\ge2$ and $M>J$, (3) gives
$$
 a_J+\sum_{i=J+1}^{M-1}(1-r_{i-1}^4)a_i
 \le \sum_{i=J}^{M-1} c_i l_i + 15l_M .
$$
Both $i c_i$ and $i(1-r_{i-1}^4)$ tend to four. If $b<\infty$ choose $N$ tending to infinity along its defining lower limit. In $[N e^{-\sqrt{\log N}},N]$ choose an integer $M$ with $l_M=O(\sqrt{\log N})$ by harmonic averaging there. Then $\log M/\log N\to1$. Divide by $\log N$, use $a_i\ge\inf_{k\ge J}a_k$ on the left and extend the positive sum to $N$ on the right. This gives $4\inf_{k\ge J}a_k\le b\sup_{i\ge J}i c_i$. Let $J\to\infty$. This proves the first half of (2), including when the individual losses have no uniform upper.

**Stationary laws.** By [PV109 (3a)](phase109.md), for every stationary Wilson Gibbs law $\nu$ and the ordinary torus law $P_n$,
$$
 D_{\rm KL}(\nu_C\Vert (P_n)_C)\le A_n                                \tag{4}
$$
on the whole strict interior $C$ of a half-size cube, including both endpoints of each used link. The translation of a single arbitrary mark into all half-cells on a much larger torus, followed by the Hilbert–Schmidt bound on the repeated slab in each axis, is important. It gives (4) for $\nu$ itself even without any symmetry of $\nu$ under reflections. The exterior DLR cost vanishes **at fixed** $n,\beta$ on sending that larger torus to infinity. This uses only PV109 §2.

Suppose $d<\infty$. On any sequence attaining $d$ pass to a local weak limit $\mu$ of the tori, which is stationary DLR by compactness and continuity of the conditional kernels. For bounded real continuous local $f$, translate its support into the interior and use stationarity. Then (4) gives $\nu f\le d+\log\mu e^f$. The same holds for $f=t1_E$ for any Borel event $E$ by bounded approximation in $L^1(\mu+\nu)$ by local continuous functions. In particular $\nu\ll\mu$, by taking $t\to\infty$ when $\mu(E)=0$.

If $E$ is translation invariant modulo $\mu$ and $\mu(E)>0$, $\nu=\mu(\cdot\mid E)$ is stationary DLR. Indeed translate local approximants of $1_E$ outside any finite window, preserving their errors in $L^1(\mu)$ by invariance. This gives exterior measurability modulo null sets, sufficient for the DLR identity. With this $\nu$, the same inequality for $t1_E$ gives $\mu(E)\ge e^{-d}$ on sending $t\to\infty$. Hence the invariant algebra consists modulo null sets of at most $\lfloor e^d\rfloor$ atoms, since any non-atom could be split into two positive parts. Conditioning on each atom gives an ergodic law. The density of every stationary Gibbs law against $\mu$ is invariant and therefore constant on each atom. This proves (2). With $d=\infty$ the count means no restriction.

**Weights at equality.** The fixed-coupling consequence at the end of [PV109 §3](phase109.md) already gives a phase count with its component and angular inputs. Here (4) alone also controls which phases the ordinary tori visit. Suppose $b<\infty$, write $q$ for the actual number of ergodic stationary Gibbs laws and $\nu_0$ for their uniform mixture. For every fixed continuous local $|f|\le1$ and every sequence $N$ attaining $b$,
$$
 \limsup_{N}\frac1{\log N}\sum_{i=2}^N
           \frac{|P_{4i}f-\nu_0 f|}{i}\le 2(1-1/q)(1-q e^{-b}).                 \tag{2a}
$$
In particular at $b=\log q$ the left side vanishes. Indeed on any subsequence with $a_i\to a<\infty$, every local limit of the tori gives each phase weight at least $e^{-a}$ by exactly the argument after (4). Subtract $q e^{-a}\nu_0$ from that limit. The remainder has mass $1-q e^{-a}$, and any probability on $q$ points is at total variation distance at most $1-1/q$ from uniform. Thus $|P_{4i}f-\nu_0 f|\le 2(1-1/q)(1-q e^{-a_i})+o(1)$ as $i\to\infty$, by compactness. For $a_i\to\infty$ use that each subsequential limit is still a stationary Gibbs law on that same finite list. Use the same endpoint $M$ as above. The displayed sum before (4), with $(1-r_{i-1}^4)\ge(4-o_J(1))/i$ for $i>J$, gives
$$
 \limsup_N\frac1{\log N}\sum_{i=2}^{M-1}\frac{a_i}i\le b
$$
on sending $J$ to infinity. Apply concavity of $1-qe^{-a}$ with weights proportional to $1/i$ through $M-1$. The omitted harmonic weight divided by $\log N$ tends to zero and the discrepancy there is bounded by two. This proves (2a) without a convergence assumption on the phases of the tori. The assertion concerns fixed local marks at fixed coupling. For periods too small for a given mark, extend the torus configurations periodically, which affects only finitely many summands.

## 2. The loss when the pressure approaches $\log 2$

Fix one $n$ and an upper $A_n\le D<\log2$, for example (1). Set
$$
 g(z)=\tfrac12[(1+z)\log(1+z)+(1-z)\log(1-z)],\qquad
 z=g^{-1}(D)\in[0,1),\qquad R_D=\frac{2z^2}{1-z^2}.
$$
The inverse is on $[0,1]$ with $0\log0=0$. In any stationary Wilson Gibbs law let $\Pi$ be conditional expectation on the joint invariant algebra. For **any** raw square-integrable reading $Y$ inside $C$,
$$
 \boxed{\quad\operatorname{Var}(\Pi Y)\le R_D E|Y-\Pi Y|^2 .\quad}       \tag{5}
$$
More precisely for two stationary Gibbs laws with respective means $c_i,c_j$ and variances $v_i,v_j$ of the same reading, finite under both,
$$
              |c_i-c_j|^2\le R_D(v_i+v_j).                             \tag{6}
$$
This also holds for complex vectors using squared Euclidean norm. Applying it to every linear combination gives the matrix inequality for mixed covariances.

To see this take the two restricted laws $Q_i,Q_j$, their equal mixture $Q$ and $dQ_{i,j}=(1\pm u)dQ$. The average of the two divergences in (4) is
$$
 D_{\rm KL}(Q\Vert(P_n)_C)+E_Q g(u).
$$
The binary Jensen–Shannon bound of Tomohiro Nishiyama [equations (2), (5), (29)–(30)](https://arxiv.org/pdf/2210.09571#page=5) uses half the convention for triangular discrimination of VG264 (4). Here $E_Q u^2$ is exactly Nishiyama's quantity. Directly, $g(u)=\sum_{k\ge1} u^{2k}/[2k(2k-1)]$ by integration of the series for $\operatorname{arctanh}$ and monotone convergence at the endpoints. Jensen gives $g(\sqrt{E_Q u^2})\le E_Q g(u)\le D$. Thus
$$
 \tfrac14|c_i-c_j|^2=|E_Q u(Y-E_Q Y)|^2
 \le z^2\left[\tfrac12(v_i+v_j)+\tfrac14|c_i-c_j|^2\right].
$$
This proves (6). Use any finite partition into positive invariant events, conditioning as in §1. Multiply (6) by half the product of the two event probabilities and sum over ordered pairs. This gives (5) with the projection onto that partition. Approximate $\Pi Y$ in second norm by simple functions of the invariant algebra to obtain (5). Each conditioning can have arbitrarily small probability.

Let $\delta=\log2-D\downarrow0$. With $p=(1-z)/2$, $\delta=-p\log p-(1-p)\log(1-p)\sim p\log(1/p)$, so
$$
               R_D\sim\frac{\log(1/\delta)}{2\delta}.
$$
This improves the order $\delta^{-2}$ of the direct overlap bound [PV109 (4a)](phase109.md). Its separate covering estimate (7) already gives order $\log(1/\delta)/\delta$ for the integrated single-phase approximation by taking the slack there equal to $\delta/2$ and $L=\log(4/\delta)$. Here (5) gives the explicit coefficient directly on the conditional residual and (6) controls individual pairs. The pairwise coefficient (6) is sharp given only the two divergences. On $\{1,-1\}$ use the uniform reference and probabilities $(1\pm z)/2$ of $1$, with $Y$ the sign. Both divergences equal $D$, both variances are $1-z^2$ and the squared mean difference is $4z^2$. This makes no Wilson realizability claim.

## 3. What reaches a physical limit

Use now the geometric inputs of [VG264 §§1–2](vacuum264.md), in particular its raw translation density (1) off the atom and its positive-band bound. For a gauge-invariant reading $f$ on an even $\ell$-cube with $\ell\le n/8$, translate the average $Y$ over shifts in $\{0,\ldots,\lfloor n/4\rfloor-1\}^4$ into the strict half cube. Use $n\ge16$. Then $\Pi Y=\Pi f$ and
$$
 E|Y-\Pi Y|^2\le C(\ell/n)^2\operatorname{Var} f .
$$
Indeed the squared multiplier is at most $\prod_j\min(1,C/(n|q_j|)^2)$. Integrating the bound of VG264 (1) against this product after scaling $q$ by $n$ costs $O((\ell/n)^4+(\ell/n)^2)$, by integrability of $|q|_\infty^{-2}$ at zero in four dimensions and the product tails. This use of VG264 does not require its separate heat premise. Combined with (5) and VG264's positive-band estimate this bounds the squared reflected weight of the centered $f$ on $[0,E]$ for the generator $-m\log R$ by
$$
                C\left[R_D(\ell/n)^2+(\ell E/m)^2\right]
                    \operatorname{Var} f .                             \tag{7}
$$
Here $R$ is the reflected stationary one-step contraction and $m$ the inverse spacing. The atom is identified by VG264 §2. Use (7) as a quadratic form for any common linear combination fitting the stated box.

Take stationary time, then the unselected spatial limit at each cutoff, or other stationary Gibbs laws satisfying the same geometric inputs. For local families with $\ell=O(m)$ and uniformly bounded raw second norms, a sufficient condition for a simple vacuum on their total buffered match is
$$
     m/n\to0,\qquad R_D(m/n)^2\to0 .
$$
For $\delta\to0$ the second follows for instance if $\delta/[(m/n)^2\log(n/m)]\to\infty$. Require convergence of means and fixed positive-delay translated Grams, constants and the strongly continuous reflected semigroup on the total matched space as in PV109. At each fixed positive physical delay use (7) below $E>0$ and exponential damping above $E$ with the raw second-norm upper. Pass to the matched limit, send the delay to infinity, then $E$ to zero. This kills the time-invariant projection of each centered generator and hence by density on the centered space. Merely controlling the exact cutoff atoms could miss a collapsing positive state. The $E^2$ term still permits a continuum down to zero.

## 4. Controls and decision

* As a control outside Wilson theory a constant $q$-color field has raw partitions $q$ at every size. Thus $A_n=L_n=\log q$ and (2) is exact with equal stationary weights. Replacing the strict bound $b<\log2$ by a closed one would fail already in this control. Similarly, a single level $\rho_n$ with $-n\log\rho_n\to0$ along all sizes forces $\liminf L_n\ge\log2$, since $\alpha_n\le1/Z_n(n/2)$. It need not have any visible overlap with bounded readings. An abstract list with exceptional levels only at powers of two can pass a logarithmic average. Such lists need not have compatible Wilson partitions. We infer no all-side relative contraction from (2).
* The even massless oscillator list in [SD311 §6](drift311.md), at each of these fixed aspects, has half-period heat below $1.14$ and hence purity at least $1/(1.14)^2>13/25$. It passes the displayed $K=100$ numerical condition despite having no positive physical edge. This tests the input as a scalar discriminator. No Wilson pressure comparison is assumed for this surrogate.
* A first draft of the finite secant test cleared the enlarged-period coefficient incorrectly. In the current runner it is $n$ after multiplying by the common lengths, as follows from the reciprocal-period secant. The runner checks the four secants and telescoping weights, including a scalar list satisfying (1)'s strict test with one purity below one half, the boundary count and extremal weights, the binary equality and the changed coefficient. Rounding purity means before taking a power is unsafe. A weighted arithmetic average alone can hide an arbitrarily bad log loss of small weight.
* [VI263](vac263extra.md) and [TC310](twocut310.md) compare penalties on a shared grid and need fewer test geometries. [WV256](window256.md) uses a finite window of half-period heats and treats large thermal rectangles as well. Here the input is an aggregate of ordinary purities, and the physical statement uses stationary laws. In particular (1) does not replace TC310's single-box criterion. [UD311](unique311.md) gives exponentially small total errors from a much stronger contraction test. Compare also Marek Biskup and Roman Kotecký [Theorem 2.5, Lemma 3.4 and (3.21)–(3.24)](https://arxiv.org/pdf/math-ph/0505011#page=7). Their forbidden-gap argument uses incompatible good blocks and a disseminated bad-block probability. Their DLR comparison pays boundary energy. No such event classification is used here. Main code and open PR searches for Wilson stationary DLR pressure phase entropy and Wilson Fano stationary purity returned no matches.

**Decision.** For the unselected vacuum, test (1) and (7) with a shrinking pressure margin on the same tuning. For fixed coupling one can instead try (2), retaining the full losses on exceptional sizes. For a physical gap keep the uniform contraction target of [SD311](drift311.md) separately. Neither a sufficient Wilson purity estimate nor an interacting total match or positive physical edge is established.
