# TT315. A triangle of three ordinary Wilson assignments

31 December 2026 UTC. Working result with [exact controls](tensor315.py). Compare [L29 §1](lift29.md), [RC287 §1](sources287.md), [DT300 §§1–3](det300.md) and [CP314](sources314.md). All intermediate layers are integrated out. The test can work with vanishing one-trial success, at spatial side four times the observation period, using only kernels of half that period. The required interacting inequality remains open. Same model family, no independent verification or empirical input.

## 1. One table of true opposite rows

Use ordinary isotropic four-dimensional Wilson SU(2), Haar probability, positive-face cost $\beta(1-\operatorname{Tr} U_p/2)$, both spatial half actions, temporal links integrated and the full invariant row space at finite $\beta>0$ and periodic spatial side $s\ge4$. Put $R=T/\|T\|$ and $Z_b=\operatorname{Tr}R^b$. Take even $b\ge2$. Draw independent pairs $X_i=(x_i,z_i)$ from **separate period-$b$ circles**, with $z_i$ halfway around the circle from $x_i$. Their density relative to two Haar rows is $K(x,z)^2$ with $K=T^{b/2}/\sqrt{\operatorname{Tr}T^b}$. Write
$$
 W_{ij}=\frac{K(x_i,z_j)K(x_j,z_i)}{K(x_i,z_i)K(x_j,z_j)},\qquad
 U_{ij}=\frac{2W_{ij}}{1+W_{ij}^2},\qquad F_{ij}=\min(1,W_{ij}).
$$
Only the **raw** $T^{b/2}$ table on these rows is needed. Both pin normalizers, the Perron divisor and the trace cancel. In particular $F$ clips the square root of the assignment likelihood ratio. Define
$$
 p=E U_{12},\qquad t=E F_{12}F_{23}F_{31}.
$$
Then
$$
 \boxed{\quad p=\frac{Z_{2b}}{Z_b^2},\qquad
      \frac{t^2}{p^3}\le \frac{Z_{4b}}{Z_{2b}^2} .\quad}                  \tag{1}
$$
No conditioning on an early row. In the triangle the **same complete pair** is used on both incident edges. Redrawing the opposite row for each incidence changes the observable.

Indeed swapping $z_1,z_2$ has likelihood ratio $W_{12}^2$ and fixes $U_{12}$. Averaging yields $p=E W_{12}=\operatorname{Tr} K^4$. As in the single-background calculation of RC287,
$$
 E(W_{12}\mid X_1)=\frac{K^3(x_1,z_1)}{K(x_1,z_1)},\qquad
 t\le E W_{12} W_{13}=\operatorname{Tr}K^6
    \le\sqrt{\operatorname{Tr}K^4\operatorname{Tr}K^8}.
$$
The middle equality integrates two fresh completions at one root before squaring. The inequality preceding it drops the closing edge and removes both clips. The last step is Cauchy on the eigenvalues and gives (1). In particular $t\le p^{3/2}$. Keeping the closing edge in the actual read is what permits the sample bound below.

## 2. How many circles pay for the comparison

Let $\hat p,\hat t$ average over all unordered pairs and triples, respectively, from $n\ge3$ independent circles. At any fixed relative scale of error $\epsilon>0$ and fixed failure allowance $\eta>0$, we can achieve
$$
  |\hat p-p|\le\epsilon p,\qquad |\hat t-t|\le\epsilon p^{3/2}          \tag{2}
$$
at expected cost $O_{\epsilon,\eta}(p^{-1/2})$ circles and $O_{\epsilon,\eta}(p^{-1})$ kernel entries, even without a supplied $p$. This counts each entry once, excludes exact sampling and integration work and permits $O(n^3)$ scalar arithmetic on a table. Neither opposite rows of the same circle nor overlapping triangles are independent samples.

For fixed $n$ the variance of $\hat p/p$ or $\hat t/p^{3/2}$ is bounded by
$$
             C\sum_{j=1}^{k}(n\sqrt p)^{-j},\qquad
                    k=2\text{ or }3\text{ respectively}.             \tag{3}
$$
Two terms sharing exactly $j$ indices occur with fraction at most $C n^{-j}$, by choosing the common indices and then all new ones. Disjoint terms have covariance zero. Overlapping pairs cost $E U_{12}U_{13}\le4\operatorname{Tr}K^6\le4p^{3/2}$ or $E U_{12}^2\le p$ for one or two shared indices. Two triangles sharing only vertex 1 cost at most $t p$ by retaining the first triangle and just the edge between the two new vertices of the other triangle. Given the whole first triangle, this last edge has mean $E F\le E W=p$. When they share two vertices retain two disjoint edges, each joining a different common vertex to a different new one. The product costs at most $p^2$. With all three shared the cost is at most $t$. These are exactly the powers needed in (3).

For unknown $p$ try $n=4,8,16,\ldots$ with four fresh independent pair-average tables per size. Stop at the first $n$ with $n^2\hat p\ge A$ on **all four**. Before $n\sqrt p\ge H$ the total probability of stopping is at most $2H^2/A$ by Markov and geometric summation. Once $n\sqrt p\ge\sqrt{2A}$ a single table fails with probability $O(1/(n\sqrt p))$ by (3), so all four pass with probability at least $1-O(1/(n\sqrt p))$. For $n\sqrt p$ sufficiently large depending on $A$, proceeding to the next size thus has conditional probability below $1/8$. Geometric summation shows that the expected sum of squared sizes, including a fresh final table at the stopping size, is $O_A(1/p)$. The expected sum of sizes is $O_A(1/\sqrt p)$ by doubling. First choose $H$ large for Chebyshev in (3) on the fresh table, then $A$ large for early stopping. This proves (2). A strict margin requires charging both errors before taking the ratio. A finite simulation alone gives no Wilson theorem.

If each raw kernel entry has log error at most $\xi$, each of $F,U$ has multiplicative error within $e^{\pm4\xi}$ by the log derivatives. Thus the triangle mean costs at most $e^{\pm12\xi}$ and the squared normalized comparison at most $e^{\pm36\xi}$ at the true sampling law, uniformly even for rare successes. A separate sampling error must be paid if the draw law changes.

## 3. A lower bound even with the raw table

Consider an oracle for arbitrary strictly positive, positive semidefinite symmetric transfers with counting reference. It returns one independent opposite pair at a time and reveals every **raw** $T^{b/2}$ entry between observed states, including diagonals. It may even supply $p$. It does not evaluate an unobserved state, supply a normalized kernel or reveal interior paths. Uniform discrimination of fixed separated sides of the $79/100$ threshold in (1) needs order at least $p^{-1/2}$ expected draws on some instances. This is a comparison class, without a Wilson lower-cost assertion.

For integer $N\to\infty$ take $N^6$ ordinary labels and two distinguished labels. Set
$$
 A=D+N^{-16}{\bf1}{\bf1}^{\!*},\qquad T=A^{2/b}.
$$
Use diagonal $D=N^{-3}$ on ordinary labels. Use either $(N^{-1},N^{-1})$ on the two distinguished labels or $(u/N,N^{-3})$ there, $1\le u\le2$. As in DT300 §3 these transfers are strictly positive even after any positive fractional root. Indeed for $0<r<1$ integrate $A(A+vI)^{-1}$ against $v^{r-1}dv$ up to a positive constant by scalar substitution. The diagonal entries of the integrand are positive and the off-diagonals are positive by the rank-one inverse formula.

Uniformly in $u$, $\operatorname{Tr}A^2=1+O(N^{-2})$. The perturbation from $D$ has Hilbert–Schmidt norm $O(N^{-10})$, hence changes each trace of powers $2,4,6,8$ by $O(N^{-10})$ by telescoping, Hilbert–Schmidt Cauchy and bounded norms. In the two cases $N^4p$ tends respectively to $2$ and $u^4$ up to $o(1)$. By continuity choose $u_N\to 2^{1/4}$ so the two values of $p$ agree exactly. Further,
$$
 N^6 t\ \longrightarrow\ 2\quad\text{or}\quad 2^{3/2},
 \qquad \frac{t^2}{p^3}\ \longrightarrow\ \frac12\quad\text{or}\quad1 .
$$
For the upper use $\operatorname{Tr}K^6$. For the lower take all three pairs equal to $(i,i)$ for one distinguished label $i$, summing over both choices. All three clips equal one and these cases alone attain the limits. Also $Z_{4b}/Z_{2b}^2$ has the same two limits by the power traces. Every fixed-repetition test of [RA313](repeat313.md) instead has rejection tending to one since its probability of any success is at most $j p$ for $j$ trials.

A draw touches a distinguished label with probability $O(N^{-2})$ in either case. Given no such touch the two laws on the ordinary labels are identical, as are **all** raw table entries there. By coupling, a deterministic $o(N^2)$ budget has vanishing distinguishing advantage. For an expected $o(N^2)$ budget under both laws truncate at an intermediate deterministic $o(N^2)$ budget with vanishing overrun probability by Markov. This proves the stated order. The construction protects the visible raw entries, which need not agree in DT300's normalized Gram example.


## 4. Physical order and controls

Set $b/m\to B\in(0,\infty)$ for inverse spacing $m$, take $M=2b$, $s=2M$ and keep one coupling per cutoff for the changes of side. Require the **unproved** inequality
$$
                t^2\ge (79/100)p^3                                  \tag{4}
$$
on these boxes. By (1), [SD311 (1)](drift311.md) and [UD311 §1](unique311.md) on their working inputs, (4) would give [GA30.5](activation30.md#limits-and-discrimination) at sufficiently large fixed logarithmic coefficient with $\delta=0$ and, on every cube of side $l\ge 2M$, every centered initial vector and integer $w,h\ge0$,
$$
 \|R_l^{w+h}v\|\le e^{-c h/M}\|R_l^w v\|.
$$
There is no visibility threshold after the first wait. Take stationary time, then infinite spatial side at fixed cutoff, then the matched limit with convergent means and positive-delay translated Grams on a total space containing constants with strongly continuous translations. Compare two positive delays and let the earlier one decrease to zero. The resulting conditional statement is a simple vacuum and lower edge at least $c/(2B)$. No interacting matching theorem or physical lower bound is supplied here.

* The even massless Bose comparison of SD311 §6 has $Z_M-1=u>.126$ and largest excited weight below $.003$ at this very aspect. Thus $(1+.003u)/(1+u)^2<.79$, excluding (4) for **every** positive realization. The runner recomputes the finite-shell lower on $u$ by rational downward rounding of exponential weights.
* An extra sign of retention tending to one over $b$ cuts the true right side of (1) to at most $1/2+o(1)$, even for vanishing stationary mass. A balanced bit alone of fixed positive physical rate has $W\to1$ in the long fixed-physical-duration limit after refinement and passes for sufficiently large $B$. On the slow bit redrawing both pins at every repetition would force sixteen-rejection probability towards $2^{-16}$, missing the surviving state.
* If an early row is retained and exchanged as in [ES314 (1)](short314.md), the score law changes. Its small success upper alone cannot decide (4), which is relative to $p^{3/2}$. Replacing either the raw table or its sampling law by a product of unconditioned short pieces is unjustified.

## 5. Method comparisons and decision

Targeted main and open-PR searches for Wilson triangle overlap midpoint, Wilson triangle transfer cycle U statistic and Wilson pressure adaptive triangle gave no hits. [Maciej Skórski §4.1, deletion sensitivity, and §4.2, raised atom](https://www.paperpeel.com/paper/2610.28581) via the text mirror of arXiv:2610.28581 control collisions of identical labels. Here no such partition exists. The overlap bounds in §2 use the closing edge instead, and the two examples in §3 match all visible ordinary raw entries while changing the heavy labels.

The targeted primary readings below continue [the OpenAI](reading-openai.md) and [the separate Alpöge](reading-alpoge.md) records. The calculations here are direct. No arithmetic theorem, novelty claim, full audit or independent Lean replay.

* OpenAI's [Euclidean wire example and sum bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L68-L138) distinguish one shared triangle label and three edge labels. Here fixing one complete vertex and resampling the other two is precisely what gives the sixth trace power. The [arithmetic minor proof](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L456-L530) selects a small-error identity block and compares the size of its surviving minor to divisibility. Our ordinary subtable can be identical in both examples. Its rank alone misses the distinguished labels.
* In [adelic blocked comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L560-L675) inner maps respect the earlier blocks and their accuracy pays the outer losses. The [simultaneous argument](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L926-L1011) applies two wire bounds at compatible entries to halve an off-diagonal coefficient. [The Dedekind proof](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6065-L6187) uses clauses after lowering, facets before lowering and one unchanged sector while auxiliary rows vary. Here the same bounded object admits several estimates. Drop an edge at the mean, keep it at the second moment, using the original sampled table throughout. No compatible arithmetic heights are available.
* [Levent Alpöge, outline pp. 1 and 4, items 8–10, 12, 14–16](https://alpo.ge/remark.pdf#page=4) describes square-root depth of iterated theta lifts, multiplicity versus norm, level and divisibility costs, one Bessel period through a seesaw and averaging over characters. The square root in §2 comes from overlap counting. A table of $n$ circles has order $n^3$ triples but only order $n$ independent vertices. No lifting or divisibility input is justified for Wilson.
* For the December Alpöge–Anonymous–Claude work see the [archive](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Read [CP314 §3's corrected primary ranges](sources314.md) in the unofficial Deicyde mirror e4d4ff2f, without comparing bytes to the archive. M40988 and M29208 define the quartic cutoff and nonnegative shares. M56340 lines 191–255 pays all $k$ logarithmic charges together, M62381 lines 131–180 absorbs the logarithm power at the square-root scale, and M98999 separately charges the omitted tail and the displacement. In §2 full accounting requires both multiple-use terms in (3) and the preliminary scale read. Omitting the distinguished labels as a small probability tail could change the normalized answer by a constant.

**Decision.** Attack (4) on the marginalized half-period table at $s=4b$. The alternative [GR314](gram314.md) keeps two pins across conditional repetitions and requires $s=120b$. Direct SD311 at $s=2b$ remains separate. The price here is a relative estimate. The lower test can fail despite high purity. For raw half-period matrix with diagonal $11$ and off-diagonal $9$ on two labels, the runner gives $t^2/p^3<3/4$ but $Z_{4b}/Z_{2b}^2>999/1000$.
