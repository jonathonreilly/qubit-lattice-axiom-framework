# Row 2253. The short height step for one-wall stiffness on wide boxes

Source revision `f5e79c4f6df907586138c86494a3c358bea17838`. The target is the displayed inequality (S) for $H$ at **fixed spatial side**. The isotropic window remains open. Equation (8) gives a quantitative physical floor bound, and (M) is the first unproved estimate in the attempt at a decrement.

## GUIDE protocol fixed before any new simulation

- Use the flat-wall SU(2) Wilson ensemble of `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteg-shortstep/slab.c`, lines 1–7, 143–176. Use independent seeds for distinct chains and geometries. Each sweep is a heat-bath pass followed by an over-relaxation pass. The observable is the wall plaquette curvature minus its current susceptibility, averaged over the two walls, three directions and three generator components as in that code. The curvature term alone, in exact expectation, is an upper bound on $H$. Their measured difference estimates $H$ and gives neither a lower nor an upper bound. No statistical classification below proves an inequality.
- Take $s'=2$. At $d=1$ use $n=4,8,12$ and at $d=2$ use $n=8,12,16$. At each use $β=1.0,1.8,2.4$ and measure both heights at the same $n,β$. These include aspect $n/(2d)=2,4$, intermediate and larger aspects, and overlaps between the two height steps. The low coupling probes the lower part of the window, and the other two probe its interior. Report every pair, including noisy, out-of-window and overlapping pairs.
- For every distinct geometry and coupling use two seeds, each with 400 discarded and 2,000 measured sweeps from the identity. Use the 50 batch means per chain in the source (40 sweeps per batch). The central estimate is the mean of the two chain means. Use the larger of the pooled within-chain standard error of this mean and half the absolute difference of the chain means. This error is a diagnostic and can miss slow modes.
- Define $Δ=H(d)-H(2d)$ and $R=H(d)-0.05\min(H(d),1)-H(2d)$. Positive $R$ favors the trial decrement. Combine independent height errors in quadrature, using the Lipschitz constant 1 for the parent even at the kink. Classify a parent as in-window only when its entire estimated three-error interval is in $[0.05,3]$, as outside if disjoint, and as edge otherwise. For in-window parents label $R>3\,\mathrm{SE}$ favorable, $R<-3\,\mathrm{SE}$ adverse, and all other comparisons unresolved. Bounds on $H(2d)$ from above and $H(d)$ from below would favor a proof because $h-0.05\min(h,1)$ is increasing. A rigorous lower bound on the child and upper bound on the parent could rule out this trial constant at an admissible point.
- For the floor diagnostic at $β=2.0$, use $n=4,5,6$ and heights 8 and 16 at each side, 2,000 discarded and 20,000 measured sweeps per seed, two new seeds per point, 50 batches per chain. Set $Q_h=nH(h,n)/h$. Report $Q_8,Q_{16}$ and the difference for each $n$, with the same error convention. Call a pair compatible with a positive plateau only if both values exceed three errors and their difference has magnitude at most three combined errors. Compare adjacent sides by $Q_{16}(n)-Q_{16}(n+1)$, positive favoring a decreasing finite-height proxy, resolved beyond three errors. Neither finite height bounds $q_\infty$ without an additional theorem. A null signal does not establish a zero floor. Do not infer an exponential rate or a statement for every aspect from this grid.
- Use the older row only for context. Do not pool its data with these measurements or change the reading rules after looking at the new samples. No simulation or numerical fit is used as a proof step.

## GUIDE measurements

**PROVED (observable in the sampler).** For the lower wall and direction 1 put $P_x=U_0(0,x+\hat1)U_1(1,x)^{-1}U_0(0,x)^{-1}$. At zero source, differentiating the log integral and averaging the squared current projection over three orthogonal generators gives $H_d=(d/n^3)\mathbb E[\beta\sum_x\operatorname{Re}P_x-(\beta^2/3)|\sum_x\operatorname{Im}P_x|^2]$. The vector sum is taken before squaring. Wall reflection and cubic symmetry allow the six placements used in the code. The nonnegative squared term gives the direction of the contact upper bound in the protocol.

**CHECKED by the author for schedule and arithmetic.** Both seeds finished at all 36 parameter points. The 18 height comparisons share some estimates. The error beside Δ also applies to R under the fixed rule. Negative measurements near zero are retained. The measured parents admitted by the rule range from 0.1777 to 1.7869. Of the 18 pairs, 15 were in-window and favorable, and three had a parent below the window. The smallest measured in-window decrement was 0.1748 ± 0.0053 at $(d,n,β)=(1,12,1)$. The endpoints 0.05 and 3 were not sampled by an admitted parent.

| d | n | n/(2d) | β | H(d) | H(2d) | Δ | R | GUIDE |
|---:|---:|---:|---:|---:|---:|---:|---:|:---|
| 1 | 4 | 2 | 1.0 | 0.3046 ± 0.0025 | -0.0029 ± 0.0026 | 0.3075 ± 0.0036 | 0.2923 | favorable |
| 1 | 4 | 2 | 1.8 | 1.1757 ± 0.0018 | 0.6342 ± 0.0098 | 0.5416 ± 0.0099 | 0.4916 | favorable |
| 1 | 4 | 2 | 2.4 | 1.7869 ± 0.0018 | 1.3626 ± 0.0134 | 0.4243 ± 0.0136 | 0.3743 | favorable |
| 1 | 8 | 4 | 1.0 | 0.1996 ± 0.0019 | -0.0009 ± 0.0027 | 0.2005 ± 0.0033 | 0.1905 | favorable |
| 1 | 8 | 4 | 1.8 | 1.1177 ± 0.0012 | 0.5127 ± 0.0089 | 0.6051 ± 0.0090 | 0.5551 | favorable |
| 1 | 8 | 4 | 2.4 | 1.7357 ± 0.0014 | 1.2507 ± 0.0152 | 0.4850 ± 0.0152 | 0.4350 | favorable |
| 1 | 12 | 6 | 1.0 | 0.1777 ± 0.0017 | 0.0028 ± 0.0050 | 0.1748 ± 0.0053 | 0.1660 | favorable |
| 1 | 12 | 6 | 1.8 | 1.1021 ± 0.0023 | 0.4732 ± 0.0095 | 0.6289 ± 0.0097 | 0.5789 | favorable |
| 1 | 12 | 6 | 2.4 | 1.7184 ± 0.0015 | 1.2267 ± 0.0130 | 0.4917 ± 0.0131 | 0.4417 | favorable |
| 2 | 8 | 2 | 1.0 | -0.0009 ± 0.0027 | -0.0037 ± 0.0096 | 0.0028 ± 0.0100 | 0.0028 | outside |
| 2 | 8 | 2 | 1.8 | 0.5127 ± 0.0089 | -0.0050 ± 0.0217 | 0.5177 ± 0.0234 | 0.4921 | favorable |
| 2 | 8 | 2 | 2.4 | 1.2507 ± 0.0152 | 0.8393 ± 0.0357 | 0.4115 ± 0.0388 | 0.3615 | favorable |
| 2 | 12 | 3 | 1.0 | 0.0028 ± 0.0050 | 0.0019 ± 0.0096 | 0.0009 ± 0.0108 | 0.0008 | outside |
| 2 | 12 | 3 | 1.8 | 0.4732 ± 0.0095 | 0.0215 ± 0.0185 | 0.4517 ± 0.0208 | 0.4280 | favorable |
| 2 | 12 | 3 | 2.4 | 1.2267 ± 0.0130 | 0.7813 ± 0.0334 | 0.4454 ± 0.0359 | 0.3954 | favorable |
| 2 | 16 | 4 | 1.0 | -0.0019 ± 0.0025 | -0.0091 ± 0.0072 | 0.0072 ± 0.0076 | 0.0073 | outside |
| 2 | 16 | 4 | 1.8 | 0.4644 ± 0.0090 | 0.0032 ± 0.0441 | 0.4612 ± 0.0450 | 0.4380 | favorable |
| 2 | 16 | 4 | 2.4 | 1.2182 ± 0.0131 | 0.8054 ± 0.0274 | 0.4128 ± 0.0304 | 0.3628 | favorable |

| n | Q₈ | Q₁₆ | Q₈ − Q₁₆ | Positive plateau compatible |
|---:|---:|---:|---:|:---|
| 4 | 0.1265 ± 0.0073 | 0.1095 ± 0.0102 | 0.0170 ± 0.0126 | yes |
| 5 | 0.0429 ± 0.0146 | 0.0466 ± 0.0098 | -0.0037 ± 0.0176 | no |
| 6 | 0.0102 ± 0.0141 | 0.0158 ± 0.0135 | -0.0056 ± 0.0195 | no |

Q₁₆(4) − Q₁₆(5) = 0.0629 ± 0.0142 (resolved decrease).
Q₁₆(5) − Q₁₆(6) = 0.0308 ± 0.0167 (unresolved).

Only the $n=4$ data met the positive-plateau rule. The $n=5$ height-eight estimate missed the three-error threshold. At $n=6$ both heights were noise-limited. The finite-height proxy resolves one adjacent decrease. These measurements give no bound on the infinite-height limit or its change with $n$.

Reproduction uses `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteh-windowstep/run_guide.py`, `guide.jsonl` and `analyze_guide.py` in that directory. The compiler reported one warning about folding the inherited batch-array length to a constant. The process inherited nice level 15 and used one BLAS thread. The largest measured child RSS, including compilation, was 49,528,832 bytes. The two launcher setup errors (trying to raise an already positive nice value, then setting an unsupported data limit) happened before any samples. Only chain means and batch-derived standard errors were emitted by the inherited sampler. Its individual sweeps and batch means cannot be reanalysed from the JSON files. The corrected runner checks the maximum link and neighbour allocation from the grid. The initial primary launch skipped the repository preflight and numeric lock. A complete replay using both checks and the final runner reproduced every field of all 72 primary chain records by seed. Its maximum child RSS was 48,955,392 bytes. This was a reproducibility check of the same simulation.

### Prospective follow-up after the primary GUIDE

The primary run left the larger-side floor poorly resolved and used starting heights at most two. For a separate follow-up, take two new chains for each of the following points. At $d=3$, use $n=12,24$, both heights 3 and 6, and $β=2.0,3.5$, with 400 discarded and 2,000 measured sweeps per chain. For the floor use $β=2.0$, $n=5,6$, heights 8 and 16, with 2,000 discarded and 160,000 measured sweeps per chain. Apply the original three-error, batch, window and plateau rules to the new chains alone. Report the adjacent difference for 5 versus 6. These geometries and sample sizes were chosen after the primary results. The follow-up is reported separately.

**CHECKED by the author for schedule and arithmetic.** All 24 follow-up chains finished. The original rules give the following results.

| d | n | n/(2d) | β | H(d) | H(2d) | Δ | R | GUIDE |
|---:|---:|---:|---:|---:|---:|---:|---:|:---|
| 3 | 12 | 2 | 2.0 | 0.3103 ± 0.0192 | 0.0039 ± 0.0422 | 0.3064 ± 0.0464 | 0.2909 | favorable |
| 3 | 12 | 2 | 3.5 | 2.1717 ± 0.0413 | 1.8543 ± 0.1407 | 0.3175 ± 0.1467 | 0.2675 | unresolved |
| 3 | 24 | 4 | 2.0 | 0.2351 ± 0.0218 | -0.0119 ± 0.0402 | 0.2470 ± 0.0458 | 0.2352 | favorable |
| 3 | 24 | 4 | 3.5 | 2.1374 ± 0.0377 | 1.8707 ± 0.0921 | 0.2667 ± 0.0995 | 0.2167 | unresolved |

| n | Q₈ | Q₁₆ | Q₈ − Q₁₆ | Positive plateau compatible |
|---:|---:|---:|---:|:---|
| 5 | 0.0378 ± 0.0037 | 0.0329 ± 0.0038 | 0.0049 ± 0.0053 | yes |
| 6 | 0.0097 ± 0.0041 | 0.0090 ± 0.0040 | 0.0007 ± 0.0057 | no |

Q₁₆(5) − Q₁₆(6) = 0.0239 ± 0.0055 (resolved decrease).

The two $β=3.5$ estimates had positive decrements but fell below the three-error decision threshold. In the longer floor runs the height-16 proxy decreased from $n=5$ to $6$ by $0.0239\pm0.0055$. Both heights cleared the positive-plateau threshold at $n=5$. Neither cleared it at $n=6$. The two raw files are `guide.jsonl` and `followup.jsonl` in the row's script directory. The same scripts reproduce the follow-up with `--followup`. The runner resumes by seed. Passing a fresh directory via `--output-dir` replays a grid without altering its recorded data. The repository preflight passed for this batch, its numeric lock was acquired and released, and the measured maximum child RSS including compilation was 49,676,288 bytes.

## 1. The physical inequality and a fixed-thickness sufficient estimate

At sites $(t,x)$ with $0\le t\le d$ and $x\in(\mathbb Z/n\mathbb Z)^3$, fix the lower-wall direction-1 links to $e^{\theta X}$ for a unit imaginary quaternion $X$. All other lower-wall links and all far-wall spatial links equal 1, except when a far pin $z$ is specified. Integrate the product of $e^{\beta\operatorname{Re}U_p}$ over free links with normalized Haar measure, where $\operatorname{Re}U_p=\operatorname{tr}(U_p)/2$. Call the homogeneous partition function $Z_d(\theta)$.

**PROVED.** Write $H_d=(d/n^3)\partial_\theta^2[-\log Z_d(\theta)]|_0$, $q_d=nH_d/d$ and let $\varphi=n\theta$ be the total wall angle. Moving the twist to a seam by a Haar change of variables gives $q_d=-\partial_\varphi^2\log F_d(e^{\varphi X})|_0$. For $H_d>0$ the requested (S) is precisely

$$
 q_{s'd}\ \le\ \frac{q_d}{s'}\left[1-c\min(1,1/H_d)\right].                 \tag{1}
$$

Indeed $H_{s'd}=(s'd/n)q_{s'd}$. The charge formula in the brief omits $1/s'$. The primary GUIDE tests (S) for $H$ directly. For sewing we use a transfer kernel with half the spatial plaquette weight on each horizontal boundary. Two halves then supply the entire weight on the cut. If both subintegrals omit boundary plaquettes, their product needs the full cut weight. The flat source-wall factor is angle independent. **CITED** `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-shortstep-fable.md` lines 59–82 and 193–197, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-p4-band-carbon.md` lines 131–149. **CHECKED** in row 2082, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-p4-band-carbon-check-astra62.md` lines 18–29, and in row 2255, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkwallcharge-astra62.md` lines 11–20 and 139–153. The latter check is already present in the pinned tree.

**PROVED (a cut of fixed microscopic thickness).** Fix an integer $m\ge2$ and a coupling interval $I$. Let $q_{m,z}$ be the seam-angle curvature of one slab of height $m$ with arbitrary far pin $z$. If

$$
 \sup_{\beta\in I,\ n\ge3,\ z} q_{m,z}(n,\beta)\le B<\infty,                \tag{2}
$$

then (S) holds on $I$ with $s'=m$, $c=1/2$, and every $0<\varepsilon_0<h_1$ on choosing $A\ge\max(2,2B/\varepsilon_0)$. To prove this, cut the **child** of height $D=md$ at $m$, regardless of $d$. At $D=m$ take the far pin itself. At each pin the kernel has zero first derivative, since a constant conjugation at the source wall rotates $X$ while leaving the pin fixed. Sewing gives $q_D=\mathbb E q_{m,z}$. Therefore $H_D=(D/n)q_D\le B/A\le\varepsilon_0/2$. For $H_d\ge\varepsilon_0$, $H_d-\min(H_d,1)/2\ge H_d/2$. This proves the implication. It requires only an **upper** bound in (2), including for pins whose curvature is negative. Condition (2) is a sufficient condition that also controls children of parents outside the window. A proof of (S) could use less.

## 2. A transporter spin with exact constant-rotation symmetry

**PROVED.** In the cell of height $m$, transport all frames to the far wall along their temporal lines. Put $G_x(t)=U_0(t,x)\cdots U_0(m-1,x)$, $G_x(m)=1$, $T_x=G_x(0)$ and $B_{e,t}=G_x(t)^{-1}U_e(t)G_y(t)$ for $e=(x,y)$. The changes of variables are triangular Haar translations. Interior temporal frames integrate to one. With source bonds $A_e$ and far pin $z_e$, the two endpoints of each bond column are

$$
 B_{e,0}=T_x^{-1} A_e T_y,\qquad B_{e,m}=z_e .
$$

Up to angle-independent boundary factors, the remaining integral is over the spins $T$ and the bond variables $B_{e,1},\ldots,B_{e,m-1}$, with log weight

$$
 \beta\sum_e\sum_{t=0}^{m-1}\operatorname{Re}(B_{e,t}B_{e,t+1}^{-1})
       +\lambda V(B),\qquad
 V(B)=\beta\sum_{t=1}^{m-1}\sum_{p\ {\rm spatial}}\operatorname{Re}B_{p,t}.       \tag{3}
$$

Here $\lambda=1$ is the specified Wilson measure. Other values define an explicit comparison family with spatial coupling $\lambda\beta$ and time–space coupling $\beta$. Multiplying out the four original links gives the displayed temporal term. A spatial plaquette is conjugated at its basepoint and hence has the same real part. This is the reverse choice of reference wall to `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-wilsonsew-fable.md` lines 61–71.

At $A_e=1$, the action for every fixed set of $B$ is invariant under $T_x\mapsto aT_x$ with constant $a\in{\rm SU}(2)$. For a general site field $a_x$, the replacement $T_x\mapsto a_xT_x$ inserts $a_x^{-1}A_e a_y$ and leaves $V$ alone. It holds on every spatial cell, with prescribed spin pins transformed on its boundary. Thus an exposed transporter has exactly the constant rotation of a spin, even at full magnetic coupling. The noncommuting plaquettes are included in its **sampling law** in (3). For fixed $B$ the spin bonds are right-twisted nearest-neighbour O(4) bonds of strength $\beta$. A bound uniform over this fixed background alone loses all dependence on the height. The height enters through the distribution of $B$.

## 3. A proved short step with weak spatial plaquettes

**PROVED for the comparison family.** There are a fixed $m\ge2$, $\lambda_0>0$, $C<\infty$ and $0<\eta<1$ such that, for all $\beta\in[1,2]$, $n\ge3$, far pins $z$ and $0\le\lambda\le\lambda_0$,

$$
 q^{(\lambda)}_{m,z}\ \le\ C n^4\eta^{\,n-1}.                                 \tag{4}
$$

Consequently (S) holds in this family, for example on $[0.05,3]$ in $H$, for every qualifying $d,n$ and every $\beta\in[1,2]$. The proof also gives (5) below at **every** $\lambda\in[0,1]$. The smallness needed for (4) concerns the spatial plaquettes, so (4) does not count as the requested Wilson interval.

*Proof.* Normalize each time–space plaquette by $b_0=\int e^{\beta\operatorname{Re}g}\,dg$ and put $p(g)=e^{\beta\operatorname{Re}g}/b_0$. At $\lambda=0$ a column integrates exactly to $p^{*m}(T_x^{-1}A_eT_y z_e^{-1})$, where $*$ is Haar convolution. Uniformly on $[1,2]$, $p\ge a>0$ and $\|p\|_\infty\le b<\infty$, for example $a=e^{-4}, b=e^4$. Write $p=a+(1-a)p_1$ with $p_1$ a probability density. Convolution by $p$ on mean-zero functions contracts the sup norm by $1-a$. Hence $\|p^{*m}-1\|_\infty\le (b+1)(1-a)^{m-1}$. Take $\delta>0$ sufficiently small as specified below and then take $m$ so this norm is at most $\delta$ for the whole interval. Split the integrated bond into the constant $l=1-2\delta>0$ and the positive residual $r=p^{*m}-l\in[\delta,3\delta]$.

For each internal spatial plaquette, expand $e^{\lambda\beta\operatorname{Re}B_p}=e^{-\lambda\beta}(1+\xi_p)$ with $\xi_p=e^{\lambda\beta(1+\operatorname{Re}B_p)}-1\ge0$. A term chooses a set $M$ of marked plaquettes, including their time labels. Keep the bond columns incident to $M$. Every other column integrates exactly to $l+r$. Expand these factors, writing $E$ for the ordinary bonds on which $r$ is chosen. The result is a sum of nonnegative integrals. At zero source normalize these integrals to obtain a probability on $(M,E)$. Its projection on $M$ can also be sampled from the original fields by marking plaquettes independently with conditional probability $\xi_p/(1+\xi_p)\le b_\lambda=1-e^{-2\lambda\beta}$. Given $M$, the spins and the incident columns, ordinary marks on the other bonds are conditionally independent with probability $r/(l+r)\le a_o=3\delta/(1-\delta)$. Consequently the probability of any prescribed $k_o$ distinct ordinary marks and $j$ distinct plaquette marks together is at most $a_o^{k_o}b_\lambda^j$. This domination does not require the unconditional marks to be independent.

Form the spatial graph of the bonds in $E$ and the four sides of every plaquette in $M$. The only source-dependent factors are on its edges. If every cycle has zero winding in direction 1, the source $A_e=e^{\varphi X/n}$ on direction-1 bonds and $1$ otherwise has trivial holonomy on this graph. Path integration from one root of each component gives site frames which remove it from every occupied bond. Changing the integration variables $T_x$ by these frames proves the whole term is independent of $\varphi$, for every far pin.

For any other term, retain the variables of the incident columns. On such a column only its first bond depends on the source. Its negative second log derivative in the total angle is at most $\beta/n^2$. On an ordinary marked bond the same derivative is bounded above by $C_m/n^2$ because $r\ge\delta$ and its first two directional derivatives are bounded uniformly on the compact set of group arguments and couplings. Constant bonds cost zero. The marked plaquette factors themselves have no source. A sector with zero weight at $\lambda=0$ may be omitted. Applying $-w''/w=-(\log w)''-((\log w)')^2$ to the positive source-dependent factors together, integrating and using at most $n^3$ direction-1 bonds gives

$$
 q^{(\lambda)}_{m,z}\ \le\ C_m' n\,
       \mathbb P_{0,\lambda,z}\{\text{the marked graph has a cycle winding in direction 1}\}.
                                                                               \tag{5}
$$

Here the subscript $0$ denotes zero wall source. The first derivative of the total partition function is zero by global colour conjugation, which can send $X$ to $-X$. Possible zeros of the source-independent $\xi_p$ do not affect the differentiation.

A winding closed walk contains a simple cycle with nonzero winding, by splitting at repeated vertices and adding the winding numbers. Its length is at least $n$, so it contains a simple path of $k=n-1$ bonds. There are at most $n^3 6^k$ choices of that path. If $k_o$ of its bonds are ordinary marks, each remaining bond can name one of at most $4(m-1)$ incident plaquette marks. The named plaquettes must comprise at least $(k-k_o)/4$ distinct marks, because a plaquette has only four sides. Summing the preceding probability bound over assignments gives

$$
 \mathbb P_{0,\lambda,z}(\text{winding})
 \ \le\ n^3\big[6\{a_o+4(m-1)b_\lambda^{1/4}\}\big]^{n-1}.
$$

Choose $\delta$ small enough that $6a_o<1$, then $m$ as above. Since $\sup_{\beta\in[1,2]} b_\lambda\to0$ as $\lambda\downarrow0$, choose $\lambda_0>0$ so the bracket is at most some $\eta<1$. This proves (4). Its right side is bounded in $n$, and the cut in §1 applies at the same $\lambda$. All choices precede $n,d,z$. The argument is analytic and uses no finite enumeration. $\square$

**PROVED limitation of the winding probability estimate.** At $\lambda=1$ the mark domination uses $1-e^{-2\beta}$. Even a single incident plaquette choice per step with this bound to the power $1/4$ defeats the path sum at $\beta\ge1$. This is a defect of the upper estimate. A winding component is necessary for angle dependence, and its presence gives no lower bound on its curvature. The exact signed response below retains that distinction.

**PROVED (one explicit choice for the open test).** The following formulas fix $m$ and $\lambda_0$ in (M) without numerical thresholds. For the degree $\Delta=6$ of the spatial graph set

$$
 \delta=(1+12\Delta)^{-1},\qquad
 m=\left\lceil\log_2\big(4(1+\delta^{-1})\big)\right\rceil,\qquad D_*=4(m-1),
 \qquad
 \lambda_0=\min\left\{\tfrac12,\,
     \frac{-\log(1-(4\Delta D_*)^{-4})}{2\beta_*}\right\},\quad \beta_*=2 .
$$

To verify that this smaller $m$ suffices, let $\ell=2j$ denote the spin index. The eigenvalue of convolution by $p_\beta$ on spin $j$ is $w_\ell=I_{\ell+1}(\beta)/I_1(\beta)$. Indeed the radial Haar density is $(2/\pi)\sin^2 t$, the character is $\sin((\ell+1)t)/\sin t$, and integration by parts gives $I_\ell-I_{\ell+2}=2(\ell+1)I_{\ell+1}/\beta$, where $I_k$ is the $k$th Fourier coefficient of $e^{\beta\cos t}$. Expanding $e^{(\beta/2)(z+z^{-1})}$ gives its positive series. Comparing each summand for $I_{\ell+1}$ with the corresponding one for $I_1$ yields $w_\ell\le(\beta/2)^\ell/(\ell+1)!\le(\beta/4)^\ell$, since $(k+\ell+1)!/(k+1)!\ge(\ell+1)!\ge2^\ell$. Character multiplicities and $|\chi_j|\le\ell+1$ now give, uniformly on this interval,

$$
 \|p_\beta^{*m}-1\|_\infty
 \le\sum_{\ell\ge1}(\ell+1)^2\,2^{-m\ell}
 \le\frac{4\,2^{-m}}{1-4\,2^{-m}}\le\delta .
$$

The last bound is precisely the defining ceiling inequality for $m$, using $\ell+1\le2^\ell$. The definitions give $\Delta a_o=1/4$ and $\Delta D_* b_{\lambda}^{1/4}\le1/4$ throughout $0\le\lambda\le\lambda_0$. Thus $\eta=1/2$ works. These are symbolic estimates for the entire range of representations and couplings. **CITED** for the Wilson coefficient also `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-shortstep-fable.md` lines 79–82 and 105.

## 4. The remaining Wilson estimate

**PROVED (two distinct seams).** Fix two distinct $x_1$ cuts, say 0 and $\ell=\lfloor n/2\rfloor$. Put the phases $e^{\alpha X}$ and $e^{\gamma X}$ on their respective direction-1 wall bonds. A periodic change $T_x\mapsto a_{x_1}T_x$ in (3) moves the two commuting seam phases onto one seam with angle $\alpha+\gamma$. The $B$ variables and $V$ stay fixed. Let $J_0,J_\ell$ be the derivatives of the log weight in these angles at zero. For $e=(x,x+\hat1)=(x,y)$, the score at seam $i$ is

$$
 J_i=\beta\sum_{x_1=i}\operatorname{Re}
          (T_x^{-1}X T_y B_{e,1}^{-1}).
$$

Their means vanish separately by simultaneous left rotation of $T$. No term of the log weight depends on both seam angles. The mixed derivative of the free energy gives

$$
 q^{(\lambda)}_{m,z}=-\langle J_0J_\ell\rangle_{\lambda,z},\qquad
 q^{(1)}_{m,z}=q^{(\lambda_0)}_{m,z}
          -\int_{\lambda_0}^1
               {\rm Cov}_{\lambda,z}(J_0J_\ell,V)\,d\lambda .                    \tag{6}
$$

The second identity follows by differentiating the integral on the compact product of groups. Each seam carries the total angle, so no $1/n$ occurs in these scores. $V$ is the **sum**, including its $\beta$ in (3). Half weights on the pinned faces would add a source-independent constant to $V$. The covariance removes it.

**PROVED (a uniform estimate inside the full Wilson cell).** Hold $T$ and all other columns in (3) fixed. The remaining bond column has kernels $e^{\beta\operatorname{Re}(b b'^{-1})}$ and positive one-site weights $w_t(b)$ from the magnetic plaquettes. Let $C_m(a,b)$ be its integral at specified endpoints. For arbitrary unit-speed left or right endpoint rotations with parameters $u,v$ and every $\beta>0$,

$$
 \big|\partial_u\partial_v\log C_m(a(u),b(v))\big|
       \le \beta^2 (1-e^{-2\beta})^{m-2}.                                      \tag{7}
$$

Indeed the two scores are functions of the first and last interior variables, each in $[-\beta,\beta]$. Their covariance gives the mixed derivative. The conditional transition to the next variable, including the entire remaining endpoint weight, has density proportional to $e^{\beta\operatorname{Re}(b b'^{-1})}\nu(db')$ for one positive measure $\nu$ independent of $b$. This kernel dominates $e^{-2\beta}\nu/\nu(1)$, where $\nu(1)$ is its total mass. Hence the oscillation of a conditional mean contracts by a factor at most $1-e^{-2\beta}$ at each transition. There are $m-2$ transitions between interior endpoints. For bounded variables the absolute covariance is at most one quarter of the product of their oscillations, by Cauchy–Schwarz and the variance bound on an interval. This proves (7) even for arbitrarily rough magnetic fields and far pins.

For a pair of direction-1 bonds on the distinct seams, no spatial plaquette contains both. Fix $T$ and all remaining columns. The two columns are conditionally independent, so their score product in (6) averages to the product of their two conditional mean scores. Estimate (7) controls transmission from the far endpoint of each column. The means can still be correlated through their neighbouring magnetic fields and the common $T$ law. An absolute bound per pair would sum over $n^4$ pairs. It supplies no bound uniform in $n$.

**First unproved step for this proof of (S).** Use the $m,\lambda_0$ of (4). Already on the smaller explicit interval $I_*=[1,11/10]$ I cannot prove

$$
 \sup_{\substack{\beta\in I_*,\ n\ge3\\ z\ {\rm any\ spatial\ pin}}}
 \left\{-\int_{\lambda_0}^{1}{\rm Cov}_{\lambda,z}
                 (J_0J_{\lfloor n/2\rfloor},V)\,d\lambda\right\}<\infty .         \tag{M}
$$

The direction needed is an upper bound on the **negative** integrated covariance, uniformly in the side. A pointwise sign or an absolute summability theorem for every three-point function is unnecessary. Equations (4) and (6) would give (2), and §1 would prove (S) on $I_*$. This is a fixed-thickness, all-pin sufficient condition. Its failure would leave the homogeneous window open. The GUIDE samples the homogeneous height step and the tall homogeneous slab. It does not sample (M).

## 5. A quantitative lower bound on the physical floor

**PROVED for the isotropic Wilson law.** Set $p_\beta(g)=e^{\beta\operatorname{Re}g}/b_0$, and let $r_\beta=\int p_\beta(g)\operatorname{Re}g\,dg$. At every $\beta>0$, $n\ge3$ and height $h\ge2$, the homogeneous slab satisfies

$$
 q_h(n,\beta)\ \ge\
 \frac{8}{p_\beta(1)^3}
       \left(e^{-2M_\square\beta} r_\beta^3\right)^n,\qquad
 M_\square=3\cdot 2(3-1).                                                       \tag{8}
$$

The same bound holds for $q_\infty(n,\beta)$. Thus on any compact positive coupling interval $I$, there are $c_I>0$ and $0<b_I<1$ giving $q_h,q_\infty\ge c_I b_I^n$. In particular $\limsup_{n\to\infty}-n^{-1}\log q_\infty(n,\beta)\le -\log b_I$ throughout $I$. It gives no upper decay rate. Row 2255 obtained fixed-$n$ positivity by detaching a full spatial slice, with a lower bound involving $e^{-5\beta n^3}$ and an unspecified slab sector weight. Here one detaches the transverse plaquettes of a single three-link path and keeps the electric weights on all links. **CITED** `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkwallcharge-astra62.md` lines 153–171 and the wall path of `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-shortstep-fable.md` lines 117–125.

*Proof.* Transfer in the periodic direction $x_1$. In a cross-section with coordinates $(t,x_2,x_3)$ use the free links as variables. Let $K$ be one-link convolution by $p_\beta$, $K_{\rm all}$ its tensor product, $P$ the average over interior site gauges and $W$ the multiplication operator of the plaquette weight within the cross-section. The normalized transfer is $T=W^{1/2} C W^{1/2}$, $C=K_{\rm all}P$. Haar invariance makes $P$ commute with $K_{\rm all},W$ and the rotation of the source wall. Inserting the seam phase in the longitudinal plaquettes gives $F(e^{\varphi X})$ proportional to $\operatorname{Tr}(T^n R(e^{\varphi X}))$ by an angle-independent constant. Reversing the wall rotation has the same curvature. Its circle generator has integer weights $k$ in the convention $e^{\varphi X}=\cos\varphi+X\sin\varphi$. Write $Z={\rm Tr}\,T^n$ and $N=\sum_k k^2{\rm Tr}_k T^n$, so $q_h=N/Z$. The transfer and charge formula are given in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-shortstep-fable.md` lines 70–87 and checked in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkwallcharge-astra62.md` lines 11–16. For positivity of $K$, each power of $\operatorname{Re}g=\chi_{1/2}(g)/2$ is a normalized tensor-power character. The exponential series has nonnegative coefficients and converges uniformly. Therefore $K$ is positive as an operator, is Markov, and has trace $p_\beta(1)$ by the character expansion at the identity. Its eigenvalue on each fundamental matrix coefficient is $r_\beta$ by conjugation invariance. Pair $g$ with $-g$ in the defining integral to get $0<r_\beta<1$.

Choose a path $U$ from one wall site up to level 1, across one transverse bond there, and back to the adjacent source-wall site. Its three free edges exist even at $h=2$. Erase from $W$ every plaquette touching one of them, giving $W'$. A cross-section edge in three dimensions belongs to at most two plaquettes per other direction. Thus the number erased per cross-section is bounded by $M_\square$, independent of every size. Pointwise,

$$
 e^{-M_\square\beta}W'\le W\le e^{M_\square\beta}W' .
$$

Apply this comparison to $C^{1/2}WC^{1/2}$ on each charge eigenspace. Its nonzero eigenvalues equal those of $W^{1/2}CW^{1/2}$ there, by exchanging $D^*D$ and $DD^*$ for $D=W^{1/2}C^{1/2}$. By min–max, the corresponding ordered eigenvalues for $W$ and $W'$ satisfy the displayed multiplicative bounds. Raise the scalar eigenvalues to the $n$th power, then sum. Writing primes for the modified model, we get $N\ge e^{-M_\square\beta n}N'$ and $Z\le e^{M_\square\beta n}Z'$.

Write the primed multiplication as $W'=1\otimes W_R$ and the complementary link convolution as $K_R$. Before the gauge projection the modified transfer factors into $K_U=K^{\otimes3}$ and $B_R=W_R^{1/2}K_R W_R^{1/2}$ on the remaining edges. Each commutes with its action of the interior site gauges. Write $P_R$ for the interior gauge average on the remaining edges, $Z_R={\rm Tr}(B_R^nP_R)$ and $\tau_n={\rm Tr}K^n\le p_\beta(1)$. The shared gauge projection need not factor. Integrating over the shared interior gauges $v$ gives

$$
 Z'=\int {\rm Tr}(K_U^nR_U(v))\,{\rm Tr}(B_R^nR_R(v))\,dv
       \ \le\ \tau_n^3 Z_R .
$$

The second trace is strictly positive for every $v$, by integrating the strictly positive continuous kernel of $B_R^n$ over its translated diagonal. In particular $Z_R>0$. The absolute value of the first trace is bounded by the trace of the positive $K_U^n$, since $R_U(v)$ is unitary.

For the numerator take the imaginary components of the oriented path product $M_U$. They span a copy of the rotation representation on imaginary quaternions, since the product of independent Haar edges has full support. Each component is invariant under interior gauges and is linear in the fundamental matrix coefficients of each of the three links separately, including the inverse link by quaternion conjugation. Thus $K_U$ acts as $r_\beta^3$. The two wall endpoints transform $M_U$ by conjugation. Its three components have circle weights $-2,0,2$. Tensor this space with the whole interior-gauge-invariant space of the remaining edges. It is a reducing subspace of the modified transfer and of the circle action. For each exterior charge $k$, the sum of squared charges on the tensor factor is $(k-2)^2+k^2+(k+2)^2=3k^2+8\ge8$. All omitted contributions are nonnegative. Hence $N'\ge8 r_\beta^{3n}Z_R$. Combining the bounds proves (8).

Finally use the height transfer $S$ with the half weights of §1. At fixed $n,\beta$ its kernel is the one-slice integral of a strictly positive smooth Wilson weight on compact groups, with the half weights on its two faces. It is symmetric by reflection. Its compact operator has a simple Perron eigenvalue $\Lambda>0$, a positive normalized eigenfunction $\psi$, and spectral radius strictly smaller than $\Lambda$ off its span. Strict positivity gives simplicity and excludes a negative eigenvalue of equal magnitude by the strict triangle inequality on a sign-changing eigenfunction. For $h\ge2$, write $S^h(A_\varphi,1)=\langle S(A_\varphi,\cdot),S^{h-2}S(\cdot,1)\rangle$. The first two angle derivatives act on the first kernel row, bounded in $L^2$ with those derivatives. The normalized kernel $\Lambda^{-h}S^h$ and its derivatives therefore converge geometrically to those of $\psi(A_\varphi)\psi(1)$. The limiting denominator is positive. This proves $q_h\to -\partial_\varphi^2\log\psi(A_\varphi)|_0=q_\infty$ and passes (8) to the limit. Compactness and continuity in $\beta$ give the uniform exponential lower bound on $I$. $\square$

**PROVED consequence at fixed spatial side.** Fixed $n,\beta>0$ gives $H(s'd)/H(d)\to s'$ as $d\to\infty$. The wide-box constraint at that $n$ imposes $d\le n/(As')$. Neither the spectral convergence nor its prefactor was uniform under this constraint. Also, on a window with $n\ge As'd$, the parent has $q_d\ge As'\varepsilon_0$. Bound (8) is exponentially small in $n$ and does not put $q_d$ above this threshold or close to its limiting value there. The criterion to prove entry of the floor into every window was not triggered. Row 2235's counterexample uses $\beta\downarrow0$ and hence supplies no witness at the specified $\beta\ge1$.

## 6. Controls and verification

**C1. Four-dimensional U(1). PROVED at the symmetry step.** With a prescribed far pin the SU(2) adjoint average that kills each seam mean in (6) is absent for U(1). At any height, shifting every direction-1 link by the same U(1) element leaves each plaquette unchanged. A flat far-wall phase therefore shifts the argument of the flat-wall partition function. In the Abelian Fourier expansion an oriented unit-flux strip spanning the height and winding around the torus has positive weight for every $\beta>0$, and all terms in the same Fourier coefficient are nonnegative. The function is nonconstant. Some shifted argument thus has nonzero derivative even at the chosen thickness $m$. The Abelian mixed seam formula then contains $\langle J_0\rangle\langle J_\ell\rangle$, and sewing curvatures also subtracts the variance of the cut score. Moreover the three-link path in (8) transforms trivially by Abelian conjugation and supplies no charged subspace. For weak spatial plaquettes the winding argument can still bound the Abelian rough-pin term $(Z'/Z)^2$. Only winding sectors contribute to $Z'$, and their total-angle log scores are bounded by $C n^2$, giving $(Z'/Z)^2\le C^2 n^4\mathbb P(\mathrm{winding})^2$. The small-$\lambda$ comparison is compatible with Abelian disorder. Extending the bounded fixed-thickness curvature to a physical Coulomb regime would force $H_h\le(h/n)B$, contrary to nonvanishing Coulomb stiffness on arbitrarily wide boxes. **CITED** `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-wilsonsew-fable.md` lines 21–35 and 87–88.

**C2. Height one and three-dimensional O(4). PROVED at the height step.** At $d=1$, (3) with flat far wall is exactly the cubic nearest-neighbour O(4) spin integral. The weak-bond estimate in §3 uses $m$ successive time–space convolutions in a child of height at least $m$. Enlarging only $n$ supplies no such convolution. In §1 the fixed-thickness cut is made inside the child of height $md$. Nothing in the argument implies loss of the ordered height-one helicity modulus as $n$ grows. **CITED** `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-shortstep-fable.md` lines 90–92, 225–229.

**C3. Five-dimensional weak coupling. PROVED normalization, ARGUED phase control.** With the same lattice convention in spacetime dimension $D$, $H_D(h,n)=h\,n^{3-D}q_h$ and $h^{D-4}H_D=(h/n)^{D-3}q_h$. This follows from the wall area $n^{D-1}$ and the two angle derivatives giving $n^2$. At fixed aspect a positive weak-coupling $H_5$ would require $q_h$ of order $h$. Applying a uniform (2) there would, by sewing, bound $q_h$ at all $h\ge m$. Hence the physical continuation (M) or its higher-dimensional counterpart must fail in that regime. The column contraction (7) is dimension independent. Only in four dimensions is $H_D$ itself the dimensionless stiffness of the block. **CITED** for the perturbative comparison, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-wilsonsew-fable.md` lines 248–252.

**C4. Two-dimensional O(4). CITED** through `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-spintemplate-astra62.md` lines 21–42 and 123–125. The pinned-square estimate enlarges the spatial side and lowers an upper ceiling by $c\min(h,1)$. Its constant left rotation and gradient of a varying rotation agree with the transporter law in §2. A height change at fixed spatial period is a distinct operation.

**PROVED overlap check on a homogeneous periodic spin square.** There is a spatial-step comparison for any compact interval of sufficiently small positive spin couplings $u$. Denote the total-angle curvature of the $n$ by $n$ square by $Q_n$. In two dimensions this is the stiffness itself. For $u$ small, its single spin bond $p_u$ satisfies $\|p_u-1\|_\infty\le\delta$ with $4a_o<1$. The ordinary-bond expansion of §3 applies with no magnetic marks. A winding cycle contains a path of $n-1$ distinct bonds. There are at most $n^2 4^{n-1}$ such paths, each open with probability at most $a_o^{n-1}$. The upper curvature cost per configuration is bounded by a constant, because $n^2$ source bonds each cost at most $C/n^2$. Hence $Q_n\le C n^2\eta_s^{n-1}$ for some $\eta_s<1$.

A lower bound suffices for comparison after spatial enlargement. Transfer in the twisted direction and delete the two transverse bonds incident to one chosen spin in the cross-section. The eigenvalue comparison from §5 gives $Q_n\ge e^{-4un}Q'_n$ for the curvature $Q'_n$ of the deleted model. In that model the spin factors with transfer $K$, without any gauge projection. Fix a right matrix index on its fundamental coefficients. This two-dimensional subspace has $K$-eigenvalue $r_u>0$ and left charges $-1,1$. Tensoring with an exterior charge $k$ gives squared-charge sum $2k^2+2$. The detached-spin denominator costs at most $\operatorname{Tr}K^n\le p_u(1)$. Consequently $Q_n\ge2(e^{-4u}r_u)^n/p_u(1)\ge c_s b_s^n$ uniformly on the compact interval for some $c_s>0$, $0<b_s<1$. Choose one integer enlargement factor $L_s$ so large that $C(L_s n)^2\eta_s^{L_s n-1}\le c_s b_s^n/2$ for every $n\ge3$. Such a choice exists since $L_s^2\sup_{n\ge3}n^2(\eta_s^{L_s}/b_s)^n\to0$. Thus $Q_{L_s n}\le Q_n/2\le Q_n-\tfrac12\min(Q_n,1)$. This checks the decrement form on the periodic weak-bond overlap. The pinned-square result at the template's full range is the cited one.

**Verification and status.** The proofs here use group integration, transfer-operator comparison, analytic bounds and graph counts valid at arbitrary size. No enumerated configurations, computed finite sums or floating-point thresholds enter the proofs. Lean 4.36.0 checked no statement for this row and there is no axiom output. An SSH attempt to read free memory on the assigned Lean machine was denied by the sandbox before the memory query. No Lean job was started. All estimates marked PROVED in this row are written proofs by the author and await the committee's independent check. Using a separate decimal-arithmetic calculation, the author checked every wide-box table row and the plateau classifications against the 96 unique chain records. The empirical readings are GUIDE only. The continuum target is Jaffe and Witten's four-dimensional existence and positive-gap problem, §4. [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6)

RESULT: PROVED for the physical SU(2) Wilson slab the exponential lower bound (8) on the wall-charge variance, uniform over $h\ge2$ and valid for its infinite-height floor, and the conditional column estimate (7). PROVED (S) on $1\le\beta\le2$ only for sufficiently weak spatial plaquettes in (3). FAILED to prove (S) on any isotropic Wilson interval with $\beta_1\ge1$, or to refute it for all choices of constants. The floor was not shown to enter every wide-box window. The first unproved step is (M), a uniform upper bound on the negative integrated magnetic covariance of the two seam currents at fixed thickness, already on $[1,11/10]$.
