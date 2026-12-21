# LP129. The sign of a common Wilson assignment

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working proof. Use the pure isotropic four-dimensional Wilson SU(2) comparison law of [WT126](cycle126.md) and [OP127](outside127.md), probability Haar, face cost $\beta(1-\operatorname{ReTr} U_p/2)$, both spatial half-weights and all temporal transports, actual Perron normalization and a separate flat center average in each gap. No empirical or framework input. Independent verification, the Wilson bound and continuum identification remain open.

## 1. One bit from many independent circles

Take the same pair density $P$ on each circle relative to the same product reference, either complete antipodal rows, the two adjoint walls, or the retained or coded records under OP127's hypotheses. All hidden links and seam variables are integrated separately for each assignment. Write $Q=Q_2(P)$, $M=M_2(P)$, $B=-\log Q$, as in WT126. At each finite size the density is positive and bounded above and away from zero. No uniformity of those bounds is required.

Draw $n\ge2$ independent true pairs $(X_i,Y_i)$ and put
$$
 A_n=E_{P^{\otimes n}}\operatorname{sgn}\det[P(X_i,Y_j)]_{i,j=1}^n,
 \qquad \operatorname{sgn}0=0.
$$
No absolute value occurs in this sampling rule. For every such $P$ and $n$,
$$
 \begin{aligned}
 A_n&=\frac1{n!}\int|\det[P(x_i,y_j)]|,\\
 1-A_n&\le 2x^2/(1-x)\qquad(x=n\sqrt Q<1),\\
 A_n^2&\le 4/y^2+4/y\qquad(y=n\sqrt M).
 \end{aligned}                                                     \tag{1}
$$
The integral uses independent reference coordinates. If $n_*$ is the first $n$ with $A_n\le1/2$, then
$$
 \frac1{\sqrt{8Q}}\le n_*\le\left\lceil\frac{32}{\sqrt M}\right\rceil,
 \qquad \log n_*=B/2+O(\log(2+B)).                                  \tag{2}
$$
Here [CY126 (2)](cycle-critic126.md) gives $Q/[3\pi\sqrt 2(6+B)]\le M\le Q$. In particular $n_*$ takes half the leading log sample size of direct pair-overlap sampling at inverse mean. Evaluating a determinant uses a quadratic number of pair weights. There is no such saving claimed in total work.

**Why a sign.** Randomly permute the second list with a uniform hidden matching $\pi$. Write $L_\pi=\prod_iP(x_i,y_{\pi(i)})$. The observed density is $\operatorname{per}[P]/n!$ and the posterior mean of the sign of $\pi$ is $b=\det[P]/\operatorname{per}[P]$. The largest correlation of the hidden sign with any observable in $[-1,1]$ is $E|b|$, attained by the determinant sign. Relabeling the second list reduces this correlation to the true diagonal expectation in (1). Thus the first identity holds including ties. The product of signs of two fresh posterior matchings has mean $Eb^2\in[A_n^2,A_n]$. Reusing one matching gives one.

For small $x$, decode by a maximum likelihood matching. Given the true diagonal, a competitor with likelihood at least as high must have a nontrivial cycle whose own likelihood ratio is at least one. Its probability is at most the square-root moment $Q_k$ for that length $k$, by integrating the cycle. With $D=\sqrt P$ entrywise, $Q_k=\operatorname{Tr}[(DD^*)^k]\le Q^{k/2}$ by the power sums of the squared singular values. There are at most $n^k$ candidate cycles. The error of the decoded sign is at most the sum over $k\ge2$, proving the second line of (1).

## 2. Dependence between transpositions sharing a circle

For $z=(x,y),z'=(x',y')$ put
$$
 h(z,z')=\min\left(1,\frac{P(x,y')P(x',y)}{P(x,y)P(x',y')}\right),
 \qquad f(z)=E_{z'\sim P}h(z,z').
$$
The ordinary mean is $E_P f=M$. The shared source obeys
$$
                              E_P f^2\le M^{3/2}.                    \tag{3}
$$
Indeed use $d\omega(t)=dt/[2\pi(1/4+t^2)]$ and $D_t=P^{1/2+it}$ entrywise. The Fourier transform of $\omega$ is $e^{-|v|/2}$, as in CY126 (1). For a ratio $r>0$, $\min(1,r)=\int r^{1/2+it}\,d\omega(t)$. Integrating the second circle first yields
$$
  \sqrt P f=\int P^{-it}(D_t D_t^*D_t)\,d\omega(t).
$$
Here $P^{-it}$ multiplies the resulting kernel pointwise. The inner product of the integrand with $D$ is $q_2(t)$, where $q_j(t)=\operatorname{Tr}[(D_tD_t^*)^j]$. Thus $\int q_2\,d\omega=M$. By the triangle inequality in Hilbert–Schmidt norm,
$$
 \|\sqrt P f\|_2\le\int q_3(t)^{1/2}\,d\omega(t)
       \le\int q_2(t)^{3/4}\,d\omega(t)\le M^{3/4}.
$$
The same frequency is retained through both compositions before averaging. Taking a supremum first would give a bound in terms of $Q$. Each kernel has squared Hilbert–Schmidt norm one before composition, so all interchanges are integrable.

Put $H=\sum_{i<j}h(Z_i,Z_j)$ on true pairs and $N=\binom n2$. Against $P^{\otimes n}$ each summand changes the two involved factors into the minimum of direct and exchanged densities. This measure is invariant under swapping the two $Y$ records. The determinant sign reverses and therefore $E[H\operatorname{sgn}\det P]=0$. As $EH=NM$, Cauchy gives $A_n^2\le\operatorname{Var}(H)/(NM)^2$. Disjoint edges are independent. A pair sharing a vertex has product mean $E_P f^2$, by conditioning on that one common pair and drawing both others independently. Hence
$$
         \operatorname{Var}(H)\le NM+6\binom n3 M^{3/2}.
$$
This proves (1) and (2). The variance estimate also gives a relative-error bound for $H/N$ when $M$ itself is desired. For $a+b=n$, revealing which second records belong to the first $a$ sources leaves two independent hidden permutations with a known shuffle sign. Extra information can only improve the best correlation, so $A_{a+b}\le A_aA_b$ with $A_1=1$. Thus the upper bound $1/2$ at the transition amplifies to $2^{-k}$ on $k$ such blocks.

## 3. Heat and a way to approach the determinant

Use [MP112](match112.md)'s dyadic inverse spacing $m$, the same coupling, $s=m^{12}$, $S=s/m$ and even $p\sim Cm\log S$ with fixed $C>0$ as in WT126. On a common subsequence,
$$
 -\log M=o(s)
 \quad\Longleftrightarrow\quad
 \exists n=n_m,\ \log n=o(s),\quad \limsup A_n<1 .                  \tag{4}
$$
This follows from (2), or directly since $1-A_n\ge c>0$ gives $B\le 2\log n+\log(4/c)$ by (1) on splitting at $x=1/2$. Thus it suffices to find a fixed probability of a negative determinant or tie under **ordinary independent true pairs**. Apply OP127 (1),(3) when needed, and WT126 (1), to obtain $g_p=\log\operatorname{Tr}P_0R^p=o(s)$. On complete rows $B=2g_p-g_{2p}\in[g_p,2g_p]$, giving equivalence to this heat price at precisely $p$. For general walls retain the earlier period allowance of WT126 (2) for the converse. Under the inputs of [TL125](lifts125.md) the one-period price gives edge $21/(11C)$ on its bounded buffered completion. The auxiliary circle carries the seams. The volume-first phase does not. Refine fixed windows jointly before late waits. No bound on the remaining rare levels follows here.

One sufficient target works with **signed** separated functions. Suppose $W=\sum_{j=1}^r a_j(x)b_j(y)$ is real integrable with $\|P-W\|_1\le1-\epsilon$ for $0<\epsilon\le1$. Multilinearity in rows and vanishing with more than $r$ rows of $W$ give, for $n>r$,
$$
 A_n\le\sum_{j=0}^r\binom nj 2^j(1-\epsilon)^{n-j}
     \le(r+1)(2n)^r e^{-\epsilon(n-r)}.                             \tag{5}
$$
Indeed take absolute values of the permutation expansion only after the rank cancellation. Each product integrates to the product of its $L^1$ norms, with $\|W\|_1\le2$. Thus $\log(r+1)+\log(1/\epsilon)=o(s)$ suffices, for instance at $n=\lceil(64(r+1)/\epsilon)^2\rceil$. This is a very weak required improvement over the zero approximation. The two terms must be paid on the same records. No norm bound on an unseen raw path replaces the marginalized comparison.

## 4. Sampling the sign without a determinant stability assumption

Use exact samples from the true joint law. Evaluate the matrix with any common positive normalizing factor omitted. Conditional on the two lists, draw independent unbiased nonnegative estimates of each entry with relative variance $\le u^2/n$, $0<u\le1$, using the same rule at every placement. Use the sign of this random determinant. The error in its **mean on true pairs** is at most $2\sqrt{e^{u^2}-1}$. Indeed each permutation product has relative variance at most $e^{u^2}-1$. Summing absolute errors bounds conditional expected absolute determinant error by $\sqrt{e^{u^2}-1}$ times the permanent, without independence between products. A wrong sign costs at most twice this absolute error divided by the permanent in hidden-sign correlation, since the true conditional bias is determinant over permanent. Relabeling gives the claimed ordinary mean bound, including exact zeros. This does not approximate each realized sign.

For raw or adjoint records of disjoint link sets one can take the reference to be independent Haar on each record, drawing omitted links and lift signs conditionally under the reference and drawing both seams independently. The same applies to independent local noisy channels using their product reference marginals and conditioning on each channel output under Haar. The Wilson weight of $6ps^3$ faces is in $[e^{-12\beta ps^3},1]$. Its conditional mean is proportional to the entry and one evaluation has relative variance at most $e^{12\beta ps^3}$. Thus $n^2\lceil n e^{12\beta ps^3}/u^2\rceil$ conditional weight evaluations suffice per determinant, besides $n$ true pairs. Each true circle by rejection from the reference takes at most $e^{12\beta ps^3}$ attempts in expectation. Exact algebra assumed. The signed output has variance at most one. For sampling error $v>0$ and failure probability $\eta>0$, $\lceil1/(v^2\eta)\rceil$ fresh batches suffice by Chebyshev. No practical Wilson sampler is inferred.

## 5. One projected circle with both true bridges

One comparison circle gives a direct sufficient test. A positive separated approximation follows at a longer period. At period $2p$ take four cyclic successive quarter rows $U,X,V,Y$, with $p$ even. Use Perron coordinates, stationary reference $\pi$ and kernels $K=P_0R^{p/2}$, $T=K^2$ by composition. All four gaps are projected. Put $Z=Z_{2p}$. Conditional on $\theta=(U,V)$ the rows $X,Y$ are independent with the same density $K(U,x)K(x,V)/T(U,V)$. Write $W_\theta$ for their conditional product density and $P'$ for their actual marginal. The information density is
$$
 L=\log\frac{W_\theta(X,Y)}{P'(X,Y)}
  =\log\frac{Z K(U,X)K(X,V)K(V,Y)K(Y,U)}{T(U,V)^2 T(X,Y)^2}.
$$
For $b,u\ge0$ one has
$$
 \begin{aligned}
 \Pr_{2p}(L\le b)\ge e^{-u}&\quad\Longrightarrow\quad g_{2p}\le b+2u,\\
 \Pr_{2p}\{L\le 4\log(2Z_p)+g_{2p}+4\log 8\}&\ge 1/(32 Z_{2p}).
 \end{aligned}                                                     \tag{6}
$$
Indeed $a=E_{2p}e^{-L/2}$ averages the affinity of $P'$ with conditional products. The square-root kernel of $P'$ is $T/\sqrt Z$, so each affinity is at most $1/\sqrt Z$. The event gives the lower $a\ge e^{-u-b/2}$. Conversely trim $K$ to $K'=K1_{K\le2Z_p}$. Its mean under $\pi^{\otimes2}$ is at least $1/2$ since $K$ has mean one and squared norm $Z_p$. The probability of retaining all four factors is $\operatorname{Tr}[(K')^4]/Z\ge 1/(16Z)$ by self-adjointness and testing on constants. Each of $T(U,V),T(X,Y)$ falls below $1/8$ with probability at most $1/(64Z)$ by its true pair density. Subtract both exceptions. This proves (6) without treating the two bridges as unconditionally independent.

To locate a possible loss in a same-period rank argument, suppose the first event in (6) has mass $\ge\lambda=e^{-u}$. Draw $d$ independent $\theta$ from their true marginal and average their product densities to form $W$. For the variance calculation alone truncate each product to $W_\theta 1_{W_\theta\le e^b P'}$. The mean of this truncation is at most $P'$ and has integral at least $\lambda$. Its empirical average has expected integrated absolute error at most $\sqrt{e^b/d}$ around its mean, by the pointwise second moment bound $e^b(P')^2$. The discarded part is nonnegative with expected integrated mass at most $1-\lambda$. Averaging the **full** products alone would thus give an error bound $2(1-\lambda)+\sqrt{e^b/d}$, too large at small $\lambda$. In particular the truncation itself need not have small rank. The direct affinity argument in (6) avoids this loss. A valid rank consequence at the next period follows below.

If $g_{2p}\le b+2u$, then at period $4p$ let $D=T^2$ and $v_z=T(z,\cdot)/\|T(z,\cdot)\|_2$. Draw $z$ with density $\|T(z,\cdot)\|_2^2/Z_{2p}$ against $\pi$. The mean of $Z_{2p}v_z\otimes v_z$ is $D$. Its empirical mean $D_d$ from $d$ independent draws has expected squared Hilbert–Schmidt error $(Z_{2p}^2-Z_{4p})/d$. For $d=\lceil 25 Z_{2p}^2/Z_{4p}\rceil$ some choice has norm error at most $\sqrt{Z_{4p}}/5$. Therefore the **entrywise** square of $D_d$ divided by $Z_{4p}$ has $L^1$ error at most $(2+1/5)/5$ from the actual antipodal density by Cauchy, and nonnegative separated rank at most $d^2$. With $b+u=o(s)$ this satisfies (5) at the doubled period. The identical construction starting at $p$ works when $g_p=o(s)$.

**Prefix reading.** Keep $U,V$ exact. Encode only $X,Y$ by [OP127 §2](outside127.md) on complete rows. Write $a_{\rm obs}$ for the affinity between the source-and-noisy-pair law and the product of its source and noisy-pair marginals. On their concatenated actual prefix write $p_i,q_i$ for the next-bit forecasts with and without $U,V$, $H=\sum_i(p_i-q_i)^2$. In particular, when reading $Y$ second, the unconditional-source forecast still uses all of $X$. Conditional on $U,V$ both middle rows require independent bridges and independent flips. For every fixed $a_0>0$ use coding accuracy high enough for
$$
 (E_{2p} e^{-(256/45)H})^{3/2}
 \le a_{\rm obs}\le
 \min\big\{(E_{2p} e^{-H/2})^{1/3},\ e^{-g_{2p}/2+m^{-a_0}}\big\},
 \qquad a_{\rm obs}\ge a .                                        \tag{7}
$$
Indeed the likelihood ratio of the two sequential laws is a product of bit ratios, conditional on $U,V$. The reference law uses the same true source marginal. [OP127 (2a)](outside127.md)'s two conditional moment estimates for that product give the first two bounds on its square-root expectation. The absolute Gram and cell comparison of [DC128 §1](decoy128.md) bounds the observed square-root kernel norm by $e^{-g_{2p}/2+m^{-a_0}}$. Conditional products are preserved and projection increases affinity. Thus $H\le u$ with probability $\ge e^{-u}$ for some $u=o(s)$ suffices for $g_{2p}=o(s)$. Conversely $g_p=o(s)$ gives the event by (6), (7) and splitting the exponential at $H=u$. This use of [OP126](outside126.md) compares a *joint pair* to both bridges given the opposite pair of sources. It retains the probability of the sources and their effect on the first prediction. Small mean disagreement between bridge predictions alone is insufficient by DC128 §2.

## 6. Falsifiers and decision

For a uniform perfect copy on $N$ symbols, $Q=M=1/N$ and $A_n=\prod_{j=0}^{n-1}(1-j/N)$ up to $n=N$, zero beyond. The true matrix has two equal rows upon a collision and is positive diagonal otherwise. This is a boundary example. Replace the half-period transfer by $(1-\delta)I+\delta\Pi$ with uniform redraw $\Pi$, taking the corresponding stochastic root for one step. The antipodal table differs from the perfect-copy law in total variation $O(\delta^2)$ for $0<\delta\le1/2$, since each diagonal is equal and the total off-diagonal mass is at most $4\delta^2$. By the hidden-sign characterization the change in $A_n$ is at most twice $n$ times that distance. With $\delta=N^{-1}$ the $n\sim\sqrt N$ transition persists. Treating the $\binom n2$ exchanges as independent is invalid in general, as the unequal three-letter control in [the runner](lifts129.py) shows.

On complete rows of an independent product of $S^3$ binary modes of fixed physical energy $E>3/C$, $g_p=S^3\log(1+e^{-pE/m})=o(1)$. Thus $Q\to1$ and $A_2=1-M\to0$ by total variation versus affinity. Adding one mode at $S^{-2}$ leaves $B$ bounded and $n_*$ bounded although the edge vanishes. In the opposite direction $\lfloor(S/\log S)^3\rfloor$ independent binary modes of energy $1/\log S$ give $B\ge g_p\gtrsim(S/\log S)^3$, hence $A_n\to1$ for **every** $\log n=o(s)$. The zero-deleted free massless gas has the same heat obstruction by [GA30](activation30.md). These comparison spectra supply no Wilson premise.

**Decision.** Try (7) first on the actual projected circle, retaining the second row's full first-row prefix when both sources are omitted. The test has no independent-decoy draws. A failure at a single $C$ need not obstruct a larger $C$. If the cost of the true joint reading at a fixed period is excessive, return to (4) on the integrated neutral walls. Seek (5) with the stated error and rank on those walls, or bound the ordinary determinant sign directly. A subexponential gain against a smooth truncated kernel needs the discarded mass on the same comparison.

## Source contacts

Daniel Cullina, Prateek Mittal and Negar Kiyavash, [Fundamental Limits of Database Alignment](https://arxiv.org/pdf/1805.03829), pp. 2–5, Theorems 1–2, Lemmas 5–7 and the transposition second moment, motivate the small-$x$ bound and the shared-edge count. Their Theorem 2 uses tensor powers of a fixed law. Here (3) uses the minimum and a common Fourier integral, and (1) tests one hidden sign for changing laws. The earlier [AL27](alpoge27.md) squared permanent and the [CY126](cycle-critic126.md) cycle integral use different normalizations. Targeted searches on main and open PRs for Wilson database alignment, hidden matching parity and assignment determinant returned no matching estimate. Literature searches on permutation parity recovery and Wilson replica alignment added no physical upper.

Levent Alpöge's [November outline](https://alpo.ge/remark.pdf), pp. 3–4, items 8–10, 12 and 14–16, separates multiplicity at square-root length, normalization and divisibility, a common Bessel period, and additional averaging with a column estimate. In the [November source mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src), Formalism/ThetaLiftIndependence/Statement.lean 10–46 defines weighted composition and the denominator product. In Development/AbelianVarietyTheory/Proofs, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 14–42 assumes the tower and three rung hypotheses. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 85–152 carries both normalization factors and checks decay at both stages. Here the common source in (3) survives two fresh placements, the overlap costs a third power sum at a common frequency, and the integrated determinant keeps the full $n!$ divisor.

Separately consult the [December Alpöge–Anonymous–Claude source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), opening tables and target list. In the [unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), M40988 12–30 defines the profile and truncated comparison. M29208 17–58 fixes nonnegative shares and a displaced argument. M56340 290–330 sums weighted singleton inequalities. M62381 21–62 keeps slack when rounding the square root. M98999 45–109 separates the tail of the sum from the shift. In (6) we charge the four-factor truncation and the two marginal exclusions separately. These are selected readings only, without archive comparison or Lean replay. No arithmetic theorem or divisibility estimate is transferred.
