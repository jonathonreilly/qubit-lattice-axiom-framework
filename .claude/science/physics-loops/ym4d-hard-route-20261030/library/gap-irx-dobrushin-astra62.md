# Repo search

FINISH row 1912. Research text at `b9d253126`. Codex, author proof. Labels describe the arguments in this note and grant no repository status. Lane paths below are relative to `.claude/science/physics-loops/ym4d-hard-route-20261030/`.

**CITED.** I searched Markdown and TeX on `origin/main` (8b11ae2bb), `pr/10114` (f76f6c649), `pr/10133` (89faef229), `pr/10134` (1e70c7211), and `pr/10141` (c73ad7b17). Terms included “single-link Dobrushin”, “nested strip”, “IR-X”, Dobrushin near Wilson, plaquette or polymer, “effective-action ball”, “tilted vMF”, block contraction near perturbation, and sibling near strip or polymer. The second group of terms gave no hits on these refs. A further search for block reweighting, parent-spoke returns and the effective finite-time correction also gave no hits. The first search also found Wilson–staggered constrained-fibre comparisons for a different specification.

| Source hit | Statement and use here |
|---|---|
| Main, `research/mass-gap/library/gap-ds-gauge.md`, 85–99, 212 | The directional Hamming coupling test (W) gives uniqueness and covariance decay. The note leaves its Wilson input past single-link strong coupling open. Main's `research/mass-gap/library/gap-mid-check.md`, line 20, distinguishes this test from its Wilson two-torus comparison. |
| PRs 10114 and 10133, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CONSTRUCTION_ASTRA.md`, §3 | Six plaquettes with three neighbours each give the Wilson row majorant 18 beta. The exact RG crossover and uniform interaction norm remain open. |
| PR 10133, same directory, `MASS_GAP_CW_CROSSOVER_ATTACK.md`, 18–23, 95–111 | Proposition S at beta below 1/9 assumes OL-S1. Lemma 1.7 proposes openness of a block test without a proof or a specified norm. OL-DS asks for the continuous-spin decay implication. The joint block estimate below quantifies the openness for a chord metric. |
| This lane, [band ledger](gap-band-ledger-opus.md), §1 and final update, and [scale-chain contract](gap-cont-ct4-fable.md), §3.3(E) | The direction-wise Wilson bounds have a fixed interaction. The strong end of the chain takes an effective action. Its full thermal output bounds a finite-time log partition function. |
| [Agy](gap-crux-agy.md), §3.3, and [Opus check](gap-crux-agy-check-opus.md), F4–F5 | The tilted one-link staple estimate and the direct tilt estimate hold. The check gives the unweighted row bound and two single-link examples. The nested calculation loses child-to-sibling and child-to-parent changes. Its exterior price misses the subsequent returns. |
| [Carbon](gap-crux-carbon.md), §§6.2–6.4, and [Opus check](gap-crux-carbon-check-opus.md), Step 6 | The perturbation argument on a small symmetric block uses a weighted sum of single-link Lipschitz constants. Its positive-beta numbers need space–time symmetry. The check accepts the zero-coupling row. Section 6.4 uses a common short-interaction lift to compare time periods. |
| [Prior search](prior/repo-search-2026-11-08.md) and [open registry](open-registry.md) | The November 8 digest treats UV and stopped-history obligations. The target-specific prior file is absent. The registry search for IR-X, Dobrushin, nested strips and the effective strong end found no owner. TWO-PER concerns a transport inequality and ANISO-TAIL concerns the release coupling. |

**CITED.** Sussman and Alpoge, with Claude and Codex, define the Wilson probability in `YM4_sketch_500.tex`, 240–278. Lines 418–440 give the fixed-spacing conditional kernel. Lines 1357–1373 permit an exponential weight in a fluctuation activity majorant once the activity criterion holds. These are the measure and a conditional polymer estimate. They give no numerical strong ball here. The outline index and obligations returned no target-specific Dobrushin or nested-strip test. CA-I, `theorem_0_complete_account_raw_I.tex`, 2706–2710, excludes clustering from Theorem 0. CA-III, `theorem_0_complete_account_raw_III.tex`, 108223–108268, derives reflected decay given crossing-cumulant decay or spectral hypotheses. It takes those bounds as inputs. Supplied source revision `31a47c543775`. [Outline index](sa-index/README.md) · [Chunk 1](sa-index/chunk-01.md) · [Obligations](sa-index/obligations.md)

## Result and saved plan

**PROVED.** The eight-by-eight square gives exponential clustering at $\beta=11/25$ for $r\le1/64$ in (1). At $219/500$ the radius is $1/50$. Formula (19) gives the finite-time correction for period-compatible actions. The saved plan was:

1. Check the prior-work inventory, registry ownership, and cited source ranges. Record which estimates can be used.
2. State the conditional law and the decay norm. Derive an explicit sufficient ball and a clustering estimate with constants.
3. Account for every polymer coupling across strips. Test the resulting bounds and record a proof or the precise remaining obstruction.
4. Check constants by exact arithmetic. State the trusted base for each proof step and record the effective-action endpoint in the ladder.

PROVED denotes a written argument with its named inputs. CITED identifies an imported result. ARGUED marks an open proof step. GUESSED is reserved for guides. The new proofs have had one author reading.

## 1. The action and the single-link ball

Use one positively oriented link per bond of a four-dimensional cubic torus. Take all periods at least three. Write $d(i,j)$ for the periodic maximum-coordinate distance between the base sites of two links. Links of different directions may have distance zero. This convention satisfies the triangle inequality. Links of one plaquette have distance at most one. Use the Euclidean chord on unit quaternions for a link value. It has diameter two. Left multiplication, right multiplication and inversion are isometries.

For plaquette signs $\epsilon_p=\pm1$, use the probability proportional to
$$
 \exp\!\left(\beta\sum_p\epsilon_p\,\tfrac12\operatorname{Re}\operatorname{tr}U_p
                    +V(U)\right)\prod_i dU_i,\qquad V=\sum_X R_X(U_X).
$$
Here $dU_i$ is Haar probability. Each $X$ is a finite connected set of links, connected through endpoints. The $R_X$ are real, gauge-invariant terms in the **log density**. They can join distant links and can depend on position and direction. Put $\delta_i h=\sup |\Delta_i h|/|U_i-U'_i|$, with all other links held fixed. A concrete decay norm, used also for the thermal comparison, is
$$
 r=\sup_i\sum_{X\ni i}2^{|X|}
       \left(\|R_X\|_\infty+|X|\max_{j\in X}\delta_jR_X\right).                 \tag{1}
$$
All norm bounds are uniform in volume. Additive constants in an interaction matter for partition functions. Formula (1) counts them. For clustering alone one may centre each term.

The following budgets also allow a direct test of a given family. Let $\omega=\tfrac12\sup_i\sum_{X\ni i}\operatorname{osc}_i R_X$. For $u\ne j$, set
$$
 L_{uj}=\tfrac12\sum_{X\ni u,j}
     \sup\frac{\operatorname{osc}_u(\Delta_j R_X)}{|U_j-U'_j|},\qquad
 \rho_s=\max\!\left\{\sup_j\sum_{u\ne j}s^{d(u,j)}L_{uj},
                     \sup_u\sum_{j\ne u}s^{d(u,j)}L_{uj}\right\}.
$$
In the supremum the two exteriors agree off $j$. For $1<s\le2$, (1) bounds both $\omega$ and $\rho_s$ by $r$. Indeed each summand in $L_{uj}$ is at most $\delta_jR_X$. A link in $X$ can reach each other link through at most $|X|-1$ shared endpoints, each costing at most one in $d$. Summing over the second link costs at most $|X|-1$. The same count bounds the sum in either order. For a single finite-volume probability law, (2), (7) and (13)–(17) also work with $\omega=\frac12\sup_i\operatorname{osc}_i V$ and the mixed oscillations of the total $V$ itself. Each proof below uses only those conditional differences. Termwise budgets as displayed above give the same control after truncation, which §5 needs.

**CITED.** Theorem V and Corollary V1 give the Wilson single-link chord slope $1/4$ on $S^3$, uniformly in the staple. The tilted estimate of Lemma 3.3a, checked in F4, gives slope
$$
 K(\omega)=\frac{e^{2\omega}+1}{8}
             +\frac{e^{2\omega}(e^{2\omega}-1)}{4\sqrt3}.
$$
This slope multiplies the change of the full field in the exponent. The authors derive it by integrating the covariance of a chord-Lipschitz test with a linear field along the straight field segment. The estimate includes zero field. [Theorem V](gap-vmf-lip.md) · [Tilt proof](gap-strong-edge-neon.md) · [Lemma 3.3a and F4](gap-crux-agy-check-opus.md)

**PROVED.** The single-link ball is
$$
             q=18s\beta K(\omega)+\rho_s<1.                                    \tag{2}
$$
It has a positive polymer radius at every $0\le\beta<2/9$. At zero radius and $s=1$, the left side is $9\beta/2$. Continuity first gives $s>1$, then a positive radius. For an explicit closed box take
$$
 \beta\le 21/100,\quad \omega\le 1/100,\quad
 s=201/200,\quad \rho_s\le 1/50,\qquad q<997/1000.                            \tag{3}
$$
In particular $r\le1/100$ suffices. For the arithmetic, $e^{1/50}\le 50/49$ by the geometric series. The first term of $K$ is at most $99/392<253/1000$. The second is at most $50/(6\cdot49^2)<4/1000$, since $\sqrt3>3/2$. Now $18(201/200)(21/100)(257/1000)+1/50<997/1000$, by multiplication. These are hand inequalities.

To prove (2), freeze the exterior of link $u$. The exponent that depends on its value $h$ is $\langle F_u,h\rangle+\sum_{X\ni u}R_X(h,\eta)$. The field $F_u$ is the sum of the six signed staples, with factor $\beta$. If $j$ changes by chord length $t$, then $|\Delta F_u|\le\beta n_{uj}t$, where $n_{uj}$ counts common plaquettes. Move the field first with the tilt fixed. Then change the tilt at fixed field. Its log ratio has oscillation at most $2L_{uj}t$. A log tilt of oscillation $b$ changes total variation by at most $\tanh(b/4)\le b/4$. To see this, bound the absolute deviation of its density multiplier by the chord through its two endpoint values at fixed mean. Maximizing the resulting two-point expression gives $(\sqrt{\max}-\sqrt{\min})/(\sqrt{\max}+\sqrt{\min})$. Chord Wasserstein distance costs at most twice total variation. Thus the conditional influence, per unit input chord, is
$$
              C_{uj}=\beta K(\omega)n_{uj}+L_{uj},\qquad C_{uu}=0 .
$$
Each of the six plaquettes has three other links. Hence both exponentially weighted incidence sums are at most $18s$. This proves the influence bound in (2). No symmetry of $V$ was used.

Here is the clustering constant. Let $F$ be local and separately Lipschitz on $S$, and $G$ bounded on $T$. Then
$$
 |\operatorname{Cov}(F,G)|
 \le \frac{\max_i\delta_iF\;\operatorname{osc}(G)}{2(1-q)}
               |T|\,s^{-d(S,T)}.                                               \tag{4}
$$
Average all $m$ single-link conditional expectations to form $P$. Set $w_j=s^{-d(j,S)}$. For each $j$, $\delta_j(Ph)\le(1-1/m)\delta_jh+m^{-1}\sum_u C_{uj}\delta_u h$. Since $w_u/w_j\le s^{d(j,u)}$, iteration gives $\delta_j(P^kF)\le\max_i\delta_iF\,w_j[1-(1-q)/m]^k$. The total oscillation on a finite torus is at most twice the sum of these seminorms, so $P^k F$ converges uniformly to its stationary mean. Telescope $\mu[(P^kF-P^{k+1}F)G]$. Only updates in $T$ contribute. The conditional covariance for a link $j$ costs at most $(2\delta_jP^k F)\operatorname{osc}(G)/4$, by the interval variance bound. Sum the geometric series to obtain (4).

For disjoint supports the same estimate holds for bounded Borel $F$ if $\max_i\delta_i F$ is replaced by $\operatorname{osc}(F)(6s\beta+\rho_s)/2$. First integrate $F$ over its whole support $S$ conditional on the exterior. This keeps its covariance with $G$. A change $t$ at $j\notin S$ alters the log tilt on $S$ by oscillation at most $2t[\beta n(j,S)+\sum_{u\in S}L_{uj}]$, by telescoping over $S$ for the polymer part. Here $n(j,S)\le6$ counts incident plaquettes meeting $S$, and vanishes for $d(j,S)>1$. Apply the total variation bound above. The new test has profile at most $\operatorname{osc}(F)(6s\beta+\rho_s)w_j/2$. The proof of (4) takes this initial profile as well. At overlapping supports the elementary bound is $\operatorname{osc}(F)\operatorname{osc}(G)/4$.


## 2. Put the omitted couplings back into the block law

**PROVED.** This repair uses the joint law of the two children, the root, and all deeper rows. It needs one directional response bound for the **whole Wilson block**. It also applies when the Wilson proof uses small plaquette blocks inside that block.

Use a finite cover $\mathcal A$ of the links. Write $P_B^0(\cdot\mid\eta)$ for the Wilson conditional on all links of $B$. Let $v_i\ge1$ be global weights. Give $B$ the metric $d_v(x,x')=\sum_{i\in B}v_i|x_i-x'_i|$. Assume that changing just exterior link $j$ by $t$ changes $P_B^0$ in this Wasserstein metric by at most $R^0_{Bj}t$. One can set $R^0_{Bj}=0$ if no plaquette connects $j$ to $B$. Let $n_j=\#\{B:j\in B\}$, with extremal values $n_-,n_+>0$. The Wilson input is
$$
           \sum_{B:j\notin B}R^0_{Bj}\le\alpha_0 n_j v_j
                 \quad\hbox{for every }j,\qquad \alpha_0<1 .                    \tag{5}
$$
Write $b=\max_B|B|$, $D=2\max_B\sum_{u\in B}v_u$. Take $h\ge1$ bounding the base-site diameter of each block and its distance from any responding Wilson exterior link to any link in the block. One may take $h=N+3$ for an $N\times N$ square. Indeed block bases lie within the square enlarged by one lattice unit, and every exterior plaquette event lies within one further unit. Periodic identification can only reduce these distances.

Put $p=\sup_j\delta_j V$. Formula (1) gives $p\le r$. The two-budget test alone also gives $p\le 2\rho_s$ under gauge invariance. To see this, for fixed values $x,x'$ of link $j$ let $H(\xi)=V(x,\xi)-V(x',\xi)$. Its Haar integral over the other links is zero. A vertex rotation at one endpoint changes $x$ to $x'$, and preserves that integral. Each change of another link $u$ shifts $H$ by at most $2L_{uj}|x-x'|$. Telescoping from any exterior to a Haar exterior proves the assertion. On a finite torus all sums here are finite or converge uniformly.

For the split into a root $A$ and children $C_-,C_+$, set
$$
 H_\eta(x)=\sum_{X:X\cap B\ne\varnothing}R_X(x,\eta),\qquad
 P_B(f\mid\eta)=
   \frac{P_B^0(f e^{H_\eta}\mid\eta)}{P_B^0(e^{H_\eta}\mid\eta)}.              \tag{6}
$$
A term with sites in $C_-$ and $C_+$ depends on both child arguments in (6). A term meeting $A$ and a grandchild keeps both arguments too. Equivalently, in **each** child conditional the exponent includes every term meeting that child with all its other arguments fixed. For example, a change at $j\in C_-$ costs the other child an oscillation at most $2t\sum_{u\in C_+}L_{uj}$. The root costs at most $2t\sum_{u\in A}L_{uj}$. Use the same formula at every depth. The Wilson factor in (6) can still be integrated by its original nested-strip calculation. For the effective law, applying (6) once sums these cross terms before eliminating a child. Gauge pins in the reference coupling change coordinates by isometries. One may apply (6) directly in the original link variables after lifting that coupling.

Here is a bound that pays for every return. Let $a=2b\min(\omega,p)$ and $A=e^a(1+Dp)$. For $j\notin B$ a valid **full block** response is
$$
                R_{Bj}= A R^0_{Bj}+\frac D2\sum_{u\in B}L_{uj}.                 \tag{7}
$$
For the proof, replace the Wilson exterior first and hold $w=e^{H_\eta}$ fixed. Let $\nu,\nu'$ be the two Wilson block laws. For any test with Lipschitz constant one in $d_v$, take $c=\nu'(fw)/\nu'w$. The exact difference of the two normalized expectations equals $(\nu-\nu')[(f-c)w]/\nu w$. The range of $f$ has length at most $D$, so $|f-c|\le D$. On the block, $\operatorname{osc}H_\eta\le a$, and its Lipschitz constant in $d_v$ is at most $p$. Thus $(f-c)w$ has Lipschitz constant at most $\sup w(1+Dp)$. This gives the first term of (7). Next keep $\nu'$ fixed and change $H_\eta$ to $H_{\eta'}$. Its difference has oscillation on the entire block at most $2t\sum_{u\in B}L_{uj}$, by telescoping the interior links. Total variation costs at most one quarter of that oscillation. Multiply by $D$ to get the second term. Both estimates test the entire interior. In particular a change entering a child has its full cost, including its effect on the other child and the root. This is where the terminal-cost-only rule in Agy §3.3 lost a term.

**PROVED.** A sufficient test for exponential clustering is
$$
       q_s=s^h\left[A\alpha_0+
               \frac{D n_+}{2n_-}\rho_s\right]<1 .                             \tag{8}
$$
A sharper denominator in the second term is $\min_j n_jv_j$. Fix a support $S$ and a profile $w_i=v_i s^{-d(i,S)}$. For a test with $\delta_i f\le M w_i$, an interior update in $B$ has test Lipschitz constant at most $M\max_{i\in B}s^{-d(i,S)}$ in $d_v$. At a Wilson event this maximum is at most $s^h s^{-d(j,S)}$. For a polymer payment to $u\in B$ it is at most $s^{h+d(u,j)}s^{-d(j,S)}$. Summing (7) over blocks charges $L_{uj}$ at most $n_u$ times. This proves (8) for each input $j$ separately. There is no exchange of the time and space directions.

Let $m=|\mathcal A|$ and $P=m^{-1}\sum_B P_B$. An update kills the old sensitivity at each $j\in B$. The direct exterior sensitivity survives the other $m-n_j$ updates. Hence
$$
  \delta_j(P^k f)\le M w_j\left(1-\frac{n_-(1-q_s)}m\right)^k .                \tag{9}
$$
For local $F$ one can take $M=\max_{i\in S}\delta_iF/v_i$. Telescoping conditional covariances as in (4), and counting blocks meeting $T$, gives
$$
 |\operatorname{Cov}(F,G)|\le
 \frac{D n_+ s^h}{4 n_-(1-q_s)}\,
           M\,\operatorname{osc}(G)\,|T|\,s^{-d(S,T)} .                         \tag{10}
$$
Indeed each such block has conditional oscillation of $P^kF$ at most $DMs^{h-d(S,T)}$ times the factor in (9). There are at most $n_+|T|$ of them. The bounded Borel version after (4) also applies here, since $v_i\ge1$. This gives explicit volume-independent constants for local plaquettes, loops, and bounded local tests.


## 3. A short directional strip certificate

**PROVED.** On one spatial plane take all translates of an $N\times N$ square of vertices. A block consists of every link incident to the square. Fix $N=8$, or use the same bounds for $N\ge8$. The two periods in the plane must be at least $N+2$. The other two must be at least six. Give planar links weight $v=17/10$ and normal links weight one. For every $0\le\beta\le 11/25$ the Wilson response in (5) satisfies $\alpha_0\le83/85$, for all choices of plaquette signs.

**CITED.** Use the nested Wilson construction of row 1854, §1. Fix the axial rails in each row. At the root pin one outward link of the changed plaquette. When a parent spoke launches a child, pin the joining rung in its section. After the pin the changed plaquette has one free source, at price $x=\beta/4$. A common Haar lift restores the original coordinates with the same costs. Row 1854 proves this for joint block laws by summing the walks of the conditional heat baths. We use its adjacency and its pin choice. We give a smaller hand certificate for the **finite open ends** here. [Nested-strip rule](gap-strong-bigblock-astra62.md)

There are four signed normal spokes at each axial site. At an end there is also an outward axial spoke. Call these two types $n,e$, with comparison weights $l_n=1,\ l_e=\lambda=6/5$. Within this set a normal sees four neighbours. Their total comparison weight is at most $3+\lambda$. An end spoke sees four normals. Write $d_n=3+\lambda,\ d_e=4$. The physical terminal weights are $v_n=1,\ v_e=v$. A rung meets four normals in an interior section and also the end spoke at an end. It has two axial rung neighbours in the interior and one at an end.

We give the inequalities explicitly. This also specifies how to reproduce the certificate on paper. Set $x=11/100$. For a rung with a constant trial value $P$, spoke bounds $l_i A$, and terminal values $g_i,g_e$ at an interior and an end **rung**, respectively, the upper price is
$$
       J(P,A;g_i,g_e)=
       \max\{g_i+x(4A+2P),\ g_e+x((4+\lambda)A+P)\}.                         \tag{11}
$$
Here $i$ in $g_i$ denotes an interior section. Use the following rows.

| Quantity | Normal-spoke cap | Parent-rung cap | Outward-rung cap | Launch cap per $l_i$ |
|---|---:|---:|---:|---:|
| Return to parent | $A=17/4$ | $P=87/10$ | $O=11/4$ | $R=9/25$ |
| Physical terminals in child | $U=19/5$ | $Y=22/5$ | $Y=22/5$ | $T=37/100$ |
| Entire root | $W=4$ |  | $Z=23/5$ |  |

For the return test, assign terminal weight $l_i$ to each front spoke. Give the front parent rung weight $4$ or $4+\lambda$, according to its section. Give zero weight deeper. A visit to a front spoke can return to its matching parent spoke. A visit to a front rung can return to every parent spoke there. Each such return uses one further Wilson step of price $x$. Thus $R l_i$ bounds the weighted return from a launch by $i$ **before** this last factor. In a child with another child, a front spoke of type $i$ can therefore spend $xR l_i A$ on returns from below. In a leaf it sees an outward rung instead. For $i=n,e$ set
$$
       B_i=x[d_i A+\max(O,Rl_iA)].
$$
The four checks are $J(P,A;4,4+\lambda)\le P$, $J(O,A;0,0)\le O$,
$l_i+B_i+xP\le l_iA$, and $x(l_i+B_i)\le Rl_i$.
The last check drops $P$ because the entry rung is pinned. For example $B_n=(11/100)(357/20+11/4)=1133/500$. The two rung maxima are $8.588$ and $2.7335$. For $i=e$, $B_e=(11/100)(17+11/4)=2.1725$. All decimals in this section denote exact rationals.

For physical terminals let
$$
       C_i=\max\{x(d_i U+Y),\ Tl_i+x(d_i+Rl_i)U\}.
$$
The first entry is for a leaf. The second pays both the deeper terminal launch and its returns. The checks are $J(Y,U;v,v)\le Y$, $v_i+C_i+xY\le l_iU$, and $x(v_i+C_i)\le Tl_i$. The rung maximum is $4.3576$. The two values of $C_i$ are $2.27608$ and $2.296576$ or less, respectively. For example, the end value is the larger of $0.11(15.2+4.4)$ and $0.444+0.11(4+0.432)3.8$. These inequalities give the child bounds by induction on its depth. Within each finite row every nonnegative path sum is bounded by the corresponding supersolution, by iteration from zero. The positive physical terminal bounds give strict contraction of the row comparison in its weighted maximum norm.

At the root take $c=1$ or $2$ children. A missing child leaves an outward rung. The bounds to check are $J(Z,W;v,v)\le Z$ and
$$
 v_i+cTl_i+x[(d_i+cRl_i)W+(2-c)Z]\ \le\ l_i W .                               \tag{12}
$$
The rung maximum is $4.494$. For a normal the larger rightward cost in (12) is $3.9048$. For an end spoke it is $4.72816$. When the source is a normal adjacent to a pinned spoke, subtract at least $xW$ inside (12) and multiply by the entry factor $x$. The result is at most $0.381128<191/500$. An arbitrary surviving planar source costs at most $x\max(\lambda W,Z)=66/125$.

Count events per direction. A face meeting one vertex of the square has two perpendicular outward spokes. A face meeting two vertices has an interior bond and two parallel outward spokes. An exterior event belongs to one such face. For a normal-normal corner pin either spoke. For a mixed corner take the planar outward direction as the axis and pin its end spoke. For a bridge with normal outward spokes take its bond as the axis and pin one normal. The remaining normal is adjacent to the pin in all three cases. On a planar-only corner or bridge use the planar price. The other links of the face are fixed or exterior.

| Direction of the exterior link | Events leaving a normal source | Events charged the planar price | Cover multiplicity |
|---|---:|---:|---:|
| Normal | $4N^2+8N$ | $0$ | $2N^2$ |
| Planar | $4N(N-1)+8N$ | $2(N-1)+4$ | $N(N+1)$ |

For a fixed normal direction the four normal-normal corners occur at each vertex. Mixed corners add two choices of sign at each of the $4N$ planar outward spokes. For a fixed planar direction there are $N(N-1)$ interior bonds with four normal bridge faces each. Its $2N$ outward spokes have four normal corners each. The two boundary lines give $2(N-1)$ planar bridges, and the four corners give the last four events. Translation turns these counts into the sums for a fixed exterior link. The directional ratios are at most
$$
      (2+4/N)\frac{191}{500},\qquad
      \frac{4(191/500)+(2/N)(66/125)}{17/10}.
$$
For $N\ge8$ these are at most $191/200$ and $83/85$, respectively. This proves (5). Positivity gives the entire interval below $11/25$. Both the response bound and its use in (8) hold on an anisotropic torus.


## 4. A sharper repair that keeps the proposed strip radii

The single-link strip allows a better price than the diameter in (7). This time keep the child updates and add all missing pair influences to them. In what follows $x=\beta K(\omega)$, including the fixed-tilt cost from Lemma 3.3a.

**PROVED.** In the square of §3 suppose $x\le11/100$. Put $\rho_1=\rho_s|_{s=1}$, meaning the same sum without its distance weight. For $12\rho_1<1$ a sufficient contraction test is
$$
 q_s^{\rm strip}=
    s^h\,\frac{83/85+12\,n_+\rho_s/\min_j(n_jv_j)}
                    {1-12\rho_1}<1 .                                          \tag{13}
$$
Use (9) and (10) with this $q_s^{\rm strip}$. For $N=8$, $h=11$, $n_-=72$, $n_+=128$, and $D=5008/5$. These constants cover both centre twists, each anisotropic box in §3, and arbitrary position-dependent polymer terms in the stated ball.

Here are the return paths that justify (13). Fix a top block, its changed exterior input and its root pin. When an input enters a child through its parent spoke, pin the joining rung at the section of that spoke. For a polymer-only entry to a child, choose any joining rung. For a polymer-only exterior event at the top, choose any root row and an admissible outward root pin. Make each choice deterministic, and use the usual common Haar lift. Gauge rotations act only on links in the update. Thus the outside coordinates retain their original values and the seminorms of lifted tests are bounded by the same physical link seminorms. All estimates of $L_{uj}$ hold also with forest links fixed.

Record the current physical link $i$ and the sequence of conditional blocks and pins from the root down to its singleton update. This is a finite set of states in a finite block. For a transition to $u\ne i$, go up to the first partition in which $u$ is in a different member from $i$. Enter that member with input $i$, then descend to the singleton $u$, choosing its entry pins. Discard $u$ if a fixed link removes it. There is at most one such transition per physical destination for a given state. Indeed the other members encountered on going up are disjoint. Within a destination member its successive partitions are disjoint as well. The new state keeps the common ancestors and uses the new pins below them. The initial entrance from outside uses the same descent. Give a surviving transition the two nonnegative prices
$$
                    M_{iu}=x n_{ui},\qquad E_{iu}=L_{ui}.                       \tag{14}
$$
The indices here denote the corresponding states with physical links $i,u$. A term joining siblings, a grandchild and its root, or two distant rows is allowed by the second price. Its input and output can be in any different members of their first common partition. In particular there is no extra factor of the depth when summing the polymer prices from a state.

For completeness, these paths bound the actual conditional expectation. At a singleton, §1 bounds the difference of expectations under two exteriors by (14) times the terminal seminorm. At a partition into $m'$ members, first use the response paths within each member. Sum them with terminals on its physical links. This gives a nonnegative linear bound on its response to each exterior input, for every nonnegative terminal vector. Assemble the rows into a matrix $L$ on the partition's physical links. A row lists only updates of members other than the one containing its input. Thus the mean of the $m'$ conditional updates acts on seminorms by at most $I-(I-L)/m'$. The exterior source has the extra direct row divided by $m'$. Products of $L$ concatenate the visits to different members. Each visit first enters its member, follows paths there, then ends at its last physical link. A change to another member next uses the physical coordinates after the common Haar lift. Splitting a path at every change of member is the inverse construction. This proves the path rule by induction over the nesting depth. It also explains why paying only a child's terminals loses its later returns.

Here is a convergence detail for this argument. Suppose the complete nonnegative path prices have bounded total sum from every state, with terminal weights at least one. The same bound holds when paths are restricted to any member. An arbitrary initial physical input to a mixture can start with its outgoing transitions to other members. Their total price is finite. Therefore $\sum_{k\ge0}L^k{\bf1}$ is finite by the path split just described. This vector $z\ge1$ satisfies $Lz=z-{\bf1}$. The mean update contracts in the maximum norm weighted by $z$. Its iterates converge uniformly to the stationary conditional mean for Lipschitz tests, by the oscillation bound used in §1. Telescoping for two exterior conditions sums the direct row times $(I-L)^{-1}$. One can first split finite nonnegative paths and then pass to their increasing sums. This avoids assuming convergence of the perturbed recursion.

We now bound those path sums. Delete $E$ first. Give a path ending at $i$ its physical weight $v_i$. Let $z$ be the resulting total price starting just after **any** entry to any free singleton, including an unpinned rung deep in a child. Paths staying inside its present subtree cost at most the terminal row of §3. By nearest-plaquette geometry the first exit from a child goes to a parent spoke. For a normal or end spoke $i$ the weighted first-exit price is at most $x l_i A$ with parent weights $l$. For a rung it is at most $xP$. These are the complete return row of §3 with its last Wilson factor restored. For a start already inside a child no entrance factor is charged. In particular these estimates apply even if the pin chosen for a polymer entry lies far away.

Take $J_*=36/5$. At a root spoke the price per $l_i$ is at most $W\le J_*$. At a child spoke, splitting at the first exit bounds it by $U+x A J_*\le J_*$, since $3.8+0.11(4.25)(7.2)=7.166$. By induction down the chain of ancestors this includes every later return and re-entry. An arbitrary child rung costs at most $Y+xP J_*=11.2904<12$. A child end spoke costs at most $\lambda J_*=8.64$, and the root bounds are smaller than 12. Thus
$$
              1\le v\le z=\sum_{k\ge0}M^kv\le12{\bf1}.
$$
This price includes all ancestor rows. The exterior Wilson entrance has total price at most the §3 event price $R^x_{Bj}$.

Now restore $E$. For each state with link $i$, (14) gives
$(Ez)_i\le12\sum_{u\ne i}L_{ui}\le12\rho_1\le12\rho_1v_i$.
Since $z=v+Mz$, $z/(1-12\rho_1)$ is a supersolution with terminal $v$ for $M+E$. Iteration from zero bounds every perturbed path sum. At the entrance this gives the full directional price
$$
          R_{Bj}\le\frac{R^x_{Bj}+12\sum_{u\in B}L_{uj}}{1-12\rho_1}.          \tag{15}
$$
The term with $L_{uj}$ pays a full price even for an exterior change entering a grandchild. Applying the profile and cover count of (8) to (15) proves (13).

**PROVED.** One closed square ball, including its boundary, is
$$
 \beta\le219/500,\quad \omega\le1/2000,\quad
 s=1+1/20000,\quad \rho_s\le1/2000,\qquad q_s^{\rm strip}<99/100 .              \tag{16}
$$
It contains the proposed $1/30000$ mixed budget at this decay rate. It also contains the ball $r\le1/2000$ of (1). The weight on $L$ supplies exponential decay for polymers of unbounded range. For the hand check use $e^{1/1000}\le1000/999$ and $\sqrt3>3/2$, which give $K(1/2000)<251/1000$. Thus $x\le(219/500)(251/1000)<11/100$. Also $n_+/\min_j(n_jv_j)=160/153<21/20$ and $s^{11}\le(1-11/20000)^{-1}<1001/1000$. Substitution in (13) gives
$$
     \frac{1001}{1000}\,\frac{83/85+(21/20)(12/2000)}
                                         {1-12/2000}<99/100 .
$$
Only small rational products enter this comparison. The earlier unweighted proposal did not impose decay on a jump to a distant link. Its unweighted budgets give contraction via (15). The positive rate in (16) uses the weighted budget.


### Extending the interval in beta

**PROVED.** Each step of a Wilson path moves the base site by at most one. A polymer jump from $i$ to $u$ costs the distance weight $s^{d(i,u)}$. Thus one can put the distance weight **on each step** of (14). The triangle inequality pays the profile ratio from the first input to the last link. This gives a sharper test without the prefactor $s^h$ in (13). It also permits a larger Wilson slope. In fact the proof gave $z_i/v_i\le36/5$ in every state. This follows for a normal from $J_*$, for an end from $\lambda J_*/v$, and for a rung from $11.2904/v$.

Set $x_*=11/100$ and $\tau=\max(1,s\beta K(\omega)/x_*)$. Use $M,z$ at $x_*$. The increased Wilson price costs $(\tau-1)Mz=(\tau-1)(z-v)\le(31/5)(\tau-1)v$. The distance-weighted polymer price costs at most $12\rho_s v$. At the exterior the Wilson entrance costs at most $\tau R^{x_*}_{Bj}$. Hence in (9) and (10) one may use
$$
 q_*=\frac{(83/85)\tau+12(160/153)\rho_s}
              {1-(31/5)(\tau-1)-12\rho_s} <1                                  \tag{17}
$$
for $N=8$, with positive denominator. Applying (17) means using the weighted **sum of paths** to the test in (9). There is no assumption that an exterior jump goes only one block diameter.

For example $\beta\le11/25$, $\omega,\rho_s\le1/2000$, $s=1+1/20000$ give $q_*<999/1000$. Indeed $K<1/4+126/10^6+168/10^6<2503/10000$, by the same exponential bound as in (16). Thus $\tau\le(20001/20000)(2503/2500)<1+13/10000$. In (17) use $160/153<21/20$. The numerator is at most $(83/85)(1+13/10000)+63/10000$. The denominator is at least $1-(31/5)(13/10000)-6/1000$. Their ratio is less than $999/1000$, by cross multiplication.

The open beta interval of this hand certificate extends to
$$
                 \beta<\frac{11}{25}\frac{306}{305}
                      =\frac{3366}{7625}.                                      \tag{18}
$$
This is the limiting radius of test (17) as $s\downarrow1$ and $\omega,\rho_s\downarrow0$. It follows by solving $(83/85)\tau+(31/5)(\tau-1)<1$. Every strict point admits a positive norm radius and a positive decay rate. For fixed $s,\omega,\beta$, the full certified range of the mixed budget in (17) is
$$
 0\le\rho_s<
 \frac{1-(31/5)(\tau-1)-(83/85)\tau}{12(1+160/153)}.
$$
The numerator must be positive. At the end of (18) the test has zero margin.


## 5. Infinite volume and the finite-time correction

**PROVED.** A fixed interaction on $\mathbb Z^4$ satisfying (1) and one of the strict tests above has a unique Gibbs state. Its local covariance satisfies the same bounds. Here is the boundary argument. On a cube of side $L$, identify opposite faces to make a reference torus. Keep the polymer terms supported inside the cube with their original incidences. One may instead retain just the terms with $|X|\le k=\lfloor L/8\rfloor$ that have a lift wholly inside it. Complete the Wilson signs at the seam arbitrarily. This torus still obeys (1) and the same influence budgets, since the budgets sum bounds term by term. For a fixed interaction with a two-budget bound, truncation cannot increase $\omega$ or $\rho_s$.

Restrict any infinite-volume Gibbs state to the links based in that cube. For a block at distance greater than $k+h+2$ from the cut, its conditional law has the reference Wilson terms and the same retained polymers. The discarded terms there have total absolute value at most $br\,2^{-k}$. Conditional on the full infinite exterior, total variation from the reference block kernel is at most $br\,2^{-k}$, by the log-tilt estimate. Averaging over omitted coordinates preserves this bound. A block nearer the cut has total variation at most one. Telescope the expectations of $P^jF-P^{j+1}F$ under the restricted state, using (9). Each block defect multiplies the conditional oscillation of $P^jF$. For $F$ in a fixed central support, the blocks nearer the cut cost at most a fixed multiple of $s^{-L/4}$ for all sufficiently large $L$. There are at most $4L^4$ blocks in the covers used here. The error is bounded by a constant times $L^4(s^{-L/4}+2^{-k})$. For the single-link test take singleton blocks in this proof. Any two Gibbs states therefore agree on every local Lipschitz test. Such tests determine the cylinder laws on the compact spin spaces. Existence follows by compactness of the product and convergence along a subsequence of finite-box laws. The conditional kernels of a fixed finite set are continuous on continuous tests, since its omitted interaction tail tends uniformly to zero by (1). Passing the conditional identity to the subsequence gives a Gibbs state. The finite-volume covariance bound passes to local Lipschitz tests. For bounded Borel tests the conditional density on a fixed finite set $S$ is bounded by $e^{|S|(12\beta+2r)}$ relative to product Haar. This follows by adding its at most $6|S|$ Wilson oscillations and its polymer oscillations. The bound is uniform in the exterior and in volume. Approximate each test in Haar $L^1$ by continuous Lipschitz tests with the same support and range bounds. Apply the bounded-test estimate from §1 to the approximants and pass to the limit.

**PROVED for period-compatible actions.** The full IR-X at CT4d compares partition functions on different time periods. We specify the necessary input. At fixed spatial side $n$, write $Z_z(t)$ for a positive partition function of period $t$ in centre sector $z$, and $Z_0^{\rm av}(t)$ for their average with fixed probability weights. This includes the eight equal weights. Use Haar probability as above. Require the following compatibility, including the additive constants in the log density.

- For each $k<t/2$, the terms with $|X|\le k$, with their multiplicities, come from the same local terms on the infinite-time cylinder. Use time translates of one family. A term of size at most $k$ has a lift whose base times span at most $k$ consecutive steps. The Wilson plaquettes are also the same lifts.
- In a sector place its twist across the cut at time zero. Away from that cut the short terms agree in every sector. Translation of time followed by moving the cut back is a Haar-preserving change of variables carrying each short term and each plaquette to its translated term. An untwisted translation-covariant interaction is one example. The same two properties must hold after truncation and multiplication of the action by a number in $[0,1]$.

These are explicit hypotheses on unnormalized interactions. For example, at $\beta=0$ adding $R_{\{i\}}=c(-1)^t$ at each link leaves the product Haar law at every period, with norm $2|c|$. It changes $t^{-1}\log Z(t)$ to $4n^3c(-1)^t$. Thus clustering on a sequence of separate tori cannot alone pay IR-X. Carbon §6.4 supplied the common-lift, seam and interpolation method. We use its comparison with the new direction-wise constants. [Carbon's period comparison](gap-crux-carbon.md) · [CT4d(E)](gap-cont-ct4-fable.md)

Assume (1) and a uniform strict test on the action multiplied by $\theta\in[0,1]$. All the explicit boxes in this note have this property. Let $q<1$ be the upper bound in that test, and use $s>1$ from the spatial estimate. Write $g=1$ for the single spatial plane, and $g=4$ for singleton blocks. For the latter take $D=2,\ n_-=1$. For $a\ge48$ and all admissible spatial sides,
$$
 \begin{split}
 p_n&=\lim_{t\to\infty}t^{-1}\log Z_0^{\rm av}(t),\\
 \big|\log Z_0^{\rm av}(a)-a p_n\big|&\le C n^3 a\,\Omega^a,\qquad
 \Omega=\max(2^{-1/16},\,s^{-1/8})<1,\\
 C&=16r+\frac{8Dg(6\beta+r)}{n_-(1-q)\log s}.                                \tag{19}
 \end{split}
$$
In particular set $n=512a$ **after** taking the fixed-$n$ limit. This gives $C\,512^3a^4\Omega^a$. One may replace $C\Omega^a$ by $(\sqrt\Omega)^a$ once $a\ge2\log\max(1,C)/(-\log\Omega)$.

To prove (19), compare any two periods $t\ge a$, in any two sectors. Truncate both polymer sums at $k=\lfloor a/16\rfloor$. Each change of $t^{-1}\log Z(t)$ costs at most $4n^3r\,2^{-k}$, by (1) and the count of links. This also holds for the logarithm of the sector average by positivity. The two truncations together cost at most $16n^3r\,2^{-a/16}$.

For the short actions interpolate from zero to full strength with $\theta$. Anchor each term at its earliest lifted base time and each plaquette at the start of its time span. A short support lies in an arc much shorter than half a period, so its start is unambiguous modulo the period. By translation and cut covariance, the derivative of $t^{-1}\log Z_z(t)$ is the expectation of the anchored slice at $j=\lfloor a/2\rfloor$. Its support $S$ has base times within $k+1$ of $j$. This slice is identical for the two periods and all sectors. Each of its link seminorms is at most $6\beta+r$. There are only six plaquettes at a link. For the polymer terms use the sum in (1). The derivative for the average of sectors is a convex combination of these means.

Retain the long torus links whose base times are $0,\ldots,a-1$, and regard them as variables on the short torus. A block with layer farther than $k+3$ from the cut has the same conditional kernel for the short action and this marginal. Indeed the block bases are in its layer or the preceding layer. Every short term or Wilson face meeting it stays inside the retained strip and agrees there. Condition first on the full exterior in the long torus, then on the retained exterior. All other blocks are within $k+3$ layers of the cut. Their base times are at time distance at least $\lfloor a/2\rfloor-(k+4)-(k+1)\ge a/4$ from $S$ when $a\ge48$. The singleton cover also obeys these layer bounds.

Apply (9) on the short torus using just periodic time distance in the profile. It is bounded by the distance already paid for in (2), (8) or (17). Telescope against the retained marginal as in the uniqueness proof. Good blocks contribute zero. Each other block contributes at most its whole oscillation. There are at most $g n^3a$ blocks, so the difference of the two slice means is at most
$$
       \frac{Dg(6\beta+r)}{n_-(1-q)}n^3 a\,s^{-a/4}.
$$
Use $a\,s^{-a/4}\le (8/\log s)s^{-a/8}$, from $u e^{-u}\le1$. Integrate the derivative difference from zero, where both partition functions are one. The bound is uniform in the two sectors, so their convex combinations satisfy it too. Restoring the discarded tails gives $|a^{-1}\log Z_0^{\rm av}(a)-t^{-1}\log Z_0^{\rm av}(t)|\le Cn^3\Omega^a$ for **every** $t\ge a$. This proves the Cauchy limit and (19).


## 6. Radius in the polymer norm and a larger spatial square

**PROVED.** At the requested $\beta=219/500$, the sharper test (17) also permits
$$
      \omega\le1/500,\qquad \rho_s\le9/10000,\qquad
      s=1+1/20000,\qquad q_*<999/1000 .                                       \tag{20}
$$
Indeed $e^{2\omega}\le250/249$ and $\sqrt3>12/7$. Thus $K\le1/4+1/(8\cdot249)+1750/(48\cdot249^2)<2511/10000$. The product $s(219/500)(2511/10000)<11/100$ makes $\tau=1$. Insert these fractions in (17). In particular $r\le9/10000$ suffices. At $\beta=11/25$ the box after (17) uses $r\le1/2000$. Choosing a smaller radius buys a larger beta or rate as specified there.

**PROVED using a CITED Wilson certificate.** The whole-block estimate (8) transfers other strict Wilson bounds. Suppose $1\le v_i\le3$, $n_+/n_-\le2$, and the Wilson coefficient in (5) is at most $1-\Delta$, with $0<\Delta\le1$. Then take
$$
       r\le\frac{\Delta}{64b},\qquad s=1+\frac{\Delta}{8h},\qquad
       q_s\le1-\frac{\Delta}{2}.                                                \tag{21}
$$
Put $u=br$. By (1), $p,\omega,\rho_s\le r$ and $D\le6b$. The multiplier of $\alpha_0$ in (8) is at most $(1+6u)/(1-2u)\le1+\Delta/7$. The additive cost inside its brackets is at most $6u\le3\Delta/32$. Their sum is at most $1-3\Delta/4$, and $s^h\le(1-\Delta/8)^{-1}$. This proves (21).

As a separate check on existence of a ball at $11/25$, (21) with $\Delta=2/85,\ b=400,\ h=11$ gives $r\le1/1088000,\ s=1+1/3740$. This shares the Wilson hand certificate of §3. Its perturbation proof uses only the normalized joint density (6).

For a concrete larger beta use Carbon row 1885, Theorem 2.4, on a spatial square with $N=2^{40}$. Its two planar periods must be at least $N+2$. Take the other periods at least six. For $0\le\beta\le5041/10000$, let
$$
 Q=\frac{\mathtt{bulkNum2L}(\mathtt{data5041},\mathtt{x5041Num},
              \mathtt{cs5041Num},\mathtt{cc5041Num})}
            {\mathtt{bulkDen2L}(\mathtt{data5041})}
              +\frac{46135}{2147483648},\qquad \Delta=1-Q .
$$
These are explicit rationals defined in the linked Lean file. Its theorem $\mathtt{bandStrongEdge\_5041}$ gives $Q<1$. Use (21) with $b=6N^2+2N,\ h=N+3$. This is an effective-action ball at $0.5041$. The strong aspect restriction and its much smaller polymer radius belong with this number. As a size bound requiring only the strict inequality, the denominator in the comparison is at most $10^{47}2^{74}<2^{234}$. The bulk denominator is at most $10^{15}(10^{16})^2$ and the error denominator is $2^{34}2^{40}$. Hence even the simple choice $\Delta=2^{-234}$ works in (21). The displayed $1-Q$ gives the larger radius.

Here is a hand way to validate the finite-square tail used for that import. It avoids the three incorrect walk rows identified by Opus in F7. At $\beta_*=5041/10000$, the kernel-checked enclosures give $c_{\rm self}<128/1000$ and $c_{\rm cross}<16/1000$. These are upper prices per staple kick to two paired normal spokes, uniform for $0\le\beta\le\beta_*$. Put $y=51/400$ and $t=5041/5100$. Then
$$
  (128/1000)(1-y^2)<ty,\qquad (16/1000)(1-y^2)<ty^2 .
$$
Divide each paired transition price by $t$. A kick entering the first normal can then be priced by the unpaired paths ending there, $y+y^3+\cdots$. Its partner can be priced by $y^2+y^4+\cdots$. In each path these additional moves alternate within the same pair. The other two links of the pair plaquette are fixed. Kicks common to two exterior staples are split by the triangle inequality, as in Theorem 2.4. A singleton price divided by $t$ is at most $y$. To see that paths are counted correctly, collapse every maximal visit to a fixed pair into one visit, retaining its entrance and last member. In a row of fixed pins this recovers the original paired path. A transition to another child or back to a parent is kept at that boundary. The argument applies recursively inside each such visit. Thus the whole rescaled sum is bounded by the unpaired majorant at $y$, which costs less than 7 per exterior event by row 1854, §2. In particular the bound $20t^\ell$ for paths of at least $\ell$ weak steps is valid. Here a paired step changes the axial section by at most one, since its two normals share a section. The original short-path and boundary count of row 1854, §4, now gives the finite loss used in $Q$. This uses the checked Bessel bounds and bulk table plus a hand comparison for the tail. [Carbon's construction](gap-band-carbon.md) · [Check F4–F10](gap-band-carbon-check-opus.md) · [Absolute walk bound](gap-strong-bigblock-astra62.md) · [Finite certificate](../carbon5/BandStrongEdges.lean) · [Kernel receipt](../carbon5/RECEIPT-BandStrongEdges.md)

**ARGUED, conditional extensions.** Formula (21) also specifies the radius that would follow from Agy's Wilson coefficients at $0.4838$ on $N=8$ and $0.5065$ on $N=2^{40}$. For the first, the finite directional systems have an exact Python replay. For the second, $\mathtt{agy\_bulk\_5065\_cert}$ checks seven bulk conditions with a supplied table of pair prices. Its statement assumes those numerical prices through the data definitions. It does not verify their 64 analytic enclosures. A check for the first extension must verify the finite-square supersolutions and their geometry. For the second it must connect the bin enclosures to the checked table and bound the finite-square tail for its paired rungs. These computations supply no larger endpoint in this note. [Agy §2](gap-crux-agy.md) · [Check F9](gap-crux-agy-check-opus.md) · [Bulk theorem](../agy-crux/StrongEdgeAgy.lean)


**PROVED.** There is a larger radius in the single norm (1) on the square geometry. Its graph has no cycle of length below four. Every gauge-invariant function on a forest is constant, since vertex rotations can set all its links to the identity. Thus only $k=|X|\ge4$ contribute to $\omega,p,L$. From (1),
$$
  \omega,p\le r/64,\qquad
  \rho_s\le r\sup_{k\ge4}\frac{k-1}{k}\frac{s^{k-1}}{2^k}
       =\frac{3s^3}{64}r<\frac{47}{1000}r
       \quad (s=20001/20000).
$$
The ratio of successive factors is $s k^2/[2(k^2-1)]<1$. This controls genuine arbitrarily long polymers. It makes no symmetry assumption on their coefficients.

- At $\beta\le219/500$, take $r\le1/50$. Then $\omega\le1/3200$, $\tau=1$ by (20), and $\rho_s\le47/50000$. Equation (17) gives $q_*<9999/10000$.
- At $\beta\le11/25$, take $r\le1/64$. Then $\omega\le1/4096$, $\rho_s\le47/64000$. Since $e^{2\omega}\le2048/2047$, one has $K\le1/4+1/(8\cdot2047)+2048/(6\cdot2047^2)$, hence $\tau<1+63/100000$. Formula (17) again gives $q_*<9999/10000$.

For the single-link geometry all periods are at least three, so nonconstant terms have $k\ge3$. At $s=201/200$, the same estimate gives $\omega\le r/24$ and $\rho_s\le s^2r/12$. Thus (3) allows $r\le7/30$ on this geometry.

For both square comparisons use $160/153<21/20$ and multiply by the positive denominator of (17).


A concrete perturbation in the original coordinates is Agy's adjoint plaquette term $(\beta_A/3)(|\operatorname{tr}U_p|^2-1)$. Its six incident terms give $\omega\le4|\beta_A|$. For each shared plaquette the difference of the two squared quaternion projections has oscillation at most $(8/3)|\beta_A||\Delta U_j|$. Indeed the two projections have difference matrix $aa^\mathsf{T}-bb^\mathsf{T}$ with eigenvalues $\pm\sqrt{1-(a\cdot b)^2}$ on their span. This gives $\rho_s\le24s|\beta_A|$. Thus (20) includes $|\beta_A|\le1/27000$ at $219/500$. The box after (17) includes $|\beta_A|\le1/50000$ at $11/25$. [Adjoint example in Agy §3.3](gap-crux-agy.md)

## Verification

The new square certificate is the hand table (11)–(12), the event count, and the positive path bound (15). The exact rational comparisons are also encoded in a standalone Lean input. Lean, Lake and Elan were unavailable on this runner. The new input has no kernel receipt. The shared numerical lease was held by another row when requested, so this session started no numerical job. No computed output from this session is a premise. For the larger square the existing Lean 4.36.0 receipt reports no axioms for the rational-enclosure and bulk theorems used above. The checked file's SHA-256 starts with `0eab55857a943cfc`, matching the receipt. The analytic coupling and the finite-square transfer are hand arguments. [New arithmetic source](../ym4d-irx/StripBounds.lean) · [Existing kernel receipt](../carbon5/RECEIPT-BandStrongEdges.md)

## Ladder update

| Effective-action strong end | Polymer radius in (1) | Geometry and output |
|---|---:|---|
| Single link, $\beta\le21/100$ | $7/30$ | All periods at least three. Rate $\log(201/200)$, (3)–(4). |
| Spatial square, $\beta\le219/500$ | $1/50$ | Two planar periods at least ten, other periods at least six. Rate $\log(20001/20000)$, (10), (17), (20). |
| Same square, $\beta\le11/25$ | $1/64$ | Same geometry and rate. On both square rows use $q=9999/10000$ in (10). Every strict $\beta<3366/7625$ admits a positive radius and rate by (17). |
| Large spatial square, $\beta\le5041/10000$ | $(1-Q)/(64b)$ | Two planar periods at least $2^{40}+2$, others at least six. Rate and prefactor from (10) and (21). |

Each row covers the stated real effective actions at fixed lattice coupling, with fixed plaquette signs. For the compatible time-period families of §5, (19) also supplies the CT4d(E) thermal bound at $n=512a$. Entry of an actual blocked trajectory into these balls, including period compatibility and control of its vacuum constants, remains open. The calibrated continuum clustering input remains open.

RESULT: The repaired anisotropic strip proves effective-action clustering through beta 11/25 with norm radius 1/64, and through 219/500 with radius 1/50. Compatible time-period families satisfy IR-X. The large-square endpoint is 5041/10000 on its stated periods. RG entry remains open.
