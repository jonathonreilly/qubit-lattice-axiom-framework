# IP292. Independent thermal pins at the logarithmic sampling threshold

30 December 2026 UTC. Working estimates, same lineage. [Exact checks](pins292.py). No empirical assumptions.

## 1. Inverse-free heat estimate

Use the ordinary isotropic four-dimensional Wilson SU(2) transfer of [KS292 §1](slabs292.md), spatial cube of side $s\ge4$, probability Haar, both spatial half actions, integrated time links, $R=T/\|T\|$ on invariants, $Z_j=\operatorname{Tr}R^j$. Let $B\ge2$ be an even short period. Draw $r$ **independent** rows from the ordinary period-$B$ marginal $T^B(x,x)\,dx/\operatorname{Tr}T^B$. Use one matrix with all entries, diagonal included,
$$
 G_{ij}=\frac{T^B(x_i,x_j)}{r\sqrt{T^B(x_i,x_i)T^B(x_j,x_j)}},
 \qquad \widehat Z(q)=\operatorname{tr}(G/\|G\|)^q .                    \tag{1}
$$
There is no inverse Gram, true top, determinant sampling or choice of distinct indices in this read. All entries use an exact marginalized slab. Efficiency of those integrals or draws is not claimed.

For $0<\gamma<1$ put
$$
 z=Z_B,\quad a=16\sqrt{\log(2r)/r},\quad
 d=\frac2\gamma(a\sqrt z+a^2 z).
$$
On **one** event of probability at least $1-\gamma$, if $d\le1$ then for all real $q\ge 2$,
$$
 \boxed{\quad
 |\log\widehat Z(q)-\log Z_{Bq}|\le q (3z)^{1/q}d^{1-1/q}.
 \quad}                                                             \tag{2}
$$
The underlying positive empirical operator $A_r$ defined below has the nonzero spectrum of $G/\|G\|$. On this event $\|A_r-R^B\|\le d$. Thus for every integer $j\ge1$ the error in squared surviving norm on **any** unit vector after $j$ powers is at most $2jd$. Take in particular the same normalized true input $R^w v/\|R^w v\|$, $v\perp\Omega$, at any wait. This is additive. [VS292](volume292.md) instead gives relative loss even arbitrarily far below the error. A vector read in the empirical operator also needs overlaps with its columns.

### Proof

Let $v_x=R^{B/2}(\cdot,x)/\sqrt{R^B(x,x)}$ in the invariant row Hilbert space. By symmetry and gluing it is unit. The expectation $C$ of $H_x=|v_x\rangle\langle v_x|$ is $R^B/z$ in the **original** space. Write $C_r=r^{-1}\sum H_{x_i}$ and $A_r=C_r/\|C_r\|$. Its nonzero levels follow by exchanging the synthesis matrix and its adjoint. In particular $\operatorname{Tr} C_r=1$ exactly.

Here is a proof of the sampling bound, following the matrix moment argument of Joel Tropp, [Theorem 4.1, §§4.3 and 4.8](https://arxiv.org/pdf/1506.04711#page=11). For fixed Hermitian $H_i$ on a common space of dimension at most $r$, standard independent real normals $g_i$ and $X=\sum g_iH_i$, Gaussian integration by parts gives
$$
 E\operatorname{tr} X^{2p}
 =\sum_i\sum_{l=0}^{2p-2}
 E\operatorname{tr}(H_i X^l H_i X^{2p-2-l})
 \le (2p-1)\|\sum_i H_i^2\| E\operatorname{tr} X^{2p-2}.
$$
The sum is over all $i$ and $0\le l\le2p-2$. In an eigenbasis of $X$ the absolute product of the two eigenvalue powers is bounded by the weighted arithmetic mean of their powers $2p-2$. Symmetry of the squared matrix entries gives the stated trace upper. At $p=1$ use the identity directly. Iterate and take the $2p$-th root at $p=\lceil\log(2r)\rceil$. For independent signs replace each sign by its product with an independent $|g_i|/E|g_i|$ using Jensen. The expected norm of the sign sum is therefore at most $8\sqrt{\log(2r)}\|\sum_i H_i^2\|^{1/2}$, since $r^{1/(2p)}\le\sqrt e$ and $(E|g_i|)^{-1}=\sqrt{\pi/2}$.

For $U=E\|C_r-C\|$, first replace $C$ inside the norm by an independent copy of $C_r$ by Jensen. In each pair exchange the two iid draws with independent fair signs, then use the triangle inequality. This gives twice the expected signed norm divided by $r$. Conditional on the original list only its span is needed, of dimension at most $r$, and $\sum H_i^2=r C_r$. Thus
$$
 U\le a\sqrt{U+1/z}\quad\Longrightarrow\quad
 U\le a/\sqrt z+a^2.
$$
Markov and $\|A_r-R^B\|\le 2z\|C_r-C\|$ give the norm bound, including the cost of empirical top normalization. Telescope the powers for the input estimate. In decreasing order the level differences have supremum at most $d$ by min-max. Their absolute sum is at most $3z$ since $\|C_r\|\ge(1-d/2)/z$. Hence their $\ell^q$ norm is at most $(3z)^{1/q}d^{1-1/q}$. Both level lists have $\ell^q$ norm at least one. Apply the reverse triangle inequality and the Lipschitz bound for the log on $[1,\infty)$, proving (2).

## 2. An observable stopping test and its physical scale

The estimate can be certified without knowing $z$. Compute
$$
 t_r=\|G\|,\qquad t_+=2t_r+3(a/\gamma)^2,\qquad
 E_r=(a\sqrt{t_+}+a^2)/\gamma .
$$
If $3E_r\le t_r$, use (2) with $z$ replaced by $(t_r-E_r)^{-1}$ and $d$ by $2E_r/(t_r-E_r)$. Indeed on the same Markov event $t=1/z$ satisfies
$$
 t\le t_r+(a\sqrt t+a^2)/\gamma
 \le t_r+t/2+(a/\gamma)^2/2+a^2/\gamma,
$$
so $t\le t_+$ and then $|t_r-t|\le E_r$. For successive prefixes $r=2^j$, $j\ge1$, of a single iid sequence, spend $\gamma/[j(j+1)]$ in place of $\gamma$ at each stage. The union bound allows stopping at any passing stage with the resulting error bound.

Suppose $\log Z_B\le h\to\infty$, $q=M/B\to\infty$ and $\log q=o(h)$. At any fixed $\epsilon>0$ use $r=\lceil\exp((1+\epsilon)h)\rceil$ and $\gamma=e^{-\epsilon h/8}$. Then $d\le e^{-3\epsilon h/8+o(h)}$. The right side of (2) is at most $e^{-\epsilon h/4}$ eventually. Rounding $r$ up to a power of two and spending the above summable fractions gives the same eventual conclusion for the observable bound: $t_r/t\to1$ and $E_r/t\le e^{-3\epsilon h/8+o(h)}$ on the event. Thus a single list gives exponentially small **relative** heat error even for large heat. For any fixed finite number of such periods the same pins and certificate work when the short period is shared.

For the ordinary Wilson test, use [VS292 §3](volume292.md) with the argued [SH170i §4](heat170i.md) even-cube upper and [UV235 §1](outside235.md) running. Take $M$ even, $M/m\to A_0>0$, $s\ge2M$ even, $B$ even asymptotic to $M/\log m$. One can take
$$
 h=C s^3\log(1+\beta)B^{-p},\qquad p>0.215
$$
with the SH exponent and a sufficiently large absolute constant. This gives $\log r=O(s^3 m^{-p}(\log m)^p\log\log m)$, uniformly sublinear in lattice volume. Only slabs of physical thickness tending to zero enter (1). For the vector comparison use $j=\lfloor M/B\rfloor$, giving the same limiting physical interval and vanishing additive error. No coupling-dependent claim of a feasible computation follows. This concerns a normalized empirical operator, distinct from the short unequal arcs and distinct-index average of [CG284](clip284.md) and the one-face proposal of [NG270](grid270.md).

## 3. Failure below the threshold

This logarithmic coefficient is sharp **in general for (1)**, even on positive reversible transfers. Take integer $H\to\infty$, $N=H^3$, the uniform projection $\Pi$ on $N$ points and
$$
 R=\Pi+\alpha(I-\Pi),\qquad \alpha^B=(H-1)/(N-1).
$$
Then $Z_B=H$ and $Z_{Bq}=1+(N-1)(\alpha^B)^q\to1$ for $q\to\infty$. Take $\log q=o(\log H)$ and $2\le r\le H^{1-\epsilon}$. The pins are uniform and all distinct except with probability at most $r(r-1)/(2N)$. On distinct pins the matrix $rG$ has ones on its diagonal and the same off-diagonal value $c=(1-\alpha^B)/H$. Hence
$$
 \widehat Z(q)=1+(r-1)\left(\frac{1-c}{1+(r-1)c}\right)^q
             =1+(r-1)(1-o(1)).
$$
At the opposite extreme, repeating one pin $r$ times gives heat exactly one even with a second near-unit level. This latter error can hide an actual collapsing sign. Additivity of log heat for independent tensor factors does not hold for repeated observations of the same row.

The coefficient one concerns logarithmic width at a fixed fractional separation. At $r\asymp H$ the outcome depends also on $q$. There is a matching operator obstruction even above this width. For $d_0$ distinct rows let $Q$ project onto the span of the sampled columns. Each unit column has vacuum overlap $1/\sqrt H$ and the Gram of distinct columns is $(1-c)I+c{\bf1}{\bf1}^*$. Inverting on the constant vector gives
$$
 \|Q\Omega\|^2=\frac{d_0}{d_0+(N-d_0)\alpha^B},\qquad
 \|A_r-R^B\|\ge\|(I-Q)\Omega\|.
$$
For $r=\lceil H^{1+\epsilon}\rceil$, $0<\epsilon<2$, this lower is at least $(1-o(1))H^{-\epsilon/2}$ deterministically, since $d_0\le r$. In the opposite direction the proof of (2) allows any fixed exponent below $\epsilon/2$ in the upper on the operator error with probability tending to one, by using $\gamma=1/\log H$, $h=\log H$.

Relative loss can fail for the empirical matrix. For odd $r\ge3$ take a fair refresh bit with short-period eigenratio $1-r^{-3}$. The two empirical label frequencies differ by at least $1/r$. On their two normalized indicator vectors the empirical Gram has these frequencies on the diagonal, possibly one zero, and trace one. The smaller to larger eigenvalue ratio is at most $(1-1/r)/(1+1/r)$ by testing the diagonals. Its loss compared with $r^{-3}$ diverges. Yet with probability tending to one the frequencies tend to $1/2$ and the cross-label column inner product $(1-(1-r^{-3}))/(1+(1-r^{-3}))$ tends to zero. Thus both short-period levels converge to the corresponding true ones in absolute error.

On the [LC291 §5](labels291.md) massless sign control the two slowest distinct signs retain a nearly unchanged product at fixed physical time as physical side diverges. The massless Bose control fails [GA30.5](activation30.md#limits-and-discrimination). For either trace-class example the population identity in §1 still applies whenever the short columns and diagonal exist. A two-level ratio $e^{-1/m^2}$ gives $Z_M\to2$, whereas $e^{-\mu/m}$ gives $Z_M\to1+e^{-\mu A_0}<10/9$ if $\mu A_0>\log 9$. Any positive stationary weights, including vanishingly small ones, work for the reversible refresh chain. This illustrates the force of the *thermal* sampling law and does not identify any of these controls with Wilson theory.

## 4. A common profile on the whole spectrum

Use the [December profile](reading-alpoge.md) with its actual quartic integrand, distinct from the original theta lifts. Set
$$
 \Phi(t)=\int_0^1\int_0^1 (1-uvt)_+^3\,du\,dv,\qquad
 F_q(x)=x^q\Phi(q(1-x)),\quad 0\le x\le1 .
$$
Integrate first in $u$ to obtain the quartic numerator and then split at $vt=1$. This gives
$$
 \Phi(t)=
 \begin{cases}
 1-3t/4+t^2/3-t^3/16,&0\le t\le1,\\
 (25/12+\log t)/(4t),&t\ge1 .
 \end{cases}
$$
On $[0,1]$ the polynomial dominates $1-t+t^2/2$ since $1/4-1/6-1/16>0$. Above one, $te^{-t}\le e^{-1}<25/48$. Thus $\Phi(t)\ge e^{-t}$ and
$$
 Z_{2Bq}\ \le\ \operatorname{Tr}F_q(R^B)\ \le\ Z_{Bq}.               \tag{3}
$$
Also $0\le-\Phi'/\Phi\le 3/2$ by the integral and $\Phi(1)=25/48$ up to one, and by direct differentiation thereafter. Thus $F_q(x)^{1/q}=x\Phi(q(1-x))^{1/q}$ is $5/2$-Lipschitz. Apply §1 to this one transformed list. The same event gives (2) with factor $5/2$ for the log error between the middle trace and $\operatorname{tr}F_q(G/\|G\|)$. At $s=4M$, $Bq=M$, a strict upper below $10/9$ with slack for the latter on a set of draws of probability exceeding the failure budget would give [OR263 (1)](orbit263.md) with period $2M$. The near-unit sign still fails the compact test. A massless violation of a growing-box log heat upper at the doubled time also survives the lower comparison. The test at $M$ in (2) is also available without the profile.

For $k$ independent physical replicas the product of these individual traces raises the one-copy result to its $k$-th power. Reusing the same matrix for this power is allowed **on the simultaneous event**, with log error multiplied by $k$, not divided by $\sqrt k$. At $k\le e^{\epsilon h/8}$ the resulting log error still vanishes under §2. Using unrelated iid lists and requiring every list to pass instead costs the sum of the failure budgets. Applying $\Phi$ once to the product operator is a different statistic. For example at two identical levels $x=1-1/q$ the separate profile weight is $(25/48)^2$ whereas the joint one tends to $\Phi(2)$. This distinguishes replication of sampled data, of a common spectral test and of actual dynamics.

## 5. Source steps and strategy

Continued [the OpenAI reading](reading-openai.md) at the original sources. [Euclidean geometry, introduction](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L48-L118) separates copying one index along a segment from installing independent wires. In (1) a repeated pin contributes again to the *same* rank-one direction. [Arithmetic geometry, rank under two errors](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L530) finds one identity block with small Frobenius error, bounds the dimension of its surviving image, and uses a divisible minor against a singular-value bound. A typical block alone could miss a rare mode here. The replacement in §1 controls **all** ordered levels in operator norm on one event and pays for the rest through trace one. Divisibility of Wilson coefficients is unavailable.

[Adelic comparison, theorem and local gap](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L490) charges expected local losses against one height using the product inequality over a number field. [Simultaneous comparison, midpoint and first-order loss](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L925-L1058) uses the two exterior-degree changes to halve the off-diagonal coefficient. It then compares scales on a common scale-one law for an integral tensor, before monotone convergence. [Dedekind application, facet and common sector](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6060-L6215) takes a minimizing clause after lowering and the maximizing facet before, then tests one sector chosen near the characteristic-zero optimum across all places. The proof of (2) keeps the list fixed before any choice of power, profile or input. In [LP292 (4)–(5)](paths292.md) every coefficient is tested at a common density and the price of the omitted orders is charged before mixing. The arithmetic inputs are absent in both comparisons.

Separately Levent Alpöge's [original outline](https://alpo.ge/remark.pdf#page=4), pp. 1 and 4 items 8–10, 12, 14–16, takes square-root depth for multiplicity through iterated theta lifts, pays for norms and level, and uses a common Bessel period by seesaw for further averaging across characters. The replication estimate above accounts for the cost with no automorphic lift. Independent pins and an independent physical tensor factor are different operations.

Continued [the Alpöge reading](reading-alpoge.md) with the December Alpöge–Anonymous–Claude [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). On the unofficial Deicyde mirror, [M40988](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L1-L55) defines the integrated quartic used in §4. [M29208](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L1-L81) distinguishes tests over arbitrary finite sets of primes from the truncated displaced test and defines the Frobenius shares. [M62381](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L1-L100) chooses the ceiling of the square root under imported hypotheses with $0<\delta<1/2$, absorbing the displacement between $4/m$ and $6/m$. [M98999](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L82-L157) uses the unit bound on shares, separately controlling displacement and discarded tail. In (2) top normalization and the uncounted spectrum likewise require separate bounds. No comparison of mirror with tarballs or Lean replay. No number-theory assertion is an input to (1)–(3).

**Decision.** The largest remaining obstacle is a bound on the relative weight of the nonleading eigenvalues of the normalized list at the physical power. The sampling estimate removes a determinant tilt and a matrix inverse for this purpose, but a single rare slow sign can pass every approximation estimate. For $s=2M$ try to prove a strict bound below $10/9$ on (1) at $q=M/B$ on a set of probability greater than the certificate failure budget. A proof must use spatial dynamics beyond the unit column law. Keep [VS292](volume292.md) for arbitrarily small relative losses and [CR292](critic292.md) for the separate matching and vacuum question. Physical contraction, a total interacting match and a simple physical vacuum remain open.

## 6. The same independent columns for every relative loss

Return to the physically shorter $B$ of order $m^{4/5}$ from [VS292 §3](volume292.md), not the longer $M/\log m$ in §2. We can remove determinant sampling for the **relative** loss statement too, retaining a generalized eigenproblem. Assume
$$
 \log Z_B\le h\le n=3s^3,\qquad h/B\to\infty,\qquad
 0<\epsilon\le1\text{ fixed},\qquad c=\epsilon/4 .
$$
Use the independent short rows of §1 with $r=\lceil e^{(1+\epsilon)h}\rceil$. Put
$$
 b=\lceil80\beta n B/(ch)\rceil,\qquad a_*=B/2+b.
$$
Build the normalized [VS292 §1](volume292.md) matrix from the pinned kernels of periods $2a_*,2a_*+1$, restricting to Gram support as in KS292. With probability at least $1-e^{-\epsilon h/8}$ eventually it has the following **simultaneous** errors:
$$
 \begin{array}{ll}
 \text{relative error in every ordered excited loss and every same-input loss}
 &\le e^{-ch/(8B)}\quad(k\ge1),\\
 \text{absolute error in ordinary heat}
 &\le e^{-h}\quad(k\ge(1+12/c)B).
 \end{array}                                                       \tag{4}
$$
The same-input test uses the ambient compressed operator on true centered vectors as in KS292. It includes arbitrarily long waits. In particular $h=n m^{-0.17}$ and even $B\sim m^{4/5}$ satisfy the assumptions on the even cubes of VS292 given SH170i. The new slab widths remain $O_\epsilon(m^{0.97}\log m)=o(m)$. This uses the short heat at $B$ itself and replaces the factor $16$ in the log number of VS292 pins by $1+\epsilon$ on that choice of $h$. It gives a high-probability simultaneous result without assuming an efficient independent sampler or deterministic certification of each realized span.

Indeed the event of §1 gives $\|A_r-R^B\|\le e^{-ch}$. Let $Q$ project onto the span of the sampled columns $v_x$, $G_0=1_{[e^{-ch/2},1]}(R^B)$ and $H_0=1_{[e^{-ch/4},1]}(R^B)$. Since $(I-Q)A_r=0$, inversion on $G_0$ yields $\|(I-Q)G_0\|\le e^{-ch/2}$. Now use the construction of [KS292 (4)](slabs292.md) on these thresholds. If $\Pi$ projects onto $R^b\operatorname{ran} Q$, then
$$
 \|(I-\Pi)H_0\|\le 2e^{-chb/(4B)}=\zeta\le 2e^{-20\beta n},
 \qquad \|R(I-H_0)\|\le\eta=e^{-ch/(4B)}.
$$
The columns of this span are precisely the pinned columns at $a_*$ up to positive scalars. With $g_*=e^{-\beta n}$, KS292 §§3–4 bound the relative errors by $12\zeta/g_*^2+12\eta/(1-\eta^2)$ or $3\eta/(1-\eta)$, giving (4) eventually. There are at most $e^{(1+c/4)h}$ levels in $H_0$, costing at most $8 e^{(1+c/4)h}\zeta/g_*$ in heat. At the first integer $k\ge(1+12/c)B$ the true omitted tail costs $\eta^{k-B}e^h\le e^{-2h}$ and the normalized compressed tail costs at most $(1-2\zeta)^{-k}e^{-2h}\le2e^{-2h}$ by min-max. Both tails subsequently decrease. This proves (4).

**Decision.** Prefer the shorter independent pin construction when testing a vanishingly small loss. Keep the inverse-free read for a strict heat test. No sampling or projection bound here controls the remaining near-unit spectrum.
