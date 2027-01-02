# Repo search

**CITED.** At `06be00be7` I searched Markdown and TeX on `origin/main` (`8b11ae2bb`), `pr/10114` (`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`) and `pr/10141` (`c73ad7b17`). The terms were `gap-strong-planar`, `gap-strong-bigblock`, `gap-strong-edge-neon`, `CA-FAIL`, `0.50212` and `planar block criterion/coupling`. That full pass gave no hit. A second pass used Dobrushin–Shlosman, OL-DS, cavity, nonbacktracking and nested block estimates. A third used per-input pins, axial rows, plaquette sub-blocks and checkerboard decimation.

| Relevant source | What it supplies |
|---|---|
| Main, `research/mass-gap/library/gap-ds-gauge.md`, Theorem W and line 212 | The sum of directional Hamming influences below the link count gives uniqueness and exponential decay. This file leaves its Wilson test beyond one link open. |
| Main, `.claude/science/physics-loops/su2-gauge-aligned-response-20261108/sources/connected-response-literature-scan-20261109.md`, lines 169–204 | The finite-state implication needs uniform shell tests. It gives no chord response at this coupling. |
| PR 10133, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CW_CROSSOVER_ATTACK.md`, lines 101–111 | OL-DS leaves the continuous-spin comparison open. The one-site case uses the classical theorem. |
| November 8 [prior digest](prior/repo-search-2026-11-08.md) | The recovered soft-route transfer and covariance results use other hypotheses. No assigned row in [the registry](open-registry.md) matched the planar construction below. The target-specific prior file was absent. The digest locates the soft Hessian walk in RTARGET lines 716–725. It controls a different operator. |

## Prior work used in the proof

**CITED.** The earlier rows supply the following estimates.

- [Row 1843](gap-strong-edge-astra62.md) reaches $88/201$ on a two-row strip. Sections 4–5 give the untwisted period fold and spectral argument.
- [Row 1854](gap-strong-bigblock-astra62.md) and [check 1865](gap-strong-bigblock-astra62-check-opus.md) give $b_*=0.502124603354\ldots$ for two planar periods at least $2^{72}+2$. The same nested singleton comparison fails at $0.502124603356$ on those squares. Its hand reverse test shows failure by $0.52$. Its integer data have a [kernel receipt](../lean/strongedge/RECEIPT-BigBlockEdge.md).
- [Neon, row 1840](gap-strong-edge-neon.md), Lemma 2L-J, couples a plaquette pair jointly. [Opus, check 1871](gap-strong-edge-neon-check-opus.md), rebuilt the finite certificate through $219/500$ on all periods at least ten. The $8\times8$ comparison stops near $0.4397$ in the supplied brief. The local estimates allow fixed centre signs. The seed uses the untwisted transfer.
- [Row 1867](gap-band-mid-fable.md) and [the band ledger](gap-band-ledger-opus.md) distinguish the fixed-coupling seed from transport on the release trajectory. [CA-FAIL](gap-bridge-exercise-opus.md), row 1072, uses the three-dimensional O(4) model on pinned temporal links. Its stated obstruction is to mixing uniform over every finite volume and boundary, given the Fröhlich–Simon–Spencer bound above $4G_3$. The value near $0.94$ is a physical estimate.
- Sussman and Alpoge, with Claude and Codex, define $a_p=1-\frac12\operatorname{Re}\operatorname{tr} U_p$ and the Wilson law at `YM4_sketch_500.tex` lines 248–268 and 6844–6850. GL8 identifies the torus trace. GL10 bounds an insertion of norm at most one (2313–2345, 2371–2381). CA-II, `theorem_0_complete_account_raw_II.tex` lines 104098–104110, concerns conditional island removal. The [index](sa-index/README.md), chunks 01, 02, 06 and [obligations](sa-index/obligations.md) have no entry for the paired axial comparison. We use the bare conditional law. The supplied source revision is `31a47c543775`.

### Searches for the coupling method

- A five-ref search for axial dimers, paired axial links, chain messages and plaquette pair walk sums found doubled paths in the soft-route alignment notes and finite dimer models. The doubled paths cancel for a displayed diagonal field. They do not bound the conditional Wilson measure here. A checkerboard hit, main's `docs/D2_CHECKERBOARD_DECIMATION_STEP1_CLOSED_FORM_STEP2_RANGE_GROWTH_BOUNDED_THEOREM_NOTE_2026-06-12.md`, evaluates a two-dimensional Gaussian precision matrix.
- A five-ref search for self-avoiding Wilson couplings, site deletion, loop-erased susceptibility and cavity stars found `docs/RECORD_ACTIVATION_CRITICALITY_AND_CONDITIONED_PLANAR_MODELS_BOUNDED_THEOREM_NOTE_2026-10-08.md` line 82 on each ref. It counts at most $6\,5^{n-1}$ open simple paths for a percolation lower bound. Row 1867, item F12, discusses Weitz partition-function ratios on hereditary subcomplexes. Section 4.1 uses site deletion inside the conditional Wilson row and prices its marginal by a one-site diagonal resolvent. A follow-up on the same five refs for a Wilson wheel graph, pinned-wheel susceptibility, a first-return conditional star and simple-path marginal susceptibility gave no hit. Searches for a Stieltjes Bessel factor, the $1/768$ curvature constant, a quadratic leaf price, and a simple-path square ceiling at $0.56$ likewise gave no matching statement on those refs. [Row 1858](gap-strong-typical-fable.md), Lemma FLOOR, bounds an individual chord price below by $x(1-|F|^2/24)$. Its $0.5$ to $0.55$ strip value is a guess about typical exteriors. The short-path lower sum below concerns a different, explicitly priced square comparison.
- The five-ref search for a bounded transverse section, a short-period minorization and a one-long-side transfer gap gave no match. In this lane, [Lemma STRIP](gap-checkerboard-singlet-astra.md), lines 308–344, uses column minorization for a bounded-width O(4) magnet. [Check 1086](gap-checkerboard-singlet-check-opus.md) confirms it. Section 6 uses its coupling for Wilson slices. The finite-box transfer minorization is also on file in [Lemma A3](gap-transfer.md). The five-ref search for pinning every parent rung or using a transverse comb gauge matched only the unrelated taste-staircase beta-function note, lines 88 and 389. Releasing the corresponding axial bonds introduces three-spin row terms. The five-ref search for a taboo resolvent, killed Green matrix, or first-hit Schur complement found no match. The argument below derives its finite deletion bound directly.

- The five-ref search for nonbacktracking walks with four-cycle subtraction, first repeats, and parity-split pins found the H8 combinatorial review at `docs/work_history/repo/review_feedback/pr8047-eighth-diagonal-evidence/originals/native-eighth-global-reduction-cold-review/pr8047-originals-native-eighth-global-reduction-cold-review-REVIEW.md`, line 7, on all five refs. It identifies every nonsimple four-edge walk without an immediate reversal as a four-cycle and counts eight rooted orientations per cycle. Section 7.4.1 uses this count. It also prices the first repeat after a prefix, the six-edge rectangles and all suffixes in a pinned Wilson cylinder. A five-ref search for Bessel curvature in a staple Taylor remainder, secant bounds and integrated-leaf curvature gave no match.

## 1. Statement

**PROVED by hand, from the cited inputs.** The bare 4D Wilson interval includes $0\le s\le52021/100000=0.52021$. Section 7.4.2 proves this edge on an open square of $N=2^{31}$ vertices per side. The same witness gives $0.52$ at $N=2^{24}$. Section 7.4 supplies a shorter proof through $0.51718$ at that size. Section 4.2 gives the scalar proof through $0.513$. Two torus periods must be at least $N+2$, the others at least six. The local criterion holds for every fixed assignment of centre signs. Section 6 covers every rectangular torus with periods at least six by changing the block when the square cannot fit. The transfer, seed and neutral purity conclusions use the untwisted Wilson law.

The saved plan was to check the prior work, change the pin or the coupling, price the new test, then state its scope. Axial pairs and longer axial intervals can absorb returns along one line. The proof below instead integrates alternating normal links in an entire active row. It absorbs returns in both axial directions and both perpendicular normal directions at once. A second update samples the changed spin first and deletes it before the next field change. This improves the bound near the root pin. The series inputs are those of Neon. The nested square, the changing gauge pin, and the normalization by link direction are those of row 1854. This is research text for row 1889. It grants no status.

## 2. The price of a field change

**CITED.** Identify the group with the unit sphere in four real dimensions. Use the Euclidean chord. Write $z(r)=\int_{S^3}e^{r u_1}\,d\sigma(u)$, $\psi=\log z$, and $a(r)=\psi'(r)/r$, with $a(0)=1/4$. In the law $\mu_F(du)\propto e^{F\cdot u}d\sigma(u)$, a chord-1-Lipschitz test $\phi$ and a unit vector $v$ satisfy
\[
 |\operatorname{Cov}(\phi,v\cdot u)|\le a(|F|),\qquad
 \operatorname{Var}(v\cdot u)\le a(|F|),\qquad
 \operatorname{Var}(\phi)\le 1/3 .
\]
The first two bounds are [Theorem V](gap-vmf-lip.md), lines 59–78. The last is [Lemma V-Var](gap-strong-edge-neon.md), checked in row 1871. Integrating along a straight field segment bounds the chord transport even for a finite change.

**PROVED.** Set $M(r)=-a'(r)/r$. For all $r\ge0$,
\[
 0\le M(r)\le {1\over48+6r^2},\qquad
 a(r)\le {1\over4}-{r^2\over96+6r^2}.                                      \tag{1}
\]
For the first bound use the positive Bessel series of Lemma B. With $u=r^2/4$, the denominator coefficients of $M$ are proportional to $d_j=(2j+2)!/[j!(j+1)!^2(j+2)!]$. Its numerator coefficients are $R_jd_j$, where $R_j=(2j+3)/[2(j+2)(j+3)^2(j+4)]$. At zero $48R_0=1$. For $j\ge1$, coefficient comparison for $(48+6r^2)M\le1$ requires $R_j+j/[8(j+2)(j+3)]\le1/48$. On clearing denominators the difference has numerator $j(j-1)(j^2+7j+18)$. For the second bound use $I_1/I_2=4/r+I_3/I_2$, $I_3/I_2=r/(6+rI_4/I_3)$, and $I_4/I_3\le r/8$. Sussman and Alpoge give the positive series and ratio bound at outline lines 2209–2239, GL3–GL4.

Fix $0\le s\le b$. A leaf $v$ coupled to a centre $u$ contributes $s\,v\cdot Ou$ to the log density, with $O$ orthogonal. Its other field $H$ has norm $r\le5s$. Integrate $v$. With $c$ a unit projection of $u$ the log factor is $g(c)=\psi(\sqrt{r^2+s^2+2rsc})$. Constant factors cause no difficulty when $rs=0$. Its second derivative is $-(rs)^2 M(\sqrt{r^2+s^2+2rsc})$. Subtract the tangent at zero. The residual lies in $[-D c^2,0]$, with
\[
 D\ \ge\ {25b^4\over96+192b^2}.                                             \tag{2}
\]
Indeed $r^2/[48+6(r-b)_+^2]$ increases for $0\le r\le5b$ if $4b^2<8$. The removed linear field has length $rs\,a(\sqrt{r^2+s^2})\le s$, since $a$ decreases and $r a(r)\le1$.

Here is the bound for several leaves. Allow $n$ residuals in $[-D c_j^2,0]$ and another residual of oscillation at most $E$. Set $T=nD+E\le1/16$ and
\[
 A(n,D,E)={1+(7/90)T\over 1-nD/4-E}.                                      \tag{3}
\]
**PROVED.** Four times the susceptibility of a linear field is at most $A(n,D,E)$. Susceptibility means the supremum of the absolute covariance against a unit projection and a chord-1-Lipschitz test. To prove this, absorb the linear terms into a field of length $k$. Normalize the weight $w$ so $e^{-T}\le w\le1$. Its mean $Z$ under $\mu_F$ satisfies
\[
 Z\ge1-E-nD\min(1,1/4+k^2/16).
\]
In fact $\mathbb E c_j^2\le a(k)+(k/4)^2$ and $e^{-u}\ge1-u$. For every real test the variational formula for variance gives $e^{-T}\operatorname{Var}_\mu/Z\le\operatorname{Var}_{w\mu/Z}\le\operatorname{Var}_\mu/Z$. Polarize around the midpoint of this interval of quadratic forms. With $\delta=(1-e^{-T})/2$, the absolute covariance is at most
\[
 [(1-\delta)a(k)+\delta\sqrt{a(k)/3}]/Z .
\]
This uses Cauchy–Schwarz for a symmetric form bounded above and below by the reference variance form. At $k=0$ the numerator is at most $[1+(7/90)T]/4$, since $(2/\sqrt3-1)/2<7/90$. For $k\le2$, (1) subtracts at least $(31/32)k^2/120$ from this numerator. The extra denominator loss costs at most $(27/100)nDk^2/16$, because $A/4<27/100$. The difference is greater than $7k^2/1000$. Dividing by a positive denominator at most one preserves this saving. For $k\ge2$ use $a(k)\le13/60$, $\delta\le1/32$, $\sqrt{a/3}<3/10$, and $Z\ge15/16$. The quotient is below $0.242$. This proves (3). It also gives the stronger bound $0.99 A(n,D,E)$ for four times the susceptibility when $k\ge3/4$. Indeed the saving for $k\le2$ exceeds $0.007(3/4)^2>0.0027$ before multiplication by four.

**PROVED.** In a star, let $m$ be the number of free leaves. Write $x=b/4$, $A_m=A(m,D,0)$. A single staple change of chord $r_0$ costs at most $x A_m r_0$ at the centre when it changes the centre field. When it changes one leaf field the cost at the centre is at most $x^2 C_m r_0$, where
\[
 \begin{split}
 n&=m-1,\quad E_n\ \ge\ {b^2 nD\over4(1-nD)},\qquad
 D_s\ \ge\ {b^2(b+3/4)^2\over96},\\
 C_m&= A_n A(1,D_s,E_n).
 \end{split}                                                                 \tag{4}
\]
Use these bounds when $D+E_n\le1/16$ and $A(1,D,E_n)\le100/99$.

For (4), integrate the other $n$ leaves first. Denote the resulting linear field at the centre by $F$. Its length is at most $(6-m)s+ns=5s$. The remaining centre perturbation has oscillation at most $nD$. Now sample the changed leaf first. Its message from the centre has one ordinary tangent residual and an extra log oscillation at most $E_n$. Indeed for any field $X$ the Hessian of its log integral is the covariance matrix of the spin. The previous variance comparison bounds the operator norm of its change under the perturbation by $(e^{nD}-1)/4$. Taylor's formula from $F$ to $F+sOv$ removes a constant and a linear field, and bounds the two-sided error by $s^2(e^{nD}-1)/8$. Use $e^u-1\le u/(1-u)$. If $|F|\le b+3/4$, (1) gives $D_s$ for the ordinary tangent residual at the leaf. If $|F|>b+3/4$, use $D$ there. Given the leaf, the centre then has field length at least $3/4$. The factor $0.99$ in (3) pays for the leaf factor $A(1,D,E_n)\le100/99$. Coupling the leaf and then the centre multiplies the two chord bounds. The proof encloses all special functions used here. No Bessel, logarithm or exponential needs a floating-point value.

### 2.1. A sharper price through a leaf

**PROVED.** For an endpoint $b\in[0.5116,0.53]$ the following caps can replace $C_m$ in (4), in the price $(b/4)^2 C_m$. They hold for every physical $s\le b$.

| Range of $b$ | $m=2$ | $m=3$ | $m=4$ |
|---|---:|---:|---:|
| $b\le0.513$ | 1.001 | 1.006 | 1.010 |
| $b\le0.53$ | 1.003 | 1.008 | 1.012 |

First, $f(u)=a(\sqrt u)$ has $0\le f''(u)\le1/768$. The Bessel recurrence of (1) gives its continued fraction with denominators $4,6,8,\ldots$ and numerators $u$. For a finite truncation put $d_j=4+2j$ and give a real symmetric tridiagonal matrix $J$ the off-diagonal entries $1/\sqrt{d_jd_{j+1}}$ and zero diagonal. Schur elimination identifies the truncation with one quarter of the $00$ entry of $(I+i\sqrt u J)^{-1}$. Reflection of alternate coordinates pairs its eigenvalues with their negatives. Thus this entry is a positive average of $1/(1+u\lambda^2)$. The second derivative is positive and largest at zero. Its value after multiplication by $1/4$ is $1/768$, by the two four-step returns on the half-line, for every truncation with three or more vertices. The eigenvalues have a common finite bound by the row sums. A weak limit of their probability measures gives the same representation for $f$. Indeed the positive Bessel tail at depth $j$ is at most $1/d_j$, and an error passed through level $j$ is multiplied by at most $u/d_j^2$. This proves convergence on every bounded interval.

Write $r=|H|$ for the other field at the marked leaf, $e=H/r$ when $r>0$, and absorb the edge rotation into $u$. With $c=e\cdot u$, $k_0^2=r^2+s^2$, differentiating the integrated leaf in a unit field direction $v$ gives the scalar function
\[
   (r\,e\cdot v+s\,v\cdot u)\,a\bigl(\sqrt{k_0^2+2rsc}\bigr).
\]
The derivative bound just proved expands the last factor as $a(k_0)-rsM(k_0)c+\epsilon$, with $0\le\epsilon\le r^2s^2c^2/384$. The linear part of the scalar function has coefficient matrix $s[a(k_0)I-r^2M(k_0)ee^T]$. Its norm is at most $s a(k_0)$ because $a(k_0)-k_0^2M(k_0)$ is a variance. The explicit quadratic term is $-rs^2 M(k_0)(e\cdot u)(v\cdot u)$. At $r=0$ the linear term alone remains.

Use first the case $r\le1$ and $|F|\le b+3/4$, where $F$ is the centre field before this leaf is integrated. Afterwards the linear field length at the centre is $k\le b+3/4+b/4$. The sum of its quadratic residual bounds is $T\le nD+r^2s^2/96$, $n=m-1$. For $Y=(e\cdot u)(v\cdot u)$ and uniform $S^3$ measure, $\mathbb E(Y-\mathbb EY)^2\le1/16$ and $\mathbb E[(Y-\mathbb EY)^2(w\cdot u)^2]\le1/32$. In fact put $B=(ev^T+ve^T)/2-(e\cdot v)I/4$. These moments are $\operatorname{tr}B^2/12$ and $(\operatorname{tr}B^2+4w^TB^2w)/96$ by the sphere moments. The eigenvalues of $B$ are $(e\cdot v\pm2)/4$ and $-(e\cdot v)/4$ twice. Also $\mathbb E c^4=1/8$ and $\mathbb E c^4(w\cdot u)^2\le5/64$. The even part of the linear tilt is bounded by $1+(3/5)k^2(w\cdot u)^2$ for $k\le1.42$. This follows from the positive $\cosh$ series, bounding terms after the fourth power by a geometric series of ratio $1.42^2/30$. The normalization is at least $1+k^2/8$.

It follows from the variance comparison of section 2 that the quadratic covariance costs at most $C_Y=e^T\sqrt{(2+0.6k^2)/[96(1+k^2/8)]}$ against a chord-1-Lipschitz test. The covariance with the last residual costs at most $C_R(r+s)r^2s^2/384$, where $C_R=e^T\sqrt{(1/8+3k^2/64)/[3(1+k^2/8)]}$. Use $e^T\le1/(1-T)$. By (1), after division by $s/16$ the full covariance is bounded by
\[
 1+\gamma(nD+r^2s^2/96)-(r^2+s^2)/26
   +(C_Y/3)rs+(C_R/24)r^2s(r+s),\qquad
 \gamma={(7/90)+1/4\over1-T/4}.
\]
Indeed $24+1.5(r^2+s^2)<26$. The extra factor $s$ for the changed staple gives the physical two-step price.

Here are outward rational checks of the displayed bound. For $b\le0.53$ use $s\ge0.5$, $D\le0.0132$, $T<0.043$, $C_Y<0.173$, $C_R<0.256$, $\gamma<0.332$. It is at most $1+0.004383 n-0.25/26+0.03057r-0.0288r^2$. Completing the square gives less than the second row of the table. For $b\le0.513$ use $s\ge0.509$, $D\le0.0119$, $T<0.039$, $k\le1.4$, $C_Y<0.171$, $C_R<0.252$, $\gamma<0.332$. This gives $1+0.003951n-0.509^2/26+0.02925r-0.0293r^2$, sufficient for $n=2,3$. At $n=1$ use $T<0.015$, $C_Y<0.166$, $C_R<0.246$, $\gamma<0.330$. The upper bound becomes $1+0.003927-0.509^2/26+0.02840r-0.0295r^2<1.001$.

For $|F|>b+3/4$ the large-field factor in section 2 gives $0.99 A_n A(1,D,E_n)$. For $r\ge1$ and $|F|\le b+3/4$, sample the marked leaf first as in (4). Its regular linear message has norm at most $s|F|/4$. The extra linear message has norm at most $s(e^{nD}-1)$ by the density-ratio bound on the change of the mean spin. Its reference field length is at least $1-b(b+3/4)/4-bnD/(1-nD)>3/4$. The leaf therefore gives the factor $0.99 C_m$ from (4). Both large-field tests fit the table by substitution. For the broad row one may use $D=0.0132$, $D_s=0.0048$, $E_n=0.001 n$. For the narrow row use $0.0119,0.0045,n/1200$. For $s<0.5$ in the broad row or $s<0.509$ in the narrow row apply (4) and multiply its cap by $(s/b)^2$. This covers the entire coupling interval with the stated endpoint prices.

### 2.2. Integrate the curvature before taking its maximum

**PROVED.** In (3), (4) and (6a) one may replace (2) by the following smaller defect. Set
\[
 B(t)=\frac{\sum_{j=0}^{5}R_jd_j(t/4)^j}{\sum_{j=0}^{5}d_j(t/4)^j},
 \qquad D_*=\frac{25b^4}{24}\{5B(26b^2)+6B(21b^2)+B(16b^2)\}.               \tag{4a}
\]
Use $b\le0.53$. The coefficients are those of (1). The ratios $R_j$ decrease, so their first six terms give an upper weighted mean for $M(\sqrt t)$ because the omitted terms have smaller ratios. This estimate uses only rational operations.

For the two-sided Taylor remainder of the integrated leaf, the worst projection has sign $-1$. Indeed the representation in section 2.1 gives
\[
 M(\sqrt t)=-2f'(t)=\tfrac12\int \lambda^2(1+\lambda^2t)^{-2}\,d\mu(\lambda).
\]
This function decreases and is convex in $t$. Also $\lambda^2<1/8$ by the tridiagonal row-sum bound $1/\sqrt{24}+1/\sqrt{48}<1/\sqrt8$. For $0\le v\le1$ put $t=r^2+s^2-2rsv$. In $r^2s^2(1+\lambda^2t)^{-2}$ the sign of the $r$ derivative away from zero is the sign of $1+\lambda^2(s^2-r^2)$. The sign for $s$ follows by exchange. Both are positive because $r\le5b$ and $25b^2<8$. Thus the largest integrand has $r=5b,s=b$.

Taylor's formula now bounds the residual by $c^2$ times $25b^4\int_0^1(1-v)M(\sqrt{(26-10v)b^2})\,dv$. On each half of the integration interval, replace the convex function by its secant. Integration against $1-v$ gives endpoint weights $5/24,6/24,1/24$. This proves (4a). In the later tables $D_*$ is rounded up to seven decimal places. The broad crossing bounds in section 2.1 still apply. The earlier scalar demonstrations may use the coarser defect (2).

### 2.3. Through a leaf in the interval used for the last square

**PROVED.** For $0.519\le b\le0.525$ one can use $C_2=0.9975$, $C_3=1.0011$ and $C_4=1.0047$. These multiply the endpoint price $(b/4)^2$ for every $s\le b$. Use $b_1=0.525$, $b_0=0.519$, $s_0=0.515$, $D=0.01051$ and $D_s=0.00467$. At $b_1$ the three values of $B$ in (4a) are bounded by $(102109,114471,129527)/10^7$. Thus $D$ suffices throughout. The bound $D_s$ follows from (4). For $n=m-1$ round $b_1^2 nD/[4(1-nD)]$ up to the next $10^{-5}$ and call it $E_n$.

The large-field factor in section 2 can be $0.986$. For field length at least $3/4$ and at most two the covariance saving before multiplication by four is at least $0.007(3/4)^2>0.014(0.27)$. Above two the covariance is below $0.242$. This gives the first two columns of the following table by the two large-field cases of section 2.1. The small-$s$ column uses $(s_0/b_0)^2A_n A(1,D_s,E_n)$. The entries are upper numerators on denominator $10^6$.

| $m$ | Large centre field | Large leaf field | $s<s_0$ | $k\le0.5$ | $0.5<k\le1.41$ |
|---:|---:|---:|---:|---:|---:|
| 2 | 993618 | 991714 | 990351 | 997429 | 992221 |
| 3 | 997854 | 995941 | 994573 | 1001036 | 995842 |
| 4 | 1002148 | 1000226 | 998852 | 1004664 | 999485 |

For the last two columns $r\le1$ and $s\ge s_0$. The field bound in section 2.1 gives $k\le3/4+5b_1/4<1.41$. In the last column four times the linear susceptibility saves at least $4(0.007)(0.5)^2$. Its multiplier $4a(k_0)\ge1/[1+(1+b_1^2)/24]>0.94$ by the first two Bessel denominators. This saves $0.00658$. Write $P=0$ in the preceding column and $P=0.00658$ in the last column.

Here are the three short quadratic tests for each entry. Take $[l,u]$ to be $[0,0.45]$, $[0.45,0.75]$, or $[0.75,1]$. Put $T=nD+u^2b_1^2/96$, $\gamma=(7/90+1/4)/(1-T/4)$ and $v=1/[24+1.5(u^2+b_1^2)]$. At $k\le0.5$ use $(1-T)(C_Y,C_R)=(14737,21022)/10^5$ as upper bounds. At $k\le1.41$ use $(16322,24136)/10^5$. Squaring gives both pairs from section 2.1. The bound (1) for $M(k_0)$ and the loss from (1) for $a(k_0)$ give the following upper quadratic in $r$:
\[
  1+\gamma nD-vs_0^2-P+
  {16C_Y b_1\over48+6(l^2+s_0^2)}r-
  \left[v-{\gamma b_1^2\over96}-{C_R b_1(u+b_1)\over24}\right]r^2 .
\]
The bracket is positive. Evaluate at the stationary point clipped to $[l,u]$ and take the largest of the three values. This gives the last two columns. For example at $m=4$ the three upper numerators in the fourth column are $1004456,1004664,1001255$. The maxima of the five columns fit the claimed prices. [Exact checks](../ym4d-strong-planar/curvature_certificate.py)

## 3. A joint row update

**CITED geometry.** Use row 1854, sections 1–3, and check 1865(a). Take all translates of the links incident to an open $N$ by $N$ square of vertices. An exterior event changes one face. A bridge meets two square vertices on a bond. A corner meets one vertex. For a bridge take the bond direction as axial. For a corner take a planar axis. Fix the axial row bonds. Pin a spoke of the marked face on the root row. The only surviving field input has price $s$ before the one-spin susceptibility. In a child row fix the parent-facing rung in the section of the entering parent spoke. A new entry can use a new pin because a common vertex rotation along the child row preserves its axial identities and its parent's fixed coordinates. Lifting by the same Haar rotation preserves chord costs on free links. This is the nested disintegration proved in row 1854.

In an interior row let $t$ be the axial section. Label the four signed normal directions by $i\in\mathbb Z/4$, with perpendicular directions adjacent. The normal graph $D_0$ joins $(t,i)$ to $(t\pm1,i)$ and $(t,i\pm1)$. A child front also has the rungs $P_t$. Each meets its four normals and the rungs at $t\pm1$. The rung at entry is pinned. The root has no front rungs when it has two children. A child shares one face with each input parent spoke. After its pin only its matching normal receives the source. On return, both a matching normal and the front rung can change the parent's single normal field. This gives the sum of the two costs before the next parent update.

**PROVED.** Conditional on the child interiors, update the whole active row. Each interaction of two free row variables is $s\,v\cdot Ou$ with $O$ fixed. For a normal pair the remaining bonds are axial identities or fixed exterior links. For a rung and normal they include the fixed parent configuration. A change of an interior child variable changes a field on an active spoke. An initial change in a pair rotation on the marked face also reduces to one field because that face has a pin. Thus the step below only needs changes of one-body fields. Several affected fields can be changed one at a time. Interpolated staple fields obey the same norm bounds.

Keep all rungs and one parity of $t+i$. Call the kept sites $R$ and the other free normals $E$. Given $R$, the spins in $E$ are independent. Take the exact marginal on $R$. Given the other retained spins, site $j$ has the star law of section 2 with its $m_j$ eliminated neighbours. A direct changed retained neighbour costs at most $d_m=xA_m$. Each two-step path $k,e,j$ with $k\ne j$ costs at most $c_m=x^2 C_m$. One retained neighbour may enter several fields. Add their bounds. For the final lift, an eliminated spin costs $x$ per changed retained neighbour. A field applied directly to an eliminated spin changes its own lift by at most $x$. It changes its retained neighbours through the same reverse-leaf estimate $c_m$.

These bounds control one joint row law. Couple single-site updates of the retained marginal, then sample all eliminated spins given the retained pair. For a stationary coupled update, each coordinate discrepancy is bounded by its direct source plus the nonnegative matrix of discrepancies from the other coordinates. Iterating gives its walk sum. Equivalently start both chains with stationary marginals, average the discrepancy inequalities over the update steps and take a subsequence on the compact state space. Strict convergence of the majorant follows from the higher-price bound in section 5. One can always use the ordinary single-site comparison on the conditional star. It gives $x/(1-mx^2)$ for a direct price and $x^2/(1-mx^2)$ for an indirect price. The smaller valid bound can be taken for each scalar retained conditional. This choice precedes the joint lift.

The active group and its one or two children now form the local block updates of row 1854. Substitute the joint row response in its mixed heat-bath comparison. A choice of parity for one input compares two conditional measures of the *same* row kernel. Parity can therefore depend on the entering field. Another choice, used for the mass bounds below, fixes parity for the whole front.

## 4. A hand certificate

Compare the new group with the old single-site group at price $y$. Its response to a single field input at $i$ is $y(I-yA)^{-1}\delta_i$ for row adjacency $A$. Eliminate $E$ in this linear system. Each retained site $j$ gets $m_j y^2$ times its own response. Move this term to the left. A direct input now has price $y/(1-m_jy^2)$. An indirect input through one eliminated neighbour has price $y^2/(1-m_jy^2)$. The eliminated coordinates are $y$ times the sum from their retained neighbours when the source is retained.

Choose the parity to keep the input normal. At the root each retained normal has $m=3$ or $4$. The missing neighbour can only be the pin. There are no direct retained edges. In a child every retained normal has $m=4$ and every free rung has $m=2$. An eliminated normal meets only one rung, so there is no two-step path of this kind between distinct rungs.

Write $R=x/y\ge1$, $g_m=1-my^2$. In a child give a retained normal scale $c=1/(R\tau)$ and a rung scale $d=1/R$, with $\tau\ge1$. At the root give all retained sites scale $1/R$. Compare each new retained response to the old response times that site's scale. For an input source one divides by its scale. For a transition $k\to j$ one multiplies by the scale at $k$ divided by the scale at $j$. All ordinary sources are normals. The final eliminated response fits the old one since $x\max(c,d)\le y$. It suffices that
\[
 \begin{split}
 R^2 J_3&\le1,\qquad R^2\tau J_4\le1,\qquad
 R g_2 A_2\le1,\qquad R^2 V_2\le\tau,\\
 J_m&=g_m\max(A_m,C_m),\qquad V_2=g_2 C_2.                                \tag{5}
 \end{split}
\]
For example, an indirect edge into a child normal costs at most $R^2\tau g_4 C_4$ times its counterpart. An indirect edge into a rung comes from a normal, so its factor is $R^2g_2 C_2/\tau$. Axial rung edges have factor $R g_2 A_2$. The source and the direct edge into a normal are covered by $R^2\tau g_4 A_4$. The root checks use $R^2J_3$ and $R^2J_4$. Positivity then bounds each interior visit to the joint group by the old walks at $y$.

For $b\le64/125$ use the exact upper prices from (3) and (4) with
\[
 D=59/5000,\qquad D_s=11/2500,\qquad E_n=n/1200 .
\]
For example, $b^2 D/[4(1-3D)]<1/1200$ and $4D<1/20$. Also $A(1,D,3/1200)<100/99$. These rational inequalities follow on multiplying positive denominators. The following upper bounds are rounded outwards. Every decimal in this paragraph is a rational number.

| Price | $A_2$ | $\max(A_3,C_3)$ | $\max(A_4,C_4)$ | $C_2$ |
|---|---:|---:|---:|---:|
| Upper bound | 1.0079 | 1.0118 | 1.0161 | 1.0065 |

For instance $A_m=(1+413m/450000)/(1-59m/20000)$ and $C_m=A_{m-1}[1+(7/90)(11/2500+(m-1)/1200)]/[1-11/10000-(m-1)/1200]$. These two fractions suffice to check every column. Set $4y=0.502$, $b=409/800$, and $\tau=1.012$. Here $R<1.019$, $R^2<1.0373$, $g_3<0.95275$, $g_4<0.9371$ and $g_2<0.9686$. The four upper products in (5) are below $0.99996,\ 0.9997,\ 0.996,\ 1.0116$, respectively. The last is below $\tau$. This proves the local price test at the included rational endpoint by hand.

Here is an exact extension using the same prices. For either $y=251/2000$ or $y=b_*/4$ set
\[
 R_*=\min\left\{J_3^{-1/2},\,J_4^{-1/2},\,(J_4V_2)^{-1/4},\,
 (g_2 A_2)^{-1},\ {64/125\over4y},\ {51\over50},\
 \sqrt{(51/50)/V_2}\right\},\qquad b_{\rm loc}(y)=4yR_* .                 \tag{6}
\]
Take $\tau=\max(1,R_*^2V_2)$. Then (5) holds, $b_{\rm loc}\le64/125$ and $R_*,\tau\le51/50$. In particular equality in a local price test is allowed. Strictness for the **outer** criterion comes from the old square certificate and the finite-size budget below. Formula (6) is a limit of these scalar tests with the stated prices. It gives a lower bound on the edge of the block family.

### 4.1. Sample the changed link first

**PROVED.** There is a stronger root update. In any finite row with pair interactions $s\,U_i\cdot O_{ij}U_j$, perturb one field at $j$. First couple the two complete marginals of $U_j$. Given the two values, remove $j$ from the graph. The remaining changes are fields on its neighbours. Change these fields one at a time and glue the conditional couplings. Induction gives a joint coupling whose influence is bounded by a sum over simple paths. Each visited site costs its marginal field susceptibility, times $s$, in the graph with the prefix deleted. The fixed previous spins contribute to one-body fields. Intermediates in the gluing satisfy the same bound on the number and size of staples.

We price these diagonals on the root graph $D_0$. After deletions let $d$ neighbours of $j$ remain. They are independent given the other spins. Eliminate just these neighbours in the single-site comparison. At $j$ use the star prices of section 2. At every other retained spin use its ordinary conditional-star prices. Write $G$ for the $jj$ diagonal of the ordinary resolvent $(I-xA)^{-1}$ on this graph, and $g=1-dx^2$. In the ordinary reduced system the diagonal for an external field is $xG$, its first term is $x/g$, and its return factor is $1-1/(gG)$. Every later arrival at $j$ comes through an eliminated neighbour. The new direct source is $xA_d$. Every return ending at $j$ thus gains the factor $g C_d$. The resulting upper price is
\[
   p_d\le {xA_d\over 1-C_d F_d},\qquad F_d=1-dx^2-1/G.                       \tag{6a}
\]
Here $F_d$ is the sum of ordinary first returns of length at least four, with the price $x$ per edge. A deleted link can only remove such walks. For $d=0$ the price is $x$.

For a hand bound on $F_d$, the full graph has diagonal
\[
 G_*={1\over4}\left[(1-4x)^{-1/2}
           +2(1-4x^2)^{-1/2}+(1+4x)^{-1/2}\right].
\]
To see this, diagonalize the four-cycle, whose eigenvalues are $2,0,0,-2$. The scalar inverse on the axial line has diagonal $[(1-\lambda x)^2-4x^2]^{-1/2}$ by the central binomial series. In the full graph there are 22 four-step first returns. With $d$ neighbours the count is at most $3d+d(d-1)-2\mathbf1_{d=4}$. There are three two-step returns off the centre at each neighbour. Two distinct neighbours have at most one two-step connection off the centre. The axial opposite pair has none. All terms of order six and up are bounded by the full first returns of those lengths. At $x=16/125$ the three distinct reciprocal square roots are below $1.432,\ 1.035,\ 0.814$ by squaring. Thus $G_*<1.079$. Substitution gives $1-4x^2-1/1.079-22x^4<1/500$. By positivity of its series the same tail bound holds for every $x\le16/125$. For $d=2,3,4$ we may therefore take respectively
\[
             p_2=1.0123x,\qquad p_3=1.0182x,\qquad p_4=1.0245x .
\]
For example the corresponding upper bounds on $F_d$ are $0.00415,\ 0.00603,\ 0.00791$. Insert these and the section 4 prices in (6a). Missing additional neighbours only decrease the hand bounds. Each decimal here denotes an exact rational.

In the infinite root row with the pin, let $k_j$ be the degree of site $j$. It is three or four. Enlarge simple paths to all paths which do not go straight back along the edge just crossed. The first price is $p_{k_j}$ at an input $j$. An internal arrival at $j$ has price $a_j=p_{k_j-1}$. If $h_j$ is the total response and $f_{ij}$ is the part arriving from $i$, then $f_{ij}=a_j(h_i-f_{ji})$. Solve each of these two-edge systems. The resulting positive comparison has divisor
\[
 D_j=1+\sum_{i\sim j}{a_i a_j\over1-a_i a_j}.
\]
Its source coefficient is $p_{k_j}/D_j$ and its coefficient from $i$ is $a_j/[(1-a_i a_j)D_j]$. The series converges since $3p_3<1$. For $0.511\le4x\le0.512$ and $x/y\le1.019$ all these coefficients are at most $y$. In detail $D_j\ge1+k_j x^2$. Also
\[
 (1-a_i a_j)D_j\ge1+(k_j-1)(1-0.131^2)x^2
\]
because every $a_i\ge x$ and $a_i\le1.0182(0.128)<0.131$. For degree three the right side is greater than $1.0320$, while $1.019(1.0123)<1.0316$. For degree four it exceeds $1.0480$, while $1.019(1.0182)<1.0376$. Both source tests follow from $1+k_j(0.511/4)^2$. This replaces the $J_3$ root constraint in (5).

For $4y=b_*$ set
\[
 R_{\rm del}=\min\{J_4^{-1/2},(J_4V_2)^{-1/4},(g_2 A_2)^{-1},
 (64/125)/(4y),\,1019/1000,\,\sqrt{(51/50)/V_2}\},
 \qquad b_{\rm del}=4y R_{\rm del}.                                        \tag{6b}
\]
The child still uses (5). In particular $b_{\rm del}\ge1279/2500=0.5116$. For this rational point take $\tau=1.0118$. The exact fraction for $b_*$ gives $R<1.01888$ and $R^2<1.03812$. The section 4 formulas give the tighter rational bounds $\max(A_4,C_4)<1.0160$ and $C_2<1.0063$. Then $R^2\tau J_4<1.03812(1.0118)(0.937)(1.0160)<1$ and $R^2 V_2<1.03812(0.9685)(1.0063)<1.0118$. The remaining child test is $R g_2 A_2<1.01888(0.9685)(1.0079)<1$. This proves inclusion at the rational point, and (6b) follows by taking $\tau=\max(1,R_{\rm del}^2V_2)$. The outer strict margin is from section 5.

The sharper through-leaf bound of section 2.1 gives a further hand edge. Use $b\le0.513$, $D=0.0119$ and the first cap row there. In (6a) the full first-return tail above length four is now at most $0.0022$. Indeed at $x=0.513/4$ the three inverse-square-root caps $1.434,1.035,0.814$ give $G_*<1.0795$. The same calculation gives upper prices $p_2=1.0125x,\ p_3=1.0184x,\ p_4=1.0247x$. For a degree-three root site all three neighbours have degree four. Its transition divisor is exactly $1+2(1.0125)(1.0184)x^2$ after multiplication by $1-a_i a_j$. For $4x\ge0.5116$ this is greater than $1.0205(1.0125)$. The degree-four and source tests still fit $x/y\le1.0205$, by their preceding bounds, using $a_i<0.131$.

With $A'_m=A(m,0.0119,0)$ define $J'_4=g_4 A'_4$ and $V'_2=g_2(1.001)$. For $4y=b_*$ take
\[
 R_{\rm sharp}=\min\{(J'_4)^{-1/2},(J'_4 V'_2)^{-1/4},(g_2 A'_2)^{-1},
 0.513/(4y),1.0205,\sqrt{1.02/V'_2}\},\qquad b_{\rm sharp}=4yR_{\rm sharp}. \tag{6c}
\]
In particular $b=5123/10000=0.5123$ passes. Use $4y=0.50212$ for this rational test and $\tau=1.00925$. Then $R<1.02028$, $R^2<1.04098$, $g_4<0.93697$, $g_2<0.96849$, $A'_4<1.01580$ and $A'_2<1.0079$. Direct products give $R^2\tau J'_4<1.04098(1.00925)(0.93697)(1.01580)<1$ and $R^2 V'_2<1.04098(0.96849)(1.001)<1.00925$. The axial test is $R g_2 A'_2<1.02028(0.96849)(1.0079)<1$. The same inequalities hold at $4y=b_*$ because $R$ and $g_m$ then decrease. Thus (6c) lies in the range where section 2.1 and the new root tests apply.

The active factor in (6c) is $(J'_4V'_2)^{-1/4}$. Indeed $0.50212<b_*<0.50213$ gives $0.93696<g_4<0.93698$ and $0.96848<g_2<0.96849$. Also $1.0157<A'_4<1.0158$. The product $1.0205^4(0.93696)(1.0157)(0.96848)(1.001)>1$ bounds this factor by $1.0205$. At that ratio the tests $R^2J'_4<1,\ Rg_2A'_2<1,\ 4yR<0.513$ and $R^2V'_2<1.010$ still hold. This gives the single radical $b_*(J'_4V'_2)^{-1/4}$ with rational radicand.

### 4.2. Use the old rung equation in the final lift

**PROVED by hand.** The interval reaches $b=513/1000$ on a square of side $2^{28}$. Use the old price $4y=5021/10000=0.5021$. For each elementary normal input retain its parity. Write $C=0.994,\ D_0=1.006$. Bound a retained normal response by $C/R$ times the old one and a rung by $D_0/R$ times its old one, where $R=b/(4y)$. Both scales are below one.

For an eliminated normal $e=(t,i)$ let $S_e$ be the sum of its four old normal neighbours. Write $k_1,k_2$ for its perpendicular neighbours at section $t$ and $e'$ for the opposite normal there. The old equations give $h_{k_j}\ge y(h_e+h_{e'})$ for both $j$. The two axial neighbours of $e$ have responses at least $y b_{t-1},y b_{t+1}$. If the rung at $t$ is free, its equation is $b_t=y(\sum_i h_{t,i}+b_{t-1}+b_{t+1})$. Therefore
\[
 b_t\le(y+1/2)(h_{k_1}+h_{k_2})+h_{t-1,i}+h_{t+1,i}\le S_e .
\]
At the pin $b_t=0$. The new final lift is bounded by $y(CS_e+D_0b_t)\le y(S_e+b_t)$ because $C+D_0=2$ and $C<1$. There is no field source on an eliminated site for this choice of parity.

The retained comparisons before this lift have six checks. A retained normal source requires $R^2g_4 A'_4\le C$. A normal-to-normal transition requires $R^2g_4 C_4\le1$. A rung into a normal requires
\[
 \max(Rg_4 A'_4,R^2g_4 C_4)D_0/C\le1 .
\]
A normal into a rung requires $\max(Rg_2 A'_2,R^2g_2 C_2)C/D_0\le1$. A rung into a rung requires $Rg_2 A'_2\le1$. These are the direct and two-step coefficients from section 4, now kept separate. Here $R<1.02172$, $R^2<1.04392$, $g_4<0.93698$, $g_2<0.96849$, $A'_4<1.01580$, $A'_2<1.0079$, $C_4\le1.010$ and $C_2\le1.001$. The two closest products can be checked as
\[
 1.04392(0.93698)(1.010)(1.006)<0.994,\qquad
 1.04392(0.96849)(1.001)(0.994)<1.006 .
\]
The source product is below $0.994$. All remaining direct products are smaller than their stated caps. Thus each child response fits the old response coordinate by coordinate.

At the root use the source-first rule of section 4.1. Give a degree-three site old-response scale one and a degree-four site scale $0.997$. The three neighbours of a degree-three site all have degree four. Its new transition ratio fits because $0.997(1.02172)(1.0125)<1+2(1.0125)(1.0184)(0.5116/4)^2$. At a degree-four site even an input of scale one fits, since $(1.02172)(1.0184)<0.997[1+3(1-0.131^2)(0.5116/4)^2]$. Both direct sources fit by $D_j\ge1+k_j(0.5116/4)^2$. This proves the root comparison. These are endpoint prices for the whole interval down to zero. Finally $1-0.5021/b_*>0.0000485$, while the physical correction (7a) is at most $12\,896/2^{28}<0.0000485$. The outer test is strict at the stated endpoint.

For the boundary argument keep the ordinary return walks inside every marginal bound. For an independent set of $m$ free neighbours put $g=1-mx^2$. Write $F$ for the ordinary first returns except the two-edge returns through that set. The source-first price on its *actual* graph has a positive upper expansion
\[
       (g A)\,{x\over g}\sum_{n\ge0}(g C)^n (F/g)^n .                      \tag{6d}
\]
At a root $A=A_m,\ C=C_m$. When some neighbours remain in the retained graph one can use $C=\max(A_m,C_m)$. In both cases cap $A,C$ by $1/g$ first. The ordinary conditional star gives these caps for each direct or indirect entry. For $m=0$ use the ordinary diagonal. Expand each $1/g$ in (6d). This inserts any number of two-edge returns through the chosen neighbours, both before and after the other returns. The remaining factors $gA,gC$ are at most one. Hence every resulting term is bounded by the ordinary walk with the same steps. In the strict interior use (6a) to bound the sum of all these terms, including the return segments. At a physical side use (6d) with its actual local star, or use the ordinary diagonal.

For an entire source-first path take the last departure from the starting site of an ordinary walk. Set aside its initial return segment, remove the site, and repeat at the next site. This gives a unique simple path and return segments in successively smaller graphs. In particular the absolute comparison counts each ordinary walk once, even if a hidden return segment reaches a side while its simple path stays in the interior.

## 5. The open square

**PROVED.** The price comparison must survive at the four sides of the square. We give an absolute bound for this step. Use the ordinary walks of row 1854 at the larger physical price $b'=8/15$, with $t=b'/4=2/15$. For return to the parent, give terminal weight one to a front spoke, its section count $k\le5$ to a parent rung and zero deeper in the strip. Take upper values $A=10$ on spokes, $P=16$ on parent rungs, $O=10$ on outer rungs, and $r=11/10$ on return from a child. The four local inequalities are
\[
 1+t(4A+P+O)\le A,\quad 1+t((4+r)A+P)\le A,\quad
 5+t(5A+2P)\le P,\quad t(5A+2O)\le O .
\]
At an entry, the parent rung of that section is pinned. Hence its return costs at most $t[1+t\max(4A+O,(4+r)A)]\le r$. This one extra use of the pin permits $b'=8/15$. For unit terminal cost anywhere in a child use 20 on all links and $T=20t$ on launch. The checks are $1+7t\,20\le20$ and $1+T+t(5+r)20\le20$. At the root use 50. With $k=0,1,2$ children the tests are $1+kT+t(6-k+kr)50\le50$ and $1+7t\,50\le50$. These are rational comparisons. Truncation and induction from the leaves now bound the absolute sum per outside event by $3t\,50=20$, for all terminal weights between one and three. At any step price $z<t$ the part with at least $l$ physical plaquette steps costs at most $20(z/t)^l$.

Use the joint row update in rows off the transverse boundary, on axial sections $1$ through $N-2$ when sections are numbered $0$ through $N-1$. At the axial ends leave the links in the ordinary updates. Use ordinary updates on a transverse boundary row. Keep the row and child partition of section 3. The ordinary end updates may send a field to a rung. At such an entry use the ordinary conditional-star prices. Also use them for transitions at which the star is incomplete. These exceptions lie within two sections of the physical sides. If an outside event itself meets a side it can use the old partition for its whole computation.

For detail on the tail comparison, eliminate the free $E$ coordinates of the ordinary row at $x$. Each direct or two-step entry into a kept site has its ordinary price divided by $1-m_j x^2$. The positive series of this denominator inserts the immediate returns through an eliminated neighbour. Use the smaller of the joint and ordinary conditional bounds from section 3. Thus each kept transition can be expanded with coefficients at most those of the corresponding ordinary walks at the *physical* price $x$. For a source-first group use (6d) and its last-departure decomposition. These expansions partition ordinary histories at each new launch. They apply to exceptional end updates as well.

Now split the expanded histories according to whether any of their steps or local stars sees a side. Those wholly in the interior have the same weights as a subset of the infinite-row comparison. Bound their entire sum using (5), (6a), or the direct profile test. Those that see a side are dominated separately by the ordinary physical walks. The rescaling in (5) enters only the infinite-row comparison. Thus $4z=b$ is enough for the absolute tail in every case. This also justifies the looser values of $4z$ used below.

Let $d$ be the lattice distance of the incident square vertex nearest a side. A walk of fewer than $\max(0,d-4)$ physical steps and all stars it inspects fit strictly inside the square. The same labelled walk occurs in the infinite interior with the same pin. A retained transition crosses at most two physical edges, which are counted separately. At most $4N$ vertices have any given $d$. For a fixed input direction there are twelve incident plaquettes at a vertex, four for each of the three other axes. Each has only one parallel link opposite the vertex. Its parallel link through the vertex is in the block. Thus at most twelve exterior events can be charged to that vertex in this direction, including at a corner. The normalization per input direction is at least $N^2$ and its weight at least one. The interior directional costs are obtained by taking at most four interior corners per vertex for a fixed normal orientation and four bridges per axial bond direction as in row 1854, section 4. Their counts divided by the exact link counts are at most the infinite interior multiplicities. The total finite row error is at most
\[
 {960\over N}\sum_{d\ge0}\lambda^{\max(0,d-4)}
 \ \le\ {960\over N}\left(5+{1\over1-\lambda}\right),\qquad
 \lambda={4z\over b'}.                                                       \tag{7}
\]
This bound only adds walks that can see a side. It needs no periodic image estimate.

For the weights in row 1854, every ordinary infinite history has at least one factor $y$. Its infinite cost at $y$ is at most $(4y/b_*)$ times its cost at $b_*/4$. The latter is below one by the certified upper test. Equivalently, let the old square size tend to infinity in that test. The absolute bound at $b_*<b'$ makes the limiting tails vanish. The exact upper fraction in row 1854, section 6, leaves margin greater than $3.45/10^{12}$. At smaller bare coupling keep the same endpoint bounds on every input.

At $409/800$ the test with $4y=0.502$ leaves at least $1/5000$ in the infinite row. At $0.5116$ and $0.5123$ take $4y=0.50212$. The infinite margin is at least $9/10^6$. For $0.5116$ use $\tau=1.0118$ and $0.50212(1.01888)>0.5116$. The products in section 4.1 still pass. For $0.5123$ section 4.1 already uses this $y$. At the radical endpoint use the cited $3.45/10^{12}$ margin.

A second choice gives smaller physical squares. In the four local inequalities above put $t=27/200,\ A=11,\ P=17.03,\ O=10.2,\ r=1.18$. Their left sides are at most $10.62,\ 11,\ 17.024,\ 10.179$. The pinned entry is at most $0.135[1+0.135(56.98)]<1.18$. For unit cost use $34$ on child links, $34t$ on launch, and $75$ at the root. The child test with launch uses $1+t(6+1.18)34<34$. The largest root test uses $1+2(34t)+t(4+2(1.18))75<75$. The two tests without a launch use $7t<0.946$. Hence the absolute event cost is at most $3t(75)<31$ at $b'=0.54$.

At depth $d\ge1$, a planar input direction can occur only as a bridge along a planar bond with the other axis normal to the plane. There are four such faces per bond. The number of bonds in this direction with both vertices at distance at least $d$ is $(N-2d)(N-2d-1)$ as long as $N-2d\ge1$. Subtracting the next count bounds the layer by $4N$ bonds. A normal input direction can occur only on a normal-normal corner, with four faces per vertex. On a planar-normal bridge both normal links touch the square. Thus a layer with $d\ge1$ supplies at most $16N$ events in either case. At $d=0$ keep the old $48N$ bound. Summing $1$ for $d=1,\ldots,4$ and the geometric tail thereafter gives the alternative exact error
\[
             {\;2976+496/(1-\lambda)\over N},\qquad
             \lambda={4z\over0.54}.                                          \tag{7a}
\]
Either allowance can be used in the finite test.

With the unscaled physical expansion (6d), the scalar endpoints of section 4 use $b\le0.513$, so $\lambda\le19/20$ in (7a). Its numerator is then at most $12\,896$. The exact inequalities
\[
 12\,896/2^{26}<1/5000,\quad 12\,896/2^{31}<9/10^6,\quad
 12\,896/2^{52}<3.45/10^{12}
\]
suffice for $409/800$, $0.5123$ and the earlier radical (6c), respectively. Section 4.2 uses the stronger old margin available at $4y=0.5021$.

## 6. Torus scope and transfer

**PROVED, using the cited finite-size criterion.** In the planar construction the two periods used by the square are at least $N+2$ and the other two at least six. Signs can vary with the face. The comparison prices are independent of the signs, so they admit a translation-invariant upper matrix. For its four-direction reduction $\bar C$, the test $\bar C v\le qv$, $q<1$, gives left weights $\mathbf1^T(I-\bar C/\theta)^{-1}$, where $\theta=(1+q)/2$. Divide each left weight by the number of translates covering that link. This is (BC-gen) of [Theorem R](gap-blockcrit-opus.md) as corrected in [check 841](gap-blockcrit-check-astra.md). The resulting block heat bath has a positive gap in the normalization of that theorem. It gives spatial exponential clustering.

There is also an all-period version. If fewer than two periods are at least $N+2$, choose the longest as the interval direction. Its transverse section has $S\le S_0=(N+1)^3$ sites. Assign to each slice its transverse links and its outgoing longitudinal links, $4S$ links in total. The $3S$ longitudinal plaquettes joining consecutive slices give a kernel between $e^{-3bS}$ and $e^{3bS}$. Conditional on a fixed right boundary, its forward transition dominates $p=e^{-6bS}$ times the common right-message probability measure. A change of chord $u$ in one left boundary link changes the first conditional log weight by a function of oscillation at most $12bu$, because that link meets at most six plaquettes. Interpolate the log weight. The change in the probability of any event is a covariance whose absolute value is at most a quarter of this oscillation. The total variation distance is at most $3bu$. Use maximal coupling on the first slice and the common mass on every later slice until the paths meet. Each output link at depth $k\ge0$ then has expected chord difference at most $6bu(1-p)^k$. Reverse the direction to treat the right boundary. This applies the bounded-strip argument of [Lemma STRIP](gap-checkerboard-singlet-astra.md) to Wilson slices.

Set $\ell=96S_0\,2^{7S_0}$. For $b\le0.53$, $p\ge2^{-7S_0}$ follows from $\log2\ge1/2$. If the long period is at least $\ell+2$, update each translate of $\ell$ consecutive slices. A link belongs to $\ell$ blocks. For a fixed output, sum the preceding estimate over depths and the $4S$ boundary inputs at each end. The column sum is at most $48bS/p<\ell/2$, which gives (BC-gen) with unit weights. Otherwise update the whole torus as one block. Its exterior is empty and its diameter is bounded in terms of $N$ and $\ell$. Thus the mixed choice of blocks gives a bound uniform over **all rectangular four-tori with periods at least six**, for every fixed set of centre signs. The slab length and constants can be extremely large. The planar update alone has the two-long-period scope above.

**CITED implication.** In the untwisted theory take the square in two spatial directions of $V$. Let $S(a;V)=\sum_{j>0}(\lambda_j/\lambda_0)^a$. Row 1854, section 8, and row 1843, sections 4–5, give
\[
 0\le\log(1+S(a;V))\le C_N b\,a |V|\,\theta^{\lfloor(a-4)/3\rfloor}.
\]
Here two spatial periods are at least $N+2$, the third and $a$ at least six. This gives the transfer gap $-\log(\theta)/3$ as a lower bound on these boxes. On $V=(2a)^3$ and $(512a)^3$ the seed $S<1/5041$ and neutral purity $>457/625$ follow for all sufficiently large $a$. The small-period argument above covers the block comparison. The displayed fold with its three-step time scale uses spatial squares.


There is also a weaker uniform untwisted transfer rate on *every* spatial box with periods at least six. Let $D_N=\ell+4(N+2)+4$ and $\theta_*=(1+\max(q,1/2))/2$. A single influence step of any of the mixed covers has range at most $D_N$. The weighted comparison series for two slice observables at time separation $t$ therefore starts at step $\lfloor(t-2)/D_N\rfloor$ and decays with factor at most $\theta_*$ per step. For a fixed spatial volume let the time period go to infinity first. If $h$ is the positive ground vector and $u=(f-\langle f\rangle)h$, the resulting covariance is $\langle u,(\mathsf T/\lambda_0)^t u\rangle$. Its prefactor may depend on $f,V$. Positivity and $t$th roots exclude spectrum above $\theta_*^{1/D_N}$ at $u$. These vectors for gauge-invariant Lipschitz $f$ span a dense subspace perpendicular to $h$, by the argument in row 1843, section 5. This gives a common bare transfer gap at least $-\log\theta_*/D_N$. Its constant is much smaller than the spatial-square rate.

## 7. A direct test of the improved prices

**PROVED reduction.** The scalar comparison (5) pays the worst ratio at each visit. We can instead sum the joint-update prices themselves. The finite test below is on the infinite line in the axial direction. It treats a pinned rung and the missing root spoke explicitly. No periodic closure is needed. All variables in the test are nonnegative.

Use $G=\mathbb Z\times(\mathbb Z/4)$ with the four neighbours of section 3. In a child retain the even normals, keep the rungs, and pin $P_0$. Orient each entry by translating its normal to $(0,0)$. Write $h_j$ for the total front normal response to the parent input, $b_t$ for its rung response, $\bar b_{t,i}=b_t$, $m=h+\bar b$, $w=\delta_{00}+h*m$. Here $*$ is convolution on $G$. The second term in $w$ sums returns from the next child, including a fresh pin at each launch. For an odd normal $e$ set $u_e=w_e+\sum_{k\sim e}h_k+b_{t(e)}$. With $d_j=d_{m_j}$ and $c_j=c_{m_j}$ of section 3, the child map is
\[
 \begin{split}
 F_j&=d_4(w_j+b_t)+c_4\sum_{e\sim j}(u_e-h_j) &&(j=(t,i)\text{ even}),\\
 F_e&=x u_e &&(e\text{ odd}),\\
 F_{P_t}&=d_2\left(\sum_{j=(t,i)\ {\rm even}}h_j+b_{t-1}+b_{t+1}\right)
       +c_2\sum_{e=(t,i)\ {\rm odd}}(u_e-b_t) &&(t\ne0).
 \end{split}                                                                 \tag{8}
\]
The last output at zero is set to zero. Each subtraction removes a return to the same retained input already absorbed into the star. Thus the map is monotone. Iterating from zero counts all finite excursions and gives the least nonnegative solution.

Here is a finite upper test which keeps the saving at the pin. Use a finitely supported rational array $L=(h^-,b^-)$, even under both coordinate reflections. Require $0\le L\le F(L)$, including $b^-_0=0$. Let $p_L$ be the value the unpinned rung formula in (8) would give at zero on $L$. Use caps $R,E,B$ for the masses on even normals, odd normals and rungs. Require the starting masses of $L$ to fit them. Put $M_R=R+2B,\ M_E=E+2B$, $W_R=1+R M_R+E M_E$, $W_E=R M_E+E M_R$. It suffices to check
\[
 \begin{split}
 R&\ge d_4(W_R+2B)+c_4(4W_E+12R+8B),\\
 E&\ge x(W_E+4R+2B),\\
 B&\ge d_2(R+2B)+c_2(W_E+4R)-p_L .
 \end{split}                                                                 \tag{9}
\]
For the first line, every odd $e$ can send the sum of its four even neighbours to four outputs, less their four self terms. The net coefficient on $R$ is 12. For the third line, each odd normal has just one attached rung. Its direct rung term drops out. Summation gives (9). Start iteration at $L$. It stays above $L$ and its three masses stay within the caps by induction. Its increasing limit is a fixed point by monotone convergence and bounds the least solution. It is this constructed upper solution that permits subtraction of $p_L$ at every iteration and the use of $m^-=h^-+\bar b^-$ below.

At the root pin $(0,0)$ and retain the odd normals. There are no rungs. For $j$ odd let $m_j=3$ if it meets the pin and $m_j=4$ otherwise. Exclude the pin from free-neighbour sums. Let $z_k$ bound the root terminal cost for a field input at $k$, with its entry price already included. Let $v_j$ bound the terminal cost per unit change of a retained spin. Write $g_k=1+2(m*z)_k$ off the pin and $g_{00}=z_{00}=0$. The factor two accounts for both children. Adjoint summation of the retained transitions and the final lift gives the sufficient inequalities
\[
 \begin{split}
 v_j&\ge g_j+x\sum_{e\sim j}g_e+
      \sum_{e\sim j}\sum_{k\sim e,\ k\ne j}c_{m_k}v_k,\qquad
 z_j\ge d_{m_j}v_j &&(j\text{ odd}),\\
 z_e&\ge x g_e+\sum_{k\sim e}c_{m_k}v_k &&(e\text{ even and free}).
 \end{split}                                                                 \tag{10}
\]
The first term of the last line is the lift's own source. The other terms are the through-leaf responses for an input on an eliminated spin.

Give $v$ and the two parities of $z$ constant far caps $V,Z_R,Z_E$. Take table values at most their caps in a finite window. For a site of root parity $\pi$ (retained or eliminated), a computable upper bound on $(m*z)_k$ is
\[
  M_R Z_\pi+M_E Z_{1-\pi}
  -\sum_{a\in\operatorname{supp}m^-}m^-_a\big[Z_{\pi(k-a)}-z_{k-a}\big].     \tag{11}
\]
Indeed the even child mass preserves root parity, and the odd child mass exchanges it. The deficits in square brackets are nonnegative. Thus (11) follows from the mass caps and $m\ge m^-$. Test (10) in the window with this bound. Outside, use these same equations with four free neighbours, $m_j=4$ and the far caps everywhere. This suffices provided $d_3\le d_4,\ c_3\le c_4$. Both follow from (3)–(4). All tests are weak inequalities up to the final strict row test.

Put $H=R+E<1$. Equation (8) gives upper child terminal cost $(H+Bv_P)/(1-H)$, just as in row 1854. With $u=z_{0,1}>0$ and $a=z_{1,0}$ choose $v_P=2a/u\in[1,3]$. The exact corner and bridge counts then give
\[
 q_{\rm bulk}\le {2u(1+H)+8aB\over 1-H}.                                    \tag{12}
\]
Take $q$ to be this right side plus (7), with $\lambda=b/(8/15)$. If $q<1$, the physical test holds at $b$ and throughout $[0,b]$. This last implication uses the positive endpoint prices for all smaller couplings. The child polynomial (8) and the joint root inequalities account for the direction of influence before any mass is summed.


The test also permits the other choice of parity in either group. If the child retains odd normals, exchange $W_R,W_E$ after the two convolution sums are formed. The child mass at *even displacement* is then $M_E$. Use it on the same-parity term of (11). If the root retains even normals, the pin is a retained site of value zero and every free retained site has four eliminated neighbours. Omit the pin from all sums in (10). These changes follow by translating the same graph. Each pair of choices gives a separate valid coupling.

### 7.1. Root profile with source deletion

An alternative upper test uses (8)–(9) in the child and section 4.1 at the root. Choose a length $L$. An open prefix is a simple path from the input which avoids the pin. On arrival at $k$, let $d$ be the number of neighbours outside the pin and the preceding prefix. Multiply its weight by the upper price from (6a). The length-four count there is exact as an upper bound for this $d$. The rest of the return series is bounded by $1-4x^2-1/G_*-22x^4$, with three rational inverse-square-root upper bounds in $G_*$. Squaring certifies these three bounds. This gives increasing arrival caps $p_0,\ldots,p_4$. Every later step costs at most $p_3$.

Use one far bound $Z$ for $z$ on both parities. The upper far terminal message is $G_{\rm far}=1+2(H+4B)Z$. At site $k$ take a rational upper message for $G_{\rm far}-2\sum_i m^-_i[Z-z_{k-i}]$, with zero at the pin. This is (11). Sum the weighted messages for paths with one to $L$ visited sites, counting the input as the first. From each last prefix of weight $w$ add $w d\,p_3G_{\rm far}/(1-3p_3)$ for the rest. This bound only uses $3p_3<1$. Check the far scalar once without the hole or the near message savings. Check each window site with the hole, its actual prefix and the upper messages. Outside the window the full far scalar dominates. This gives the $z$ in (12).

The path weights can be rounded up on a common grid after each step. The generator adds the rounded weights by terminal site. A second implementation follows each path and adds its terminal message before the paths are combined. The latter is written for kernel reduction. [Source-deletion calculation](../ym4d-strong-planar/source_first.py) · [Source-deletion Lean check](../ym4d-strong-planar/SourceFirst.lean)

### 7.2. A short root test

A small table also works with the relaxation in section 4.1. It uses the two returned-edge equations there and preserves the location of the pin. In the child one may replace $w_k$ in the lower test by
\[
 \underline w_k=\delta_{k0}+h^-_0(h^-_k+\bar b^-_k)
                    +\mathbf1_{k\ne0}h^-_k h^-_0 .
\]
The retained terms of the convolution have distinct summation indices. Replacing $w$ by this lower value in (8) suffices both for the lower table and for the subtracted pin loss in (9).

At the root let $k$ denote a degree, either three or four. Write $a_k=p_{k-1}$ for the arrival price after one earlier site. If $r$ neighbours have degree three, define
\[
 S_{kr}={p_k\over 1+r a_k a_3/(1-a_k a_3)+(k-r)a_k a_4/(1-a_k a_4)},
 \qquad T_{kj}={a_j\over p_j(1-a_k a_j)} .
\]
The transpose of the two-edge calculation in section 4.1 gives $z_v=S_{kr}[g_v+\sum_{w\sim v}T_{k,k_w}z_w]$. This equation counts paths without an immediate reversal. All its coefficients are positive and can be rounded up. With $M=H+4B$, take $Z\ge S_{40}[1+(2M+4T_{44})Z]$ as a single far cap. Set $z_0=0$. Keep a few classes $(|t|,\min(i,4-i))$ around the pin and give all other sites the value $Z$. Include all sites of distance one and two. For every kept class, bound $g_v=1+2(m*z)_v$ by
\[
 1+2MZ-2\left[m^-_0(Z-z_v)+
 \sum_{e\sim v}m^-_{v-e}(Z-z_e)
 +\mathbf1_{\operatorname{dist}(v,0)\ge2}m^-_v Z\right].                    \tag{13}
\]
The selected displacements are distinct, and the last one lands on the zero site. Checking the transpose inequality in each kept class is sufficient. Beyond them every vertex and all its neighbours have degree four. The far inequality applies there. This yields (12) with distinct bounds at the axial and circular neighbours if needed.

### 7.3. Choose the child parity at every input

A later child return is another change of one normal field. It can choose which parity to retain at that input. Keep the physical pin at $P_0$ throughout the current child update. First remove that pin in the linear comparison. Write $N$ for the retained normal type and $P$ for the rung type. From a unit retained discrepancy the next retained discrepancies, summed by type, have matrix
\[
 C=\begin{pmatrix}12c_4&2d_4+8c_4\\d_2+4c_2&2d_2\end{pmatrix}.
\]
Columns are sources. The final normal lift has reward $(1+4x,2x)$ and the rung reward is $(0,1)$. Let $\phi^\nu$ be one of these reward rows times $(I-C)^{-1}$. The inverse is positive if both diagonal entries of $I-C$ and its determinant are positive. This condition also gives convergence by a positive left weight.

If the incoming normal is retained, its unpinned mass of type $\nu$ is $d_4\phi^\nu_N$. If eliminated, the mass is $x\mathbf1_{\nu=N}+4c_4\phi^\nu_N+c_2\phi^\nu_P$. Choose an input rule depending on $|t|$. Write $U_\nu$ for the larger unpinned mass among the choices used. The paths removed by pinning $P_0$ factor at their first visit to this rung. Thus the saved mass from an input at $t$ is at least $U_\nu-U_\nu(t)+f(t)\phi^\nu_P$, relative to the upper cap $U_\nu$. Here $f(t)$ is any lower bound on the total first-visit weight starting with that input.

There is a short first-visit calculation. Put $p_0=1$, take all entries nonnegative, and set them to zero outside a finite axial window. If $D_1 u(t)=u(t-1)+u(t+1)$ and $D_2u(t)=u(t-2)+u(t+2)$, it suffices to bound $n,p$ below their right sides
\[
 \begin{split}
 n&\le c_4(2n+4D_1n+D_2n)+(d_2+2c_2)p+c_2D_1p,\\
 p&\le(2d_4+4c_4)n+2c_4 D_1n+d_2D_1p \qquad(t\ne0\text{ in this line}).
 \end{split}
\]
These coefficients count the actual axial displacements of the retained transitions. The homogeneous walk is summable. Iteration of the stopped equations therefore bounds these lower tables by the first-visit weights from a retained normal or a rung. Use $f=d_4n$ at a retained input or $f=c_4(2n+D_1n)+c_2p$ at an eliminated input. Truncating the first-visit tree directly gives the same kind of lower bound.

For a compact lower profile $h^-,b^-$ set $w^-=\delta+h^-*(h^-+\bar b^-)$. Require it to fit below the pinned response to $w^-$, with the chosen parity reset at each normal input. Counting only finitely many transitions in the window suffices. One can instead take the pinned response to the single original input as a smaller starting bound. If the starting masses fit $H,B$, the sufficient upper tests are
\[
 \mathrm{cap}_\nu\ \ge\ U_\nu[1+H(H+4B)]-
 \sum_{t,i}w^-_{t,i}\,[U_\nu-U_\nu(t)+f(t)\phi^\nu_P],\quad
 (\mathrm{cap}_N,\mathrm{cap}_P)=(H,B).                                     \tag{14}
\]
All subtracted factors are nonnegative. The induction above (9) applies, with the linear pinned response chosen at each input before it is summed. Use (11) or (13) at the root. This change retains one common coupling for all terminal types at each elementary field change.

### 7.4. A short arithmetic proof at $0.51718$

**PROVED by hand.** Set $b=25859/50000=0.51718$. Retain each input normal. Use the following rational upper coefficients in the child:
\[
 (x,d_2,c_2,d_4,c_4)=(12930,13034,1677,13138,1692)/10^5.
\]
Here the exact physical price $b/4=0.129295$ was rounded up for this child comparison only. For example (2) gives $D<0.01214$. Equations (3) and the broad row in section 2.1 then give these four direct and crossing bounds.

First take only the response to the original input at $(0,0)$. In the order $i=0,1,2$, with the fourth entry given by reflection, put $10^4 h^-=(1324,192,53)$ at $t=0$ and $(190,56,26)$ at $|t|=1$. Take $10^4 b^-_1=41$, with zero elsewhere. This lower table follows from the linear pinned row. In units of $10^{-4}$ write $A,B,C=1324,192,53$, $D,E,F=190,56,26$, and $J=41$. The three odd-site input sums are $u_B=A+C+2E=1489$, $u_D=A+2E+J=1477$, and $u_F=C+2E+J=206$. The odd tests are $B,D,F\le x(u_B,u_D,u_F)$ componentwise. The even and rung tests are
\[
 \begin{split}
 A&\le10^4d_4+2c_4(u_B+u_D-2A),\\
 C&\le2c_4(u_B+u_F-2C),\\
 E&\le d_4J+c_4(u_B+u_D+u_F-3E),\\
 J&\le2d_2E+c_2(u_D+u_F-2J).
 \end{split}
\]
In the order $A,B,C,D,E,F,J$, multiplying the right-minus-left differences by $10^6$ gives $561120,527700,771760,976100,214260,635800,446850$. The axial neighbour at section two in the $E$ equation contributes zero after removing the self return. The linear retained map has type sums given by $C$ of section 7.3 and spectral radius below one. Thus the subsolution is below its response to that one input. Monotonicity puts it below the response to $w^-$ as well.

For the first-visit test use $10^4 n=(1841,600,149)$ and $10^4p=(10000,1605,278)$ at $|t|=0,1,2$. Use zero outside. For example the first normal right side in these units is $c_4(8780)+(d_2+2c_2)10000+3210c_2>1841$. The next two normal right sides exceed $600,149$. The two free rung right sides exceed $1605,278$. In the order normal zero, normal one, rung one, normal two, rung two, the right-minus-left differences, multiplied by $10^6$, are $189300,528660,240120,274370,735260$. They use the two lines above (14).

For the type matrix in (14) the entries, in row order, are $0.20304,0.39812,0.19742,0.26068$. Its determinant test uses $\Delta=(1-0.20304)(1-0.26068)-(0.39812)(0.19742)>0$. Multiplying the two reward rows by the two-by-two inverse gives
\[
 U_N<0.3018,\ U_P<0.0508,\quad
 \phi^N_P>1.5865,\ \phi^P_P>1.5607.
\]
The axial sums of $h^-$ are $v=0.1761$ at zero and $u=0.0328$ at each adjacent section. Those of $h^-+\bar b^-$ are $v$ and $w=0.0492$. The lower first-visit sum is therefore
\[
 d_4[(1+v^2+2uw)0.1841+2v(u+w)0.0600+2uw(0.0149)]>0.025249 .
\]
The two saved masses exceed $0.0400$ and $0.0394$. Take $H=0.2939,\ B=0.0168$. With $W=1+0.2939(0.3611)$, the two upper tests reduce to $0.3018 W-0.0400<0.2939$ and $0.0508 W-0.0394<0.0168$. The compact lower masses fit both caps.

Use the exact physical price $b/4$ at the root. In the order of the three inverse square roots in section 4.1, upper numerators on denominator $10^5$ are $143916,103522,81187$. Squaring proves the enclosures. In (6a), use $D=25b^4/(96+192b^2)$ and the three through-leaf caps in section 2.1. The fourth-return counts $8,15,22$ then permit $10^5(p_2,p_3,p_4)=(13081,13160,13239)$. Substitution in section 7.2 permits $10^5(S_{30},S_{40},S_{41},S_{42})=(12503,12368,12369,12370)$ and $10^5(T_{34},T_{43},T_{44})=(101145,101141,101156)$.

Take $10^4 Z=3015$. The five other values of $10^4z$ at $(0,1),(0,2),(1,0),(1,1),(2,0)$ are $2591,2898,2597,2895,2959$. In (13) the central, axial-neighbour and circular-neighbour lower masses are $0.1324,0.0231,0.0192$. At the three sites of distance two the extra lower masses at displacement $v$ are $0.0053,0.0097,0$ in the order $(0,2),(1,1),(2,0)$. The base message is $G=1+2(0.3611)(0.3015)$. For instance at $(0,1)$ the terminal upper is
\[
 S_{30}\{G-2[0.1324(0.3015-0.2591)+0.0192(0.3015)
 +0.0192(0.3015-0.2898)+2(0.0231)(0.3015-0.2895)]
 +T_{34}(0.2898+2(0.2895))\}\le0.2591 .
\]
The other four classes have respectively two, zero, two and one degree-three neighbours, in the displayed order after $(0,1)$. The axial degree-three site has only three free neighbours. The far row is $S_{40}(G+4T_{44}Z)\le Z$. For the five classes in the given order and then the far row, the left-minus-right differences times $10^8$ are at least $2185,6042,7737,6144,3989,716$. These six rational checks give $u=0.2591$ and $a=0.2597$ in (12), with $1<2a/u<3$. The bulk ratio is
\[
      q_{\rm bulk}={35270133\over35305000}< 0.99902 .
\]
For $N=2^{24}$, (7a) gives $524613/598212608<0.00089$. The strict margin is $292052129767/2639987015680000$. This proves the included bare endpoint with a square that fits in planar periods $2^{24}+2$.

#### 7.4.1. Remove short circuits in the root estimate

**PROVED.** Let $p_2,p_3,p_4$ be fixed upper prices for the root walks, each at least $x=b/4$. Use the prices assigned in section 7.2 throughout this argument. Let $z$ be a trial table with $z_0=0$ and $z_j\ge1/4$ at every free site. Let $m^-=L+\bar r$ be a compact lower table for the child, and put
\[
 g_{\min}=1+\tfrac12\left(\sum m^- -\max_{j\ne0}m^-_j\right).
\]
At every free root site the terminal message $1+2(m*z)_j$ is at least $g_{\min}$. At most one displacement lands on the pin, and that displacement is nonzero.

At $j$ let $c_j$ count the oriented simple circuits of length four through $j$ that avoid the pin, starting at $j$. It is 4 at a circle neighbour of the pin, 6 at an axial neighbour, 8 at the opposite circle site and at a diagonal neighbour, and 10 elsewhere. Indeed four axial squares and one circle pass through an ordinary vertex, each in two directions. A circle edge belongs to three of these circuits before orientation and an axial edge to two. Write $e_{jv}=6$ for a circle edge and $4$ for an axial edge. Each of the following walks appears in the comparison with no immediate reversal and is excluded from the simple paths.

1. Traverse one of the $c_j$ circuits.
2. Take a free step $jv$, then traverse a four-edge circuit at $v$ which misses $j$ and the pin. This gives at least $(c_v-e_{jv})_+$ choices.
3. Take two free steps $jvw$ with $w\ne j$. At $w$ use a four-edge circuit missing both $v$ and $j$. This gives at least $(c_w-e_{wv}-b_{wj})_+$ choices, where $b_{wj}=0$ for axial displacement two and $2$ otherwise. Two sites of the same parity at distance two share at most one unoriented four-edge circuit, and none at axial displacement two. Let $T_j$ be the sum of this lower count over $v,w$.
4. Take $k\ge3$ axial steps along one ray away from the pin's axial section. At its end take either orientation of the circle or of either of the two outward squares. This gives six choices for each $k$.
5. Traverse an oriented rectangle of dimensions $2\times1$ or $1\times2$, starting at $j$. There are 24 choices before deletion. Write $t$ for absolute axial displacement from the pin and $i=0,1,2$ for circle distance. The number left is $R_j=24-2[(3-t)_+(2,1,0)_i+(2-t)_+(3,2,2)_i]$. The two factors count axial intervals and circle arcs that contain both $j$ and the pin. Every vertex of either rectangle lies on its perimeter.

The first repeated vertex and its two positions distinguish these prefixes. In the rectangle it is the start after six edges. In case 3 it is the site at step two after six edges. Append any walk with no immediate reversal. Every even free vertex has degree four and every odd free vertex has degree at least three. Hence the sum of these suffix weights, including the empty suffix, is at least $(1+2x)/(1-6x^2)$. Each listed path has comparison price at least $x$ per site. The following amount can therefore be deducted at source $j$:
\[
 D_j=g_{\min} x^5{1+2x\over1-6x^2}
 \left[c_j+x\sum_{v\sim j,\ v\ne0}(c_v-e_{jv})_+
                     +x^2(T_j+R_j)+{6x^3\over1-x}\right].                 \tag{14a}
\]
Choose any $0\le d_j\le D_j$. In the root test use the auxiliary unknown $z_j+d_j$ for the walk with no immediate reversal and keep $z_j$ in the child message (11). In detail it suffices to check
\[
 z_j+d_j\ \ge\ S_{kr}\left[1+2MZ
 -2\sum_i m^-_i(Z-z_{j-i})
 +\sum_{v\sim j,\ v\ne0}T_{k,k_v}(z_v+d_v)\right].                       \tag{14b}
\]
For the far row give every neighbour its far cap. The positive root comparison in section 7.2 bounds the full walk by $z_j+d_j$. Removing the exhibited paths leaves at most $z_j$ for the simple paths. This proves that $z$ bounds the root update, with the same two outer weights as in (12).

Split the child lower row in two. Write $L=h^0+h^1$, $r=r^0+r^1$ and $w=\delta+L*(L+\bar r)$. For parity $p=0,1$, give its linear row the source $w_j$ only at sites of parity $p$. Retain that parity and the free rungs. Put $u_e=\sum_{k\sim e}h^p_k+r^p_t$ at an eliminated normal, where its own source is zero. In (8) take $h^p,r^p$ as the variables in that row and the stated $w_j$ as the source at a retained site. Require the proposed $h^p,r^p$ to be below this right side. Truncating both arrays to a short interval gives a sufficient lower test: each linear row is summable by section 7.3, so each subsolution is below its response to its own sources. Adding the two responses proves the lower inequality for $(L,r)$. The upper masses and first visits still obey (14). These lower bounds concern the positive comparison chosen at the endpoint, which gives an upper bound on the physical coupling for every smaller parameter.

Two deleted-neighbour estimates shorten the root proof. Write $x=b/4$, $G$ for the full cylinder diagonal from (6a), and
\[
 g=x(1+9x^2+100x^4+1225x^6+15876x^8).
\]
Every nearest-neighbour Green entry is at least $g$. Lifting the cylinder to the square lattice supplies $\binom{2j+1}{j}^2$ walks of length $2j+1$ to a given neighbour. In diagonal coordinates the two step signs can be chosen independently. On either parity class the even part of the resolvent minus the identity is positive semidefinite, as it equals $\sum_{j\ge1}x^{2j}A^{2j}$ on that class. Thus the Green entry between distinct neighbours of a vertex is at most $G-1$. Apply (15) to $m=4-k$ missing neighbours with common trial value $\alpha$. For $k=2,3$ choose $\alpha=13/100,14/100$, respectively. A diagonal upper bound is
\[
    V=G-2m\alpha g+m\alpha^2[G+(m-1)(G-1)].                               \tag{14c}
\]
In (6a) use the smaller of its four-step bound and $1-kx^2-1/V$. The latter only requires a rational upper bound on $G$. Extra deletions can only erase more of the remaining returns.

#### 7.4.2. A rational edge at $0.52021$

**PROVED by written arithmetic.** Take $b=\frac{52021}{100000}=0.52021$. Prices and inverse roots in this paragraph have denominator $10000000$. Child, first-visit, mass and root rows have denominator $1000000$. A child or visit entry beyond its last axial section is zero. Each normal row lists circle distances $0,1,2$. Reflection gives the fourth entry.

The child prices $(x,d_2,c_2,d_4,c_4)$ have numerators $(1300525,1309282,168714,1318129,169932)$ by (3), (4a) and the through-leaf bounds. The reciprocal square roots of $(1-4x_0,1-4x_0^2,1+4x_0)$ at $x_0=b/4$ have upper numerators $(14436916,10356467,8110511)$ by squaring. Equations (6a) and (14c) give $(p_2,p_3,p_4)$ with upper numerators $(1314141,1320792,1328421)$. In section 7.2 the upper numerators for $(S_{30},S_{40},S_{41},S_{42})$ are $(1254325,1240335,1240440,1240546)$ and those for $(T_{34},T_{43},T_{44})$ are $(10118194,10125391,10119098)$. For degree one use $3x_0^4$ and the full higher-return tail in (6a), with $C_1=A(1,D_s,0)$. This gives a price below the displayed $p_2$. An isolated site costs $x_0$.

| Axial distance | $h^0$ | $r^0$ | $h^1$ | $r^1$ |
|---:|---|---:|---|---:|
| 0 | (136064,20284,6275) | 0 | (645,1186,486) | 0 |
| 1 | (20580,6818,3408) | 4962 | (1295,520,685) | 412 |
| 2 | (3588,1825,1335) | 1774 | (335,422,251) | 246 |
| 3 | (689,522,391) | 509 | (193,123,161) | 112 |
| 4 | (164,122,124) | 131 | (46,61,42) | 40 |

For a direct convolution check, multiply reflected circle rows by
\[
(A B)_0=A_0B_0+2A_1B_1+A_2B_2,\quad
(A B)_1=(A_0+A_2)B_1+A_1(B_0+B_2),\quad
(A B)_2=A_0B_2+2A_1B_1+A_2B_0.
\]
Sum over axial displacements and add the central unit to form $w$. Use the split sources of section 7.4.1 in (8). The smallest right-minus-left slack on each section, rounded down after multiplication by $10^{12}$, is $(842701,236489,250685,251610,262649)$ for parity zero and $(193195,210000,275345,36771,6957)$ for parity one. For example the central even normal has right side $d_4 w_0+2c_4(u_{0,1}+u_{1,0}-2h^0_{0,0})$.

The exact circle rows of $10^{12}w$ needed in these checks are

| Axial distance | Circle distances 0, 1, 2 |
|---:|---|
| 0 | (1021403909240,7457195184,3873882678) |
| 1 | (8082879417,4583008077,3376724217) |
| 2 | (2593912165,1958724259,1658393913) |
| 3 | (833052646,721780244,662609082) |
| 4 | (257380897,239917880,228747784) |
| 5 | (53038143,51225445,49930907) |

Each entry results from the three displayed products. The first-visit scalar only needs the axial total $w_{t,0}+2w_{t,1}+w_{t,2}$.

Take first-visit numerators $n=(185230,60832,15750,3768,868,191)$ and $p=(1000000,161774,29360,5817,1216,252)$. At section zero test its normal. At each next section test its normal and rung. The slacks in the same units are $(137138,625406,644659,964571,587356,359922,510163,879873,982988,534884,44219)$. For example, at the last rung the next section is zero. On denominator $10^{13}$ the right side less the left side is
\[
(2\cdot1318129+4\cdot169932)191+2\cdot169932\cdot868+1309282\cdot1216-252\cdot10^7
=633353326+295001952+1592086912-2520000000=442190 .
\]
The scalar $d_4\sum w_{t,i}n_t$, with the denominator restored to $n$, is at least $25764867/10^9$. Multiply the two reward rows by $(I-C)^{-1}$ as in section 7.3. Upper masses before pinning have numerators $(304351,51449)$, and the saved masses have lower numerators $(41282,40348)$. With $(H,B)=(295650,16609)/1000000$ the two scalar tests $U_\nu[1+H(H+4B)]-\mathrm{gain}_\nu\le\mathrm{cap}_\nu$ both hold.

Use $Z=302887/1000000$ and $d_{\rm far}=833/1000000$. The pin has $z=0$. Sites beyond these near rows receive the far values.

| Axial distance | Circle distances | $z$ numerators | $d$ numerators |
|---:|---|---|---|
| 0 | 1,2 | 258531,287946 | 358,619 |
| 1 | 0,1,2 | 258974,288089,295146 | 478,608,765 |
| 2 | 0,1,2 | 294723,298437,299811 | 783,803,823 |
| 3 | 0,1,2 | 301035,301548,301828 | 829,831,833 |
| 4 | 0,1 | 302423,302540 | 833,833 |
| 5 | 0 | 302800 | 833 |

For (14a), the triples $(c_j,\sum(c_v-e_{jv})_+,T_j+R_j)$ in this order, including the far row, are $(4,10,34),\ (8,12,36),\ (6,10,32),\ (8,10,40),\ (10,14,44),\ (10,16,46),\ (10,18,50),\ (10,20,54),\ (10,20,60),\ (10,20,62),\ (10,20,64),\ (10,20,64),\ (10,20,64),\ (10,20,64),\ (10,20,64)$. The convolution deficits in (14b), on denominator $10^{12}$, have numerators $15783692556,8187306914,17050497763,9623751750,7051030034,5426765351,4063179197,3422074785,1734608497,1491575733,1351483038,537213344,486825732,116574157,0$. A zero far deficit is allowed by positivity.

Each credit lies below (14a). In (14b) the left-minus-right slacks at the displayed sites, then the far row, are at least $(206493,525277,86311,305706,916029,820807,321377,761144,353145,966973,456448,488962,564544,407479,252306)$ in units of $10^{-12}$. The far row has zero deficit and neighbour term $4T_{44}(Z+d_{\rm far})$. At $(0,1)$ the three free neighbours are $(0,2),(1,1),(-1,1)$ and all have degree four. Every free $z$ exceeds $1/4$. Formula (12) gives $q_{\rm bulk}=\frac{176085443407}{176087500000}$. At $N=2^{31}$, (7a) gives $\frac{1021047}{132808441856}$. Subtracting both fractions from one leaves

\[\frac{2916853070295519}{730809578291200000000}>0.\]

These finite tests use sums and products of the listed rationals. The circle multiplication supplies the entries at either sign of each axial section. [Exact arithmetic](../ym4d-strong-planar/split_certificate.py) · [Rational data](../ym4d-strong-planar/split_witness.json) · [Lean tests](../ym4d-strong-planar/SplitTests.lean)

The same witness gives a smaller square at $s_1=0.52$. Put $\xi=s_1/b$. For every physical $s\le s_1$ the direct field prices of the row can be multiplied by $\xi$: keep the susceptibility bound proved at $b$ and change the staple field by at most $s_1$ times its incoming chord. The through-leaf estimate of section 2.3 also holds at the endpoint $s_1$, giving its factor $\xi^2$. Decompose the positive response histories before taking total masses. Their first retained child site costs $d_4$ and is a normal. The only root history with one paid site costs at most $p_3$, since each of the two marked sources neighbours the pin. Every other history has at least two paid steps, including a lift or a new source after any child return. The positive simple root sums used in (14b) obey this split. Consequently one can replace the four inputs of (12) by
\[
 H_1=\xi^2H+(\xi-\xi^2)d_4,\quad B_1=\xi^2 B,\qquad
 u_1=\xi^2u+(\xi-\xi^2)p_3,\quad a_1=\xi^2a+(\xi-\xi^2)p_3 .
\]
The listed fractions give $1\le2a_1/u_1\le3$. At $N=2^{24}$, the bulk bound and the boundary loss $16368/N$ give the strict test
\[
1-\frac{8053429797204333761421436}{8061904854217562981126875}
 -\frac{1023}{1048576}
 =\frac{639412716839275352157611739}{8453519944416035320498094080000}>0 .
\]
Thus the square at $0.52$ fits in two periods of at least $2^{24}+2$, with the other two at least six. Section 6 gives the fixed-sign extension and the untwisted transfer scope.

### 7.5. Source deletion in the child

The child front is the Cartesian product of the axial line with the wheel on four rim vertices and a hub. The hub is the parent rung. The hub at section zero is pinned. The proof of section 4.1 also applies here, with the following change. At a source $j$ take an independent subset of $m$ free neighbours and eliminate only that subset. A return to $j$ in the retained comparison can arrive directly or through a leaf. The multiplier on the ordinary return is at most $(1-mx^2)J$, with $J=\max(A_m,C_m)$. Consequently a true marginal field price is at most
\[
   {xA_m\over 1-J(f-mx^2)},\qquad f=1-1/G_{jj}.
\]
A spin with no free neighbour costs $x$.

There are only two types of source. For each, let $U$ bound its full ordinary diagonal. The witness puts the axial coordinate on a short cycle and supplies an upper solution of $u\ge\delta_j+xAu$. Projection of ordinary walks onto the cycle gives the claimed upper bound $U=u_j$ on the line. If the surviving incident directions form $S$, count the full first-return paths of lengths $2$ through $k$ whose first or last edge lies outside $S$. Call their sum $L_S$. All such paths are lost. Thus $f\le1-1/U-L_S$. The kernel test enumerates just these short paths and tests a displayed independent subset for each mask. Choose rational arrival prices $p_S$ above the fraction and monotone under inclusion of $S$. This last condition deals with earlier deleted sites that the finite calculation forgets.

Keep the last $m_0$ sites of a simple path in order. On reaching $j$, retain only the neighbours outside this suffix and the physical pin. Multiply by $p_S$, then append $j$ and remove the oldest site if needed. This counts a larger set of paths than the source-first coupling. Without the physical pin there are finitely many states up to axial translation. For a terminal of type $\nu$ (normal or rung) let $Q_\nu$ be the remaining mass from a given state. Its equation is
\[
 Q_\nu=p_S\bigl(\mathbf1_{\nu(j)=\nu}+\sum_{\rm allowed}Q_\nu'\bigr).
\]
The data give a lower and upper solution and verify that each transition row sum is below one. Write $U_N,U_P$ for the two upper values at a fresh normal source. The Python generator uses axial and angular reflections. The Lean tests reconstruct the suffix at the actual vertex before they check its neighbour list.

To keep the pin saving, compare the homogeneous and pinned walks from the same state. If the current site is the pin, all its remaining homogeneous mass is lost. Else let $p$ and $a$ be the homogeneous and pinned arrival prices. A lower estimate of the lost mass is $(p-a)$ times the homogeneous lower terminal-plus-continuation value, plus $a$ times the lower savings from the next states. A forbidden jump onto the hub loses the whole homogeneous continuation from there. Iterate this nonnegative recursion for a finite depth, starting with zero away from the hub. It gives $\Delta_\nu(t)$ for a fresh normal input at section $t$. Rotation of the rim makes this value independent of the normal label.

Let $K$ be the full pinned path-response matrix. A child field input has normal distribution $w=\delta+h*(h+\bar b)$. Rungs have no external source. Seek a fixed point $(h,b)=K w$. A compact lower table $L$ is required to fit below this map on itself and within mass caps $H,B$. The lower test may keep only paths of bounded length in an axial window. Let $w^-$ be the field distribution evaluated on $L$. Since $\sum w\le1+H(H+4B)$, the two further tests are
\[
   H\ge U_N[1+H(H+4B)]-\sum_{t,i}w^-_{t,i}\Delta_N(t),\qquad
   B\ge U_P[1+H(H+4B)]-\sum_{t,i}w^-_{t,i}\Delta_P(t).
\]
Starting the increasing iteration at $L$ constructs an upper response with precisely the needed mass caps and lower profile, as in (9). Section 7.1 gives the root and (12) gives the outer test. In an open square one may intersect each marginal bound with its actual ordinary diagonal before using the last-departure expansion from section 4.1. This supplies the same finite error (7) even on rows near a physical side.



### 7.6. Price a site with its actual deleted neighbours

Use the normal row or the wheel row. Let $A$ be its adjacency and $G=(I-xA)^{-1}$. These are ordinary positive walk weights, with $6x<1$. Put $D$ for the full graph, $j$ for the current site, and $J$ for a finite set of earlier sites, including the physical pin when it is close. For any nonnegative rational vector $\alpha$ on $J$,
\[
 G_{D\setminus J}(j,j)\ \le\
 G(j,j)-2\sum_{v\in J}\alpha_vG(v,j)
        +\sum_{u,v\in J}\alpha_u\alpha_vG(u,v).                              \tag{15}
\]
To prove this, minimize the positive quadratic form of $G$ at $e_j-\sum_{v\in J}\alpha_v e_v$. Its unrestricted minimum is the Schur complement of $G_{JJ}$. Block inversion of $I-xA$ identifies this minimum with the resolvent diagonal on $D\setminus J$. The identity follows first on finite intervals and then by convergence of the bounded walk sums. Any trial vector gives (15).

The witness supplies lower Green entries on an open axial interval, extended by zero, and upper entries on an axial cycle. The lower table is below $\delta+xA$ applied to it. The upper table is above this map on the cycle. Projection sends each infinite walk into one cyclic walk with its steps preserved, possibly identifying more terminal sites. Therefore lower entries in the negative term and upper entries in the positive terms give a rational upper $U$ in (15). The trial vector has denominator $10^9$. Its choice has no bearing on the inequality. The search estimates first-hit weights to choose a short vector.

At $j$ choose an independent set of $m$ remaining neighbours. Take $A_m$ for the direct coefficient and the maximum of the through-coefficients for at most $m$ leaves, also including one. In the wheel take their maximum with $A_m$ to cover direct retained returns. In the normal row choose all remaining neighbours. Formula (6d), with $1-1/U-mx^2$ for the first-return remainder, gives the price. This also bounds every further deletion. Indeed each newly removed chosen neighbour erases its own two-edge return, so the remainder after subtracting the surviving immediate returns can only decrease. Taking at most $m$ leaves does not increase the upper coefficients. At an isolated site use $x$. One may forget remote sites in $J$. At a known pin one may take the smaller of the estimates with and without it. At the root also take the smaller degree estimate from (6a). These minima price the same scalar field response before coupling the remaining spins.

For the higher-dimensional table the row state records the last few visited sites. The homogeneous weights give lower and upper equations for its two terminal types. The pinned child uses the saving equation of section 7.5. There is another exact check of the compact lower profile. On the axial window, let $F_s$ be a nonnegative trial flow into each retained history state, before charging its marginal price. Require $F_s$ to lie below the fresh input plus the incoming paid flows. To see that this bounds the true response from below, iterate the affine map. The finite transition matrix has column sums below one, by the homogeneous state tests. Multiplying the flow at each state by its price and summing at each terminal must dominate the displayed lower profile. The independent checker uses this test and one-step lower inequalities for the stopped savings. It checks the actual geometric successors and predecessors, including the fixed pin. The generator instead sums truncated forward paths and iterates the stopped recursion. The physical correction is (7a).

## A lower bound on the response sums used here

**PROVED for the following rules.** On sufficiently large squares the two-weight outer test fails at $s\ge11/20=0.55$ if the comparison uses these pins, starts a fresh row response after each child return, and counts every simple path in a row at a price of at least $x=s/4$ per visited spin. The source-first upper walks of sections 7.5–7.6 have this property. An alternating-star upper walk also qualifies when each direct price is at least $x$ and each two-step price at least $x^2$. The refined two-leaf rule in section 2.3 can price a crossing below $x^2$. The floor assumption must be checked separately for such a rule. Other pins, shapes and joint prices need their own test. The proof uses only paths of finite length.

Take $x=11/80$ below. In a child keep first the paths that stay on the normal graph, a four-cycle times a line. The counts at lengths zero through four are $1,4,12,36,98$. At length four, eight of the 108 paths without an immediate reversal close an axial square, and two close the four-cycle. At length five there are at least $3(98)-4(10)=254$. The only additional forbidden neighbour after four edges is the site at step one. From each first step there are at most ten three-edge detours to a neighbour of that site. Every such five-edge path has at least one free neighbour, since the earlier sites of opposite parity number only three. Thus the normal mass from every normal source is at least
\[
 L=x+4x^2+12x^3+36x^4+98x^5+254x^6+254x^7>0.26395 .
\]

From a source at axial section zero keep a normal prefix, then take its rung at a nonzero section. The numbers of one- through four-edge normal prefixes ending outside section zero are at least $2,10,30,86$. For length three, just two paths stay on the circle and four take opposite axial moves separated by a circular move and end at section zero. For length four the only possible terminal in section zero is opposite the start. At most twelve paths end there, as counted below. After taking the rung, one may also continue outwards along the rung line. These disjoint paths give a rung mass
\[
 B_0=2x^3+12x^4+42x^5+128x^6>0.01241 .
\]
From any secondary source there is a rung cost at least $2x^3$. A source at another section can go to its own rung at cost $x^2\ge2x^3$. With $V=H(H+4B)$ for the mass of the secondary sources, $H\ge L(1+V)$ and $B\ge B_0+2x^3 V$. Starting at $H>0.26395,\ B>0.01241$, substitution gives successively the lower pairs $(0.2857,0.01283)$, $(0.2893,0.01290)$ and $(0.2899,0.01292)$. Thus $V>0.0990$.

Here are the displacement counts needed at the missing root normal. In $n=1,2,3,4,5,6$ edges the numbers of simple normal paths to any specified nonzero displacement are at most $1,2,10,12,48,192$. For length three, expansion of the ordinary axial-plus-circular adjacency cube gives at most ten. At length four, let $A$ denote adjacency. Paths without an immediate reversal have matrix $A^4-10A^2+12I$, by removing reversals in the four-regular graph. At a distinct terminal they are already simple. At distance two the three displacement types $(2,0),(1,1),(0,2)$ give $16-10,\ 28-20,\ 32-20$ respectively. At distance four the largest count is $\binom42\,2=12$. Summing over at most four penultimate sites twice gives 48 and 192. No simple positive-length path ends at its start.

Suppose a fresh child starts from a free root normal. Only one displacement is forbidden on its return. For the normal part of its first response this leaves at least
\[
 L_* =x+3x^2+10x^3+26x^4+86x^5+206x^6+62x^7>0.2351.
\]
The chosen rung paths end at $t\ne0$ and come in reflected pairs, hence no one rung accounts for more than half their total mass. Each rung feeds four normals. The fresh sources return at least $7B_0/2$ additional mass to free normals. For a secondary source the excluded displacement might be zero. At most $x$ of the counted normal mass is then lost. At nonzero displacement the six displayed upper counts give a loss smaller than $2x^2<x$. Every secondary rung reaches at least three free sites. The child return mass to free root normals is consequently at least
\[
 M=L_*+7B_0/2+(L-x+6x^3)V>0.2925 .
\]

Every free site of the pinned root has at least $1,3,9,24,62,98$ simple paths of lengths zero through five. To check the first four counts, a neighbour of the pin loses at most three of 27 three-edge continuations by reaching the pin. These three are the possible detours around a square or the circle. An even site away from the even pin has at least ten two-edge paths and thirty three-edge paths. An odd non-neighbour has twelve two-edge paths and at least twenty-four three-edge paths. For length four start with the 98 full paths. From a neighbour, first hits at steps one and three lose at most $27+3(3)$ paths. From an even site first hits at steps two and four lose at most $2(9)+12$. From an odd non-neighbour first hits at step three lose at most $10(3)$. Thus the even starts have at least 68 four-edge paths, each with at least two continuations since an even end cannot meet the even pin. For an odd start there are at least $3(62)$ continuations before deducting other forbidden neighbours. At most $4(10)$ end next to their step-one site. At most $4(12)$ end next to the pin, by the displacement count. This leaves 98. In particular the root response before further child launches is at least
\[
 U=x+3x^2+9x^3+24x^4+62x^5+98x^6>0.22990.
\]

Let $Z$ be the infimum of the response over free root normals. Each terminal normal can launch two further children, so $Z\ge U(1+2MZ)$. Since $0.22990/(1-2(0.22990)(0.2925))>0.2655$, formula (12) with the actual costs is at least $[2(0.2655)(1+0.2899)+8(0.2655)(0.01292)]/(1-0.2899)>1$. Minimization over the two directional weights gives this same formula. Any divergence also fails the test. The strict inequality comes from finitely many iterations and positive paths. They fit at a fraction tending to one of the marked events as $N$ grows. This proves failure on sufficiently large open squares. The obstruction for the whole family remains the cited CA-FAIL bound.

### Count simple paths that use a free rung

**PROVED counting bounds for the same reset and price rules.** At a vertex of the normal cylinder there are at most 60 oriented simple circuits of length six. A contractible lift has perimeter six in the square lattice, hence is a $1\times2$ rectangle. These give 24 oriented paths. A winding lift has four circle steps of one sign and two opposite axial steps. In cyclic order the latter have one, two or three circle steps between them on each side. Choose the circle sign, the position of the positive axial step and one of those three separations. This gives at most $2\cdot6\cdot3=36$. A walk wholly on the circle cannot be simple for six edges. Thus at most 60 simple five-edge paths end next to their start. Of the $3(254)$ extensions of five-edge paths without immediate reversal, at most $12(10)$ reach the site at step two and at most 60 reach their start. At least 582 normal paths of length six remain. At length five the only terminals in section zero are the two circle neighbours, so at least $254-60=194$ paths end off that section. They can take its free rung. Together with one more outward rung step from the earlier counts this raises $B_0$ by $(194+128)x^7$.

There are additional child paths with a normal terminal. At entry section zero, take an axial step, its rung, and one of the three other normals. There are six such three-edge paths. Extend by a free normal step. After either axial sign there are respectively three, three and four choices according as the new angle is one, three or two. This gives 20 paths with four edges. There are eight more through two consecutive outward rungs. Another 26 first take two normal steps, then the rung, then a free normal. The cases circle then axial, twice outward axial, or axial then circle give $12,6,8$. The last case excludes both earlier normals in the terminal section. Thus there are 54 four-edge paths. Only six end on section zero. A three-edge normal prefix ending off section zero also allows its rung and at least one unused normal: at most three normals in its terminal section have been visited. This supplies 30 five-edge paths. For a source already off section zero, its own rung followed by a different normal gives $3x^3$, which exceeds $6x^4+54x^5+30x^6$ at the price below.

For a fresh return with one forbidden displacement, the six shortest extra paths have distinct ends, so at least five remain. The 48 noncentral ends at the next length come in reflected pairs. A forbidden noncentral end removes at most half and leaves all six central ends. A forbidden central end leaves all 48 noncentral ends. At the following length reflection leaves at least 15. For a secondary source the normal-only sum, less $x$, still gives a lower bound after one displacement is excluded.

At the pinned root every even start has at least $2(68)=136$ five-edge paths. Its four-edge ends are even, so at most two odd neighbours were visited. For an odd non-neighbour at least $3(68)-4(10)-4(12)=116$ survive. For an odd neighbour at least $3(62)-3(10)-28=128$ survive: the other neighbours of the pin receive at most $12+8+8$ four-edge paths by the displacement counts above. An odd start ends on an even vertex after five edges and has a free continuation. An even-start path can be trapped at its fifth step only if its end is next to its start. The six-cycle count loses at most 60, so at least $136-60=76$ six-edge paths remain for any start.

Use $L_0$ for the earlier normal-only $L$ with final coefficient 582 in place of 254. Use $B_1=B_0+322x^7$ and $L_1=L_0+6x^4+54x^5+30x^6$. In the earlier $L_*$ replace 62 by 390 and add $5x^4+30x^5+15x^6$, giving $K_1$. In $U$ replace $98x^6$ by $116x^6+76x^7$, giving $U_1$. The same positive recursion and one-displacement argument now give
\[
 H\ge L_1(1+V),\quad B\ge B_1+2x^3V,\quad V=H(H+4B),\qquad
 M\ge K_1+7B_1/2+(L_0-x+6x^3)V,\quad Z\ge U_1(1+2MZ).
\]

At $x=2733/20000$ the first values $L_0,L_1,B_1,K_1$ exceed $(261357,266217,12408,236309)/10^6$. Starting with $(266217,12408)/10^6$, four substitutions give lower pairs $(288602,12837)$, $(292336,12909)$, $(292987,12921)$ and $(293101,12924)$ on the same denominator. Substitution in the last two inequalities gives $V>0.10106$, $M>0.29389$ and $U_1>0.22778$. Thus $Z>0.26298$ and
\[
 \frac{2(0.26298)(1+0.293101)+8(0.26298)(0.012924)}
 {1-0.293101}>1.0004 .
\]
This proves failure on sufficiently large squares for every $s\ge2733/5000=0.5466$ under the stated path floor and reset rule. The proof needs only a finite number of child and root launches, since the last inequality is strict. [Rational checks](../ym4d-strong-planar/PathFloor.lean)

## 8. Readings in the other models

- **U(1), PROVED.** At zero field $\operatorname{Var}(\cos\phi)=1/2$, so the $S^3$ field price used in section 2 already fails there. A smaller interval follows from the old square. For the circle von Mises law put $a_1(r)=I_1(r)/(rI_0(r))$. The covariance matrix of $U$ has eigenvalues $a_1(r)$ and $a_1(r)+ra'_1(r)$. Both are at most $1/2$ by the corrected circle part of Lemma B. For any chord-1-Lipschitz $f$ and an independent copy $U'$, $\operatorname{Var} f\le\mathbb E|U-U'|^2/2\le1$. Cauchy–Schwarz therefore gives field price at most $1/\sqrt2$. The ordinary square of row 1854 applies through the included bare circle coupling $b_*/(2\sqrt2)$, with two periods at least $2^{72}+2$ and the others at least six. Fixed plaquette phases act as rotations. Section 6 gives the mixed-block extension on all periods at least six. The circle estimate is only a strong-coupling comparison. [Circle series correction](gap-strong-edge-neon-check-opus.md)
- **5D SU(2), PROVED.** A link now meets eight plaquettes. Its conditional field still has price $1/4$. The elementary one-link comparison has total influence at most $24b/4=6b$. It passes for $b<1/6$ on rectangular tori with all periods at least six and fixed centre signs. A plane now has six signed normals. Their perpendicularity graph is $K_{2,2,2}$ and contains triangles. The alternating independent set used to obtain (8) in 4D does not partition this graph into two independent sets. The four-normal certificate supplies no 5D edge at the 4D coupling.
- **K7, PROVED.** For the mixed fundamental–adjoint action, realize three staples $+I$ and three $-I$ by taking the distinct parallel links in the six neighbouring plaquettes with these signs and setting the connectors to the identity. The fundamental field then vanishes for every $\beta_F$. With $\beta_A=9/10$ the conditional density is proportional to $\exp((36/5)u_1^2)$ on $S^3$. Its $u_1$ mean is zero and its variance exceeds $1/4$, since the strictly increasing tilt of $u_1^2$ raises its mean. This boundary is available at the benchmark $(3/2,9/10)$ itself. Check 1871 also gives a value above $3/4$ for this law. Thus the linear-field input fails there. Near the origin the coarse one-link price $|\beta_F|+8|\beta_A|/3$ from row 1843 still gives the old planar comparison when it is at most $b_*/4$, on the same two-long-period tori as in the U(1) reading. [Coarse mixed price](gap-strong-edge-astra62.md) · [K7 conditional](gap-strong-edge-neon-check-opus.md)

**GUESSED.** The value near $0.94$ in the prompt is an estimate for ordering of the embedded 3D O(4) magnet. The CA-FAIL proof uses $4G_3$. The reverse certificate near $0.50212$ concerns the previous one-link decomposition of a square. Equations (5) and (8) change that decomposition. The proved $0.5466$ obstruction applies to the stated reset and path rules. A bound below $0.94$ for all planar criteria remains open.


## 9. Certificate and trusted base

**PROVED, written arithmetic.** The scalar comparison reaches $0.513$. Section 7.4 gives $0.51718$ with seven child rows, five first-visit rows and six root classes. Section 7.4.2 gives $0.52021$ with two short axial tables. Its inequalities and their rational inputs are in the text. The special-function bounds are the positive-series, Taylor and variance arguments of sections 2–2.3. The old comparison at $b_*$ has the kernel receipt of row 1854. [Scalar arithmetic](../ym4d-strong-planar/local_certificate.py) · [Short arithmetic](../ym4d-strong-planar/short_certificate.py) · [Sharper arithmetic](../ym4d-strong-planar/split_certificate.py) · [Leaf inequalities](../ym4d-strong-planar/LeafBounds.lean)

**ARGUED, gap (computation specified, not yet formally checked).** At $0.522704$ the larger witness passes exact rational tests with a square of side $2^{35}$. It remembers 7 child sites, uses 6 axial sections on either side for its lower profile and expands 13 root sites per simple path. Its bulk fraction is $17660893873630203027/17660910415000000000$ and its physical correction is $311829/580357455872$. Subtracting both from one gives the strictly positive fraction $7993600113691711809913/20018830150063882240000000000$. For this candidate the planar periods would have to be at least $2^{35}+2$, and the other two at least six. The sign and transfer distinctions of section 6 apply.

The Python generator sums truncated paths on the child window. A second calculation builds the directed predecessor flows and tests the stopped equations on 106391 labelled states. The rational checks use the two Green tables and a trial vector in (15). The final replay also emitted 18108 closed inequalities in 503 Lean parts, plus their data and import file. The timed calculation took 799.158 seconds and used 469,450,752 bytes of peak resident memory. The search used floating point only to propose table entries. All final inequalities use integers or fractions with explicit rounding. The input requests Lean kernel reduction with the core library and prints the axiom dependencies. There was no Lean executable in the authorized workspace or on the path. This point remains a candidate. [Witness](../ym4d-strong-planar/profile.json) · [Process receipt](../ym4d-strong-planar/receipt.txt) · [Diagonal bounds](../ym4d-strong-planar/gram.py) · [Independent row tests](../ym4d-strong-planar/Window.lean)

With six remembered child sites the trial at $0.522695$ gave $q_{\rm bulk}=35321961953535569831/35320720495000000000>1$ before the boundary correction. This rejects that table at that price. The proposed trusted base for the finite inequalities is the Lean kernel, its integer reduction and the imported core declarations. The supplied inputs request no native evaluator. The analytic coupling and transfer steps are written mathematics.

The window run used $N=2^{36}$. Its row and path bounds are independent of $N$. Substitution in (7a) gives $2^{35}$ as the smallest power of two passing the displayed bulk bound. The replay uses this smaller side.

**ARGUED, same kernel gap.** At the lower price $0.522696$, a shorter seven-site table passes on a smaller square. Its bulk cost is $137968275443427561/137978287773437500$. On side $2^{28}$ the boundary loss is $415803/6048186368$. The margin is $796162971742932874763/208629599797821440000000000>0$. The planar periods here are at least $2^{28}+2$, with the other two at least six. The fixed-sign and untwisted scopes in section 6 apply. The exact replay checked 106391 states and emitted 18074 kernel tests. [Smaller-square witness](../ym4d-strong-planar/profile-0522696.json)

The shared numeric lease was taken with the repository's `scripts/lab_ops.py numeric-lock` from a checkout root. On the sparse pinned checkout the two official dispatcher files were restored in a scratch clone of the same revision. Their blob IDs match the source checkout index. Each numerical job used one Python process with niceness 15 and one thread. From this checkout root set `code=.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-strong-planar`. The command `sh "$code/replay.sh" hand` checks the arithmetic of the written proofs. It ran here from lock acquisition through release. Use `sh "$code/replay.sh" python` for the large tables as well. In a sparse checkout the script makes a local shared scratch clone and uses the two lock modules identified by the checkout index. If the blobs are absent locally, it verifies the supplied copies against those IDs. With Lean on the path, `sh "$code/replay.sh" lean` emits the finite witness in a fresh scratch directory and checks each part with one kernel process. The default is the $0.522704$ table. Set `PLANAR_PROFILE="$code/profile-0522696.json"` in the command environment to select the smaller square. [Replay script](../ym4d-strong-planar/replay.sh)

## Ladder update

**PROVED by written argument.** The included bare strong edge advances from $b_*=0.502124603354\ldots$ to $52021/100000=0.52021$. The square side is $2^{31}$. The planar comparison needs two periods at least $2^{31}+2$ and the other two at least six. The mixed choice in section 6 covers every rectangular four-torus of periods at least six. The block test allows fixed centre signs. The transfer and large-box seed use the untwisted law. The larger exact-arithmetic candidate reaches $0.522704$ with the kernel check open. No cutoff calibration or band result follows.

RESULT: The proved bare 4D SU(2) Wilson edge is at least $0.52021$. The exact table reaches $0.522704$ pending a Lean kernel check. The $0.5466$ obstruction has the restricted scope above. Research text, no status.
