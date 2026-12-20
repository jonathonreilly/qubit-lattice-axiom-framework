# TH119. Two disjoint thermal events detect the slowest direction

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working argument with same-family checks only. Use the exact Wilson SU(2) transfer and calibration of [AP118 §1](packing118.md), no empirical input. This supplies a test for the open dynamics in [LT118 (1)](late118.md). It does not prove those dynamics.

## 1. A common period and positive event comparisons

At any even period $l\ge 2$ use the full positive transfer $R$, divided by the Perron value, on spatial Haar, $K_l$ its $l$-step kernel, $Z_l=\operatorname{Tr}R^l$, $G_l=\log Z_l$. Write $r_1$ for the first eigenvalue on the complement of the top. The pin law $\eta_l(dx)=K_l(x,x)dx/Z_l$ is that of a row on one ordinary circle. On two independent such rows put
$$
 u_x=K_{l/2}(x,\cdot)/\sqrt{K_l(x,x)},\qquad
 k(x,y)=\langle u_x,u_y\rangle=\frac{K_l(x,y)}{\sqrt{K_l(x,x)K_l(y,y)}} .
$$
Thus $0<k\le1$. It is the positive square root of [PT118 §5](tensors118.md)'s pin factor. Let $K$ denote this integral operator against $\eta_l$. For gauge invariant row events write
$$
 W_j(A,F)=\langle 1_A,K^j1_F\rangle_{\eta_l},\quad
 q_j(A)=W_j(A,A)/\eta_l(A),\quad \alpha_j=\sup_A q_j(A),
$$
using only positive masses. Each product uses $j+1$ independent pins with the specified endpoint restrictions and the product of $j$ overlaps on consecutive pairs. The same intermediate pin enters both incident factors. With $B\ge Z_l$ and $H=1+\log(2B)$, let $D_j$ be the infimum of
$$
 \frac{W_j(A,F)}{\sqrt{W_j(A,A)W_j(F,F)}}
$$
over **disjoint** $A,F$ with both $q_j\ge\alpha_j/(32H)$. Set $D_j=1$ for an empty class. Then for all positive integers $j$,
$$
 \frac{Z_l^{-j}}{2H}\le\alpha_j\le Z_l^{-j},\qquad
 1-64H^2 r_1^{jl}\le D_j\le 5(1-r_1^{jl}).                    \tag{1}
$$
Every tested event has $\eta_l$ mass at least $1/(64BH^2)$. The masses here are measured under a genuine thermal law. An arbitrarily rare event under the stationary law can have substantial thermal mass.

**Proof.** The multiplication $f\mapsto\sqrt{d\eta_l/dx}\,f$ intertwines $P=Z_l K$ with $R^l$. Also $K$ has feature covariance $\int u_x\otimes u_x\,d\eta_l=R^l/Z_l$. Consequently $P^j$ has a nonnegative kernel with diagonal at most $Z_l$, either by integrating the feature through the contraction $(R^l)^{j-1}$ or by the spectral diagonal. All entries are at most $Z_l$ by Cauchy. In particular for $g\ge0$, $\|P^{j/2}g\|\le\sqrt{Z_l}\int g\,d\eta_l$.

Suppose $h$ is a nonnegative unit reading and $P^j h\ge\theta h$, $\theta\ge1/2$. Then $\|P^{j/2}h\|\ge\sqrt\theta$ and $\|h\|_\infty\le\sqrt{Z_l}/\theta$. Indeed use kernel Cauchy to get $(P^jh)(x)^2\le Z_l\langle h,P^jh\rangle$. Thus $\|h\|_\infty\le2\sqrt B$.
For $A_t=\{h>t\}$,
$$
 \int_0^\infty\sqrt{\eta_l(A_t)}\,dt
 \le1+\sqrt{\tfrac12\log(2\sqrt B)}\le\sqrt{2H}.               \tag{2}
$$
Use Cauchy above one with $\int 2t\eta_l(A_t)dt=1$. The triangle inequality for $P^{j/2}h=\int P^{j/2}1_{A_t}dt$ on the positive unit top vector gives $1\le\sqrt{2H Z_l^j\alpha_j}$. The reverse bound is immediate from the norm. The event mass assertion now follows from $Z_l^j q_j(A)\le Z_l\eta_l(A)$.

Let $\theta=r_1^{jl}\ge1/2$ and take a real second eigenvector. It changes sign by orthogonality to the strictly positive top. Normalize its two nodal parts separately to $h,g$. They are gauge invariant and satisfy $P^jh\ge\theta h$, $P^jg\ge\theta g$ by kernel positivity. The compression of $P^j$ to their span has both diagonals at least $\theta$ and norm at most one, so its cross term is at most $1-\theta$. In each layer integral discard levels with $q_j<\alpha_j/(32H)$. The integral of their norms is at most $\sqrt{2H/(32H)}=1/4$ by (2). The remaining integral of norms is therefore at least $1/\sqrt2-1/4$. Every pair of retained levels is disjoint. Its cross term is at least $D_j$ times the product of the two norms. All terms are nonnegative, so
$$
 1-\theta\ge\langle h,P^jg\rangle\ge(1/\sqrt2-1/4)^2 D_j\ge D_j/5 .
$$
For $\theta<1/2$ use $D_j\le1$. Conversely compress $P^j$ to two qualifying normalized indicators. Both diagonal entries are at least $1/(64H^2)$. If their overlap cosine is $d$, the smaller eigenvalue is at least $(1-d)/(64H^2)$ by factoring the diagonal on both sides of the correlation matrix. The variational principle bounds that eigenvalue by $r_1^{jl}$. Take the infimum. This proves (1).

## 2. Scales, waits and normalization costs

Use $l=2d$ of AP118. Taking $B=Z_l$ in (1) first shows
$$
 G_l\le-\log\alpha_1\le G_l+\log(2+2\log 2+2G_l).
$$
Thus the early hypothesis is equivalent at the indicated power accuracy to $-\log\alpha_1\le S^{\delta+o(1)}$. One may also use the full event since $Z_l^{-2}\le E k^2\le E k\le Z_l^{-1}$, by the trace $E k^2=Z_{2l}/Z_l^2$. Set $B=1/\alpha_1$ in (1) after this first step. At $jl\asymp m S^a$ a fixed positive lower on $D_j$ implies the LT118 first-level bound. At $a=0$ one may take $j=1$ with a logarithmic loss absorbed by strict exponent slack. Conversely that first-level bound implies $D_j\ge1/2$ once $jl\ge c^{-1}m S^a\log(128H^2)$. This costs only one logarithm of $S$ in the stated early range. One can instead use $j=1$ throughout with the second comparison performed directly at a later even period $M\ge l$ since $Z_M\le Z_l$. This avoids products at cost of changing the pin law to $\eta_M$ in **every** later integral.

The finite conclusion is a norm bound on the entire complement. For any centered $v$ with nonzero waited output $R^w v$, and any additional integer time $t\ge0$, (1) gives
$$
 \frac{\|R^{w+t}v\|}{\|R^w v\|}\le (1-D_j/5)^{t/(jl)} .
$$
Arbitrarily small starting overlaps are allowed. Obtaining a positive physical edge from a vanishing finite-size rate still uses the early bound and all matching and packing hypotheses of AP118 and LT118.

**Independent replications.** The following removes the square root without assuming that any normalized pin weights are known. At fixed $x,y$ let $r=k(x,y)^2$. Two length-$l$ pieces start at $x,y$. Wire the ends to opposite starting rows or to their own, with prior odds $1:t^2$ for opposite versus own, $0<t<1$. The two products of integrated weights have ratio $r$. Spatial halves and separate temporal links are retained in both choices. Normalize jointly over wiring and pieces. Let $I_t$ be the opposite indicator. Independently at equal priors count consecutive opposite votes until the first own vote, obtaining $N$. Every vote uses fresh pieces conditional on the two pins. With $t$ uniform on $(0,1)$ the nonnegative reading
$$
 Y=\frac2\pi\left(I_t+\sum_{b=1}^N(1-t^2)^{b-1}\right)
$$
has conditional mean $k$. Indeed the two means at fixed $t$ are $r/(r+t^2)$ and $r/(1+rt^2)$ by summing the geometric tail $\Pr(N\ge b)=(r/(1+r))^b$. Integrate using $t\mapsto1/t$ in the second term. There are at most three votes in expectation and $E N^2=r+2r^2\le3$, so $E Y^2\le (8/\pi^2)(\pi k/2+3r)\le4k$. In the product for $W_j$ use independent readings on each edge given the entire pin list. The second moment is at most $4^j W_j$. Relative mean square error $\epsilon^2$ therefore needs at most $\lceil4^j/(W_j\epsilon^2)\rceil$ independent lists by averaging at a known positive lower bound for $W_j$. A single list uses $j+1$ complete pin draws and at most $3j$ posterior votes in expectation. In [SC56 §§1–2](cost56.md)'s local operation model, $4\le l\le s$, $V=s^3$, $\beta\ge2$, a vote or pin costs $O(lV)\exp(81\beta V)$ in expectation. Indeed use [PT118 §7](tensors118.md)'s bisection with cost exponent $(1296/19)\beta V$ on each open piece, with its first spatial row fixed and the outgoing time links at its last row omitted. All spatial plaquettes are owned once. The product of open partition factors is common to both choices. Propose the wiring from its prior, draw the missing links independently with Haar law and accept by the $6V$ missing mixed faces of cost at most $2\beta$ each. Restart the wiring and **both** pieces on rejection. Thus the extra exponent is at most $12\beta V$. The cost counts independent Haar draws, uniforms, exact evaluations and comparisons at unit cost. This excludes the cost of deciding arbitrary row events. It makes no uniform sampling claim over event pairs. At $j=1$ a qualifying self-integral is at least $(64BH^2)^{-2}$. At general $j$ the bound is $(64H^2)^{-2}B^{-1-j}$. The single subsequent period avoids that extra power. Reusing one conditional realization across independent occurrences can alter even the mean.

## 3. Controls and decision

For a rank-two transfer on counting measure $R=vv^t+r(I-vv^t)$, $v=(\sqrt{1-p},\sqrt p)$, $0<p,r<1$, the rare state has stationary mass $p$ but thermal mass $(p+(1-p)r^l)/(1+r^l)$. As $p\to0$, $r^l\to1$, it retains half the thermal mass. Both singleton tests qualify and $D_1=(1-r^l)\sqrt{p(1-p)}/\sqrt{(1-p+pr^l)(p+(1-p)r^l)}\to0$, despite $Z_l\le2$. With physical energy $1$ and $l/m\sim C\log S$ we have $D_1\to1$ uniformly in $p$ by (1) with $B=2$. For the local scalar gases of [PR118 §6](periods118.md), the physical mass tending to zero at $1/S$ forces $D_1\to0$ and the early log heat has order at least $(S/\log S)^3$. The fixed positive mass with sufficiently large $C$ gives bounded log heat and $D_1\to1$. In each case use the same law at every pin.

**Next.** Test the lower on $D_1$ at the later period on pairs satisfying the two self-integral tests. The worst pin comparison [CR59 (1)](critic59.md) would pay even for pins outside both qualifying events. The remaining task is a lower on the cross integral relative to their two actual self-integrals, together with the early bound on $-\log\alpha_1$. No such Wilson bounds have been obtained.

## 4. Proof locations and limits of the comparison

The main code and open PR searches for Wilson thermal nodal domains returned no matching result. Compare Tsz Chiu Kwok, Lap Chi Lau, Yin Tat Lee, Shayan Oveis Gharan and Luca Trevisan, [Improved Cheeger’s Inequality](https://cs.uwaterloo.ca/~lapchi/papers/Cheeger-conf.pdf#page=8), the construction of disjointly supported functions from separated regions. Here the test uses the cosine of integrated positive features with an explicit lower cutoff on both returns. We derive (1) directly.

Read [Alpöge’s November outline](https://alpo.ge/remark.pdf), p. 1, p. 3 n. 4 and p. 4 items 8–10, 12, 14–16, with [the earlier reading](reading-alpoge.md). Multiplicity through iterated lifts, the common Bessel period and averaging across characters have separate costs and divisibility inputs. In the unofficial November mirror [descent 15–16](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IteratedThetaUnfoldingOfWeilDatumDescent.lean#L15-L16) combines double-step unfolding and rank-zero interchange. [Ascent 15–41](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/BesselPeriodAscentOfTowerRungs.lean#L15-L41) propagates nonvanishing by two using tower and rung inputs and the even top. [Period relation 82–149](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean#L82-L149) retains consecutive factors in 90–108, decay in 110–120 and the common finite sum in 132–149. Here the successive factors meet at an integrated pin with its own thermal weight. Each iteration costs $Z_l^{-1}$ even with a common period. There is no arithmetic multiplicity or divisibility gain.

Separately read the [December Alpöge–Anonymous–Claude distribution index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [Andrew Sutherland's verification page](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and selected Lean lines in [the unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). M40988 lines 12–28 defines the integrated profile. M29208 lines 18–39, 50–55 distinguishes nonnegative shares, cutoff and displaced targets. M56340 lines 311–335 multiplies the singleton inequalities only after verifying the sign. M62381 lines 21–46 uses strict exponent slack. M98999 lines 45–73, 81–109 separately prices the tail and displacement. M71675 lines 18–48 requires both approximation and prime ideal conditions. In (1) the two nodal parts permit a nonnegative layer allocation and the discarded levels are paid explicitly in (2). A signed spectral expansion alone would not allow this deletion. No archive identity check, Lean replay or arithmetic theorem is asserted.

[Finite checks](theta119.py) use a nonuniform transfer, all disjoint pairs and independent wire probabilities. They do not test an infinite-volume estimate.

## 5. Uniform finite test with almost linear cost in the heat for pin samples

Use one even period $l$ as in §1. The following also works **without** assuming $B\ge Z_l$. Fix $B\ge1$, $0<\epsilon\le1/8$, $h=\log(32 B/\epsilon)$ and take
$$
 n=\left\lceil C B\epsilon^{-2} h^3\right\rceil
$$
independent $\eta_l$ pins for a sufficiently large absolute $C$. There is a real symmetric $n$ by $n$ matrix $A$ from these pins, at most three additional jointly normalized votes in expectation per unordered pair and the cost per draw of §2, for which with probability at least $9/10$ simultaneously
$$
 \left|\lambda_i(A)-r_i^l/Z_l\right|
       \le \epsilon\max(1/Z_l,1/B) \qquad (0\le i<n).            \tag{3}
$$
Use eigenvalues in decreasing order with $r_0=1$. No moment of the eigenfunctions under the stationary law enters. The number of pairs, unlike the number of pins, is quadratic in $n$.

**Why the variance changes.** Put $r=k^2$ at fixed pins. In the first term of §2 draw $t$ with density $1/(ht)$ on $[e^{-h},1]$ and use $ht I_t$. In the second use its own independent uniform $t'$ on $[0,1]$, fresh equal-prior votes, and replace $N$ by $N\wedge b_*$ with $b_*=\lceil h/\log 2\rceil$. Stop drawing votes after this cap. Call the sum times $2/\pi$ the reading $Y_*$. It is bounded by $C_0 h$. Its conditional mean differs from $k$ by at most $2e^{-h}$ by the omitted interval and $\sum_{b>b_*}2^{-b}$. Its conditional second moment is at most $C_0 h^2 k^2$, since
$$
 E[(ht I_t)^2]=h\int_{e^{-h}}^1 t\frac{r}{r+t^2}\,dt\le h^2 r,
 \qquad E N^2\le3r .
$$
Use diagonal $1/n$ in $A$, and $Y_*/n$ on each unordered off-diagonal pair, using independent choices conditional on the common pins. The bias matrix has norm at most $2e^{-h}$ by maximum absolute row sum.

**Proof of (3).** Write $M=E(u\otimes u)$, $M_n=n^{-1}\sum_i u_i\otimes u_i$, $z=\|M\|=1/Z_l$ and $b=\max(z,1/B)$. We give the dimension accounting using Joel Tropp, [An Introduction to Matrix Concentration Inequalities, Theorem 6.1.1, (6.1.2)–(6.1.3)](https://users.cms.caltech.edu/~jtropp/books/Tro14-Introduction-Matrix-FnTML-rev.pdf#page=82). This expectation bound is a cited input. Compare Vladimir Koltchinskii and Evarist Giné, [Random Matrix Approximation of Spectra of Integral Operators](https://doi.org/10.2307/3318636), for the sampled kernel construction.

For $d=E\|M_n-M\|$ subtract an independent copy, apply Jensen, exchange the two members of each pair by independent fair signs, and use the triangle inequality. This gives $d\le2 E\|n^{-1}\sum_i\sigma_i u_i\otimes u_i\|$. Conditional on the pins this last sum lives on a space of dimension at most $n$, each summand has norm $1/n$, and the sum of expected squares is $M_n/n$ by unit length. Thus with $q=\log(2n)/n$,
$$
 d\le C_1(\sqrt{q(z+d)}+q)\le C_2(\sqrt{q z}+q)
$$
where the final bound absorbs the term in $\sqrt{qd}$ into the left side.

For the centered matrix of wire noise use the same bound conditionally on the pins. Each unordered pair contributes one independent symmetric summand of norm at most $C_3 h/n$. Its square is diagonal at both ends. The variance norm is at most $C_4 h^2\|M_n\|/n$, since
$$
 n^{-1}\sum_j k(x_i,x_j)^2=\langle u_i,M_n u_i\rangle\le\|M_n\|.
$$
After averaging, the expected noise norm is at most $C_5 h(\sqrt{q(z+d)}+q)$. The noiseless Gram divided by $n$ has the nonzero eigenvalues of $M_n$. By the two variational perturbation bounds, the expected maximum error is at most
$$
 2e^{-h}+C_6 h(\sqrt{qb}+q).
$$
Here $q\le C_7(1+\log C)\epsilon^2/(C B h^2)$. Taking $C$ large makes the expectation at most $\epsilon b/10$ since $2e^{-h}\le\epsilon b/16$. Markov proves (3). No independence of entries sharing one pin is used before conditioning.

For example, at each of the two periods in §2 take fresh matrices. At the early period require $\lambda_0(A)\ge(1-\epsilon)/B$. At the later period require $\lambda_0(A)-\lambda_1(A)\ge 6\epsilon\lambda_0(A)$ with $\epsilon\le1/16$. If the two requirements hold jointly with probability at least one half, they hold on some simultaneous success of (3). Thus $1/Z_l\ge(1-2\epsilon)/B$ at the early period and at least as large at the later one. There $b\le(1-2\epsilon)^{-1}/Z_{\rm later}$, so $1-r_1^{\rm later}\ge2\epsilon$ by (3). Conversely $Z_l\le B$ and $1-r_1^{\rm later}\ge10\epsilon$ imply both requirements with probability at least $4/5$. These are assertions about probability under the specified experiments. A favorable sampled matrix has no force as a proof of either hypothesis.

**Constants.** One may use $C=2^{18}$. Since $h\ge\log 256$, $b_*\le2h$, $0\le Y_*\le2h$ and $E Y_*^2\le(8/\pi^2)(h^2+3)k^2\le h^2 k^2$. More explicitly $d\le2\sqrt{2q(z+d)}+2q/3$, hence $d\le6\sqrt{qz}+10q$ by absorbing $d/2$. Therefore $\sqrt{z+d}\le\sqrt z+4\sqrt q$. The centered noise costs at most $\sqrt 2 h\sqrt{q(z+d)}+2h q/3$. Together the expected maximum error is at most $2e^{-h}+3h\sqrt{qb}+9hq$. Here $\log(2n)\le\log(4C)+2h+3\log h\le6h$. Dividing by $\epsilon b$ gives at most $1/16+3\sqrt{6/C}+54\epsilon/(Ch)<1/10$.

**Price of the outer draws.** Outside Wilson, on $N\ge4$ labels let $u$ be the uniform positive unit vector, $F=(I+uu^t)/2$, $\gamma=N^{-2}$. Adjoin one label and use the positive transfers
$$
 T_\xi=\begin{pmatrix} F&\gamma u\\ \gamma u^t&\xi\end{pmatrix},
 \qquad \xi\in\{1/2,1\}.
$$
Besides $N-1$ eigenvalues $1/2$, the two eigenvalues are those of the matrix with diagonal $1,\xi$ and off-diagonal $\gamma$. Hence both transfers are strictly positive entrywise and positive definite. Both Perron-normalized heats at period two have order $N$. The second level ratio tends to $1/2$ and one, respectively. Yet on the main block $T_\xi^2=F^2+\gamma^2uu^t$ after restriction, identical for both choices. The pin law conditioned on this block and all overlap readings there coincide. The extra pin has probability $O(1/N)$. Couple the experiments by drawing the same main-block labels if neither draw is extra and using identical votes whenever all labels lie there. With $n$ independent pins and arbitrary adaptive wiring votes only on sampled pairs, transcript total variation is $O(n/N)$. Thus $o(N)$ pins cannot distinguish the two cases at fixed advantage in that observation model. The statement excludes access to the underlying transfer entries, path integrands or other field data.

[Additional finite controls](theta119plus.py) test the moment bound, repeated pin accounting and both directions of the thresholds. No inference on a physical spectrum uses estimated samples here.
