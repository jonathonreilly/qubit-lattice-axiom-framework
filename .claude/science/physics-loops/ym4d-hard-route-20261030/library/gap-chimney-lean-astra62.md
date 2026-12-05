# Repo search

FINISH row 1789. Research text at `736b6ad62ebe`.

The lead's November 8 digest searched main and PRs 10114, 10133, 10134 and 10141. It predates the chimney. I checked `research/mass-gap/library/gap-skeleton-max-b.md`, A8, on main at `8b11ae2bb95e`. On PR 10114 at `f76f6c649cff`, I checked the soft-route files `MINCB55.md`, lines 470–481, and `SF.md`, lines 2031–2041. They concern a Hessian sign, gauge copies and uniqueness on a small chart. Path searches on refreshed main and PRs 10133, 10134 and 10141 found no chimney certificate. The task-specific prior file is absent at `736b6ad62`. Registry rows R10 and R12 cover posterior covariance and coupling transport. [Lead's digest](prior/repo-search-2026-11-08.md) · [Open registry](open-registry.md)

Gemini 4 Neon supplied the chimney and its rational data in row 1783. Claude Opus 5.5 checked them with a separate arithmetic implementation in row 1786. Row 1763 checked a different twelve-link block with a coarse twist. This file reuses its chart, differentiation rules and exact Taylor identity. The new proof checks the nine chimney faces and their Bareiss certificate. [Neon §3](gap-o1step-neon.md) · [Opus item 1](gap-o1step-neon-check-opus.md) · [WellCert.lean](../lean/well/WellCert.lean)

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the ordered Wilson products and the conditional action in outline lines 240–260 and 427–434 at `31a47c543775`. CA-I 43098–43110 defines the constrained action and criticality. I checked these passages after looking up the objects in the index. The chimney data come from Neon. [Outline index](sa-index/README.md) · [CA-I index](sa-index/ca-4.12-4.19/README.md)

**Saved plan.** Match the signed Wilson action and the two printed points. Check the first derivatives, run Bareiss elimination, transfer the result to the twelve spheres, and record the axioms and memory use.

## Which well the kernel checks

At unit coupling, fix the outer staples in §3.3. Then the point $U^*$ is a strict local maximum of the conditional Wilson log density on the product of twelve unit quaternion spheres. Its Hessian is negative in every nonzero real tangent direction. At the same staples, $F(U^{**})-F(U^*)>218/10000$. Thus $U^{**}$ rules out a global maximum at $U^*$. The proof uses the unit-quaternion model of SU(2), in scalar-first coordinates. [ChimneyCert.lean](../lean/well/ChimneyCert.lean)

The vertices have coordinates $\{1,2\}\times\{1,2\}\times\{1,2,3\}\times\{2\}$. Every point on a straight coarse path in this cell has three coordinates divisible by four. The kernel checks that a vertex of the chimney, even after a change in any one coordinate, stays off that set. The free links therefore leave the coarse paths fixed. In particular the block calculation applies at $V=I$. Constructing an exterior with all $W_c=I$ requires a separate lattice argument.

The four bottom edges are $(1,1,1,-1)$. Their product is exactly $-1$ on the frozen **fine** square. The four top edges are one. The theorem `physical_wilson` checks (3.1) with those eight factors present. Explicit equalities for the four bottom edges and the real casts make the proof work on both Mathlib versions. It sums the four bottom faces, four top faces, the middle face, and the twelve outer terms $f_l\cdot U_l$. Here $F$ is the coefficient of $\beta$ in the log density, up to an additive constant.

A componentwise comparison matched all 96 seed coordinates, after dividing the stored integers by 128, and all twelve strengths to §3.3. For each seed, Lean computes $U_l=w_l^2/(w_l\cdot w_l)$. It checks all 24 unit norms. To find the interaction field $I_l$, it replaces the link in turn by each quaternion basis vector and subtracts the value with a zero link. The staple $f_l=c_l U_l^*-I_l$ gives total field $c_l U_l^*$ with $c_l>0$. Lean checks $|f_l|^2<325/100$ on the vertical links and $|f_l|^2<1/1000$ on the middle links. The hand construction in §3.2 imposes zero middle staples and a tighter vertical bound. The certificate covers the printed §3.3 family.

## From the matrix to a strict maximum

1. In each link chart put $r=(1+|x|^2/4)^{-1}$ and multiply $U_l^*$ on the right by $(2r-1,rx)$. The inverse at a nearby relative unit quaternion $(s,v)$ is $2v/(1+s)$. Lean proves the chart action equals the physical action. The 36 first derivatives vanish. As an orientation control, reversing only $M_0$ in the first bottom face makes exactly nine derivatives nonzero. Their zero-based indices are 0–5 and 24–26.
2. Put $H=F''(0)$ in these coordinates. The kernel checks the integer table $A=-D H$ with $D=6214652202101395582657033214385000$. An early check that multiplied scaled fractions hit the reduction-depth limit. The final check cross-multiplies the rational numerator and denominator at each upper-triangle entry and checks symmetry at each lower-triangle entry.
3. At a Bareiss step, let $p=A_{00}$, let $d$ be the previous pivot, and take $d=1$ at the first step. The next table $B$ must satisfy $d B_{ij}=p A_{i+1,j+1}-A_{i+1,0}A_{0,j+1}$. The kernel checks every such integer equality, the pivot row against the pivot column, both positive signs, and the previous pivot passed to the next step. This checks each exact division. Writing $x=(x_0,v)$ and $r$ for the rest of the pivot row gives
   $$p\,x^TAx=(p x_0+r^Tv)^2+d\,v^TBv.$$
   A nonzero tail gives a positive second term. For a zero tail and $x\ne0$, the square is positive. Applying this identity 36 times proves $-H$ positive definite on the full real tangent space. Every normalized pivot $p/(dD)$ exceeds $989/10000$. Pivot 33, counting from one, is below $99/1000$.
4. `physical_variations` identifies the quadratic form with the ordinary second derivative of the physical action along each chart ray. `rational_posDef` proves positive definiteness over the rationals. `positive_leading_minors` proves the sign of every leading principal determinant, including the full determinant. There is no nonzero tangent gauge direction to remove at this frozen exterior.
5. The exact Taylor remainder has a continuous matrix which equals $H$ at the origin. Compactness of the sphere of directions gives a common neighborhood of strict descent. The inverse chart transfers the comparison to all nearby admissible link configurations. `CHIMNEY_WELL` combines it with the exact higher witness.

## Scope

This proves clause 1 of CHIMNEY-WELL for the printed outer staple vectors, held fixed in plaquette units. It does not prove persistence on an open set of exterior configurations, the escape depth proportional to $\beta$ or its spectral-gap consequence, or realizability of the staples by a single lattice exterior. The staple caps and the path-disjointness test are checked inputs to the exterior argument. Neon gives the collar construction in §3.1 and the persistence and barrier arguments in §3.2. Opus item 1 gives their scope corrections. The fine bottom twist remains part of this example even when the coarse field is flat. This research text grants no status.

## Kernel receipt

The proof uses the Lean kernel, its exact arithmetic, and the matching core and Mathlib environment. The interpreter behind `eval%` proposes closed tables of numbers. The kernel checks the first table against the differentiated action, every following table against the integer recurrence, and the proof that accepted tables imply strict descent. Interpreter output alone certifies no sign. The file uses no `decide` or `native_decide`.

Both complete runs exited with code 0. The SHA-256 of `ChimneyCert.lean` is `415c61a17f3f11ea89a5f4f2a00f86e62e3eb4f63a3de358bc2faf0b19f967bc`. Both also rebuilt the pinned `WellCert.lean` dependency (SHA-256 `0fd84d7fea72b336985b9ff8bc13a9d901577256406e00ae5de80dfd106e1deb`).

| Lean | Mathlib revision | Chimney check | macOS peak physical footprint | Peak sampled across active builds | Minimum free |
|---|---|---:|---:|---:|---:|
| 4.36.0 | `fc4f59e577fe` | 364.45 s | 1,377,046,640 bytes | 2,824,562,680 bytes | 49% |
| 4.33.1 | `0df444a360ea` | 374.66 s | 1,788,991,272 bytes | 2,824,562,680 bytes | 49% |

The guard sampled Darwin physical footprint by process group. Its stop thresholds were a combined 5.1 GB and a system-wide free-memory reading below 40%. The table gives the kernel process high-water mark from macOS `time -l` and the separate aggregate guard reading. Lean used one thread, a 3900 MB internal allocation limit and a 131072 KiB thread stack.

For replay, use the matching Mathlib environment and the two sources in `lean/well/`. Compile `WellCert.lean` first with `lean -j1 -M 3900 -s 131072 -o "$mods/WellCert.olean" WellCert.lean`, where `$mods` is an empty module directory. Add that directory to the active Mathlib `LEAN_PATH`. Run `lean -j1 -M 3900 -s 131072 ChimneyCert.lean` under the footprint guard. The complete logs are [Lean 4.36.0](/private/tmp/sa-gap-chimney-lean-astra62.AcQ2EI/checked436.log) and [Lean 4.33.1](/private/tmp/sa-gap-chimney-lean-astra62.AcQ2EI/checked433.log).

### Axiom output

Each kernel printed 116 reports. Both use only `propext`, `Classical.choice` and `Quot.sound`. On 4.33.1 the 36 Bareiss step checks and their chain certificate use only `propext`. The other 79 lines agree.

<details>
<summary>Lean 4.36.0 — complete output</summary>

```text
'ChimneyCert.vertex_interior' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.collar_off_coarse_path' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.unit_table_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.field_table_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.action_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.chart_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.value_chart' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.unit_points' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.admissible_points' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.admissible_chart' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.inverse_axis' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.relative_center' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.inverse_center' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.relative_unit' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.reconstruct' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.gradient_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.local_field_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.strength_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.staple_cap' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.bottom_holonomy' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.physical_wilson' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.height_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.physical_point' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.continuous_relative_scalar' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.inverse_continuousAt' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.well_of_chart' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.reversed_gradient_support' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Bareiss.below_spec' depends on axioms: [propext, Quot.sound]
'ChimneyCert.Bareiss.pos_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Bareiss.rank_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Bareiss.square_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Bareiss.sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.denominator_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r00' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r01' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r02' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r03' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r04' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r05' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r06' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r07' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r08' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r09' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r10' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r11' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r12' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r13' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r14' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r15' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r16' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r17' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r18' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r19' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r20' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r21' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r22' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r23' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r24' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r25' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r26' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r27' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r28' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r29' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r30' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r31' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r32' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r33' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r34' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r35' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.checked_entries' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.scaled_entry' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok01' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok02' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok03' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok04' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok05' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok06' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok07' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok08' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok09' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok10' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok11' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok12' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok13' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok14' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok15' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok16' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok17' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok18' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok19' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok20' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok21' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok22' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok23' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok24' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok25' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok26' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok27' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok28' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok29' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok30' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok31' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok32' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok33' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok34' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok35' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok36' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.certificate' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.pivot_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.negative_hessian' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.strict_of_hessian' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.chart_strict' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.CHIMNEY_WELL' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.physical_variations' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.rational_posDef' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.positive_leading_minors' depends on axioms: [propext, Classical.choice, Quot.sound]
```

</details>

<details>
<summary>Lean 4.33.1 — complete output</summary>

```text
'ChimneyCert.vertex_interior' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.collar_off_coarse_path' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.unit_table_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.field_table_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.action_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.chart_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.value_chart' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.unit_points' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.admissible_points' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.admissible_chart' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.inverse_axis' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.relative_center' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.inverse_center' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.relative_unit' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.reconstruct' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.gradient_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.local_field_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.strength_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.staple_cap' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.bottom_holonomy' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.physical_wilson' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.height_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.physical_point' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.continuous_relative_scalar' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.inverse_continuousAt' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.well_of_chart' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.reversed_gradient_support' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Bareiss.below_spec' depends on axioms: [propext, Quot.sound]
'ChimneyCert.Bareiss.pos_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Bareiss.rank_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Bareiss.square_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Bareiss.sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.denominator_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r00' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r01' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r02' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r03' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r04' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r05' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r06' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r07' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r08' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r09' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r10' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r11' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r12' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r13' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r14' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r15' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r16' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r17' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r18' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r19' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r20' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r21' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r22' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r23' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r24' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r25' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r26' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r27' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r28' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r29' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r30' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r31' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r32' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r33' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r34' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Rows.r35' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.checked_entries' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.scaled_entry' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.Elimination.ok01' depends on axioms: [propext]
'ChimneyCert.Elimination.ok02' depends on axioms: [propext]
'ChimneyCert.Elimination.ok03' depends on axioms: [propext]
'ChimneyCert.Elimination.ok04' depends on axioms: [propext]
'ChimneyCert.Elimination.ok05' depends on axioms: [propext]
'ChimneyCert.Elimination.ok06' depends on axioms: [propext]
'ChimneyCert.Elimination.ok07' depends on axioms: [propext]
'ChimneyCert.Elimination.ok08' depends on axioms: [propext]
'ChimneyCert.Elimination.ok09' depends on axioms: [propext]
'ChimneyCert.Elimination.ok10' depends on axioms: [propext]
'ChimneyCert.Elimination.ok11' depends on axioms: [propext]
'ChimneyCert.Elimination.ok12' depends on axioms: [propext]
'ChimneyCert.Elimination.ok13' depends on axioms: [propext]
'ChimneyCert.Elimination.ok14' depends on axioms: [propext]
'ChimneyCert.Elimination.ok15' depends on axioms: [propext]
'ChimneyCert.Elimination.ok16' depends on axioms: [propext]
'ChimneyCert.Elimination.ok17' depends on axioms: [propext]
'ChimneyCert.Elimination.ok18' depends on axioms: [propext]
'ChimneyCert.Elimination.ok19' depends on axioms: [propext]
'ChimneyCert.Elimination.ok20' depends on axioms: [propext]
'ChimneyCert.Elimination.ok21' depends on axioms: [propext]
'ChimneyCert.Elimination.ok22' depends on axioms: [propext]
'ChimneyCert.Elimination.ok23' depends on axioms: [propext]
'ChimneyCert.Elimination.ok24' depends on axioms: [propext]
'ChimneyCert.Elimination.ok25' depends on axioms: [propext]
'ChimneyCert.Elimination.ok26' depends on axioms: [propext]
'ChimneyCert.Elimination.ok27' depends on axioms: [propext]
'ChimneyCert.Elimination.ok28' depends on axioms: [propext]
'ChimneyCert.Elimination.ok29' depends on axioms: [propext]
'ChimneyCert.Elimination.ok30' depends on axioms: [propext]
'ChimneyCert.Elimination.ok31' depends on axioms: [propext]
'ChimneyCert.Elimination.ok32' depends on axioms: [propext]
'ChimneyCert.Elimination.ok33' depends on axioms: [propext]
'ChimneyCert.Elimination.ok34' depends on axioms: [propext]
'ChimneyCert.Elimination.ok35' depends on axioms: [propext]
'ChimneyCert.Elimination.ok36' depends on axioms: [propext]
'ChimneyCert.Elimination.certificate' depends on axioms: [propext]
'ChimneyCert.Elimination.pivot_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.negative_hessian' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.strict_of_hessian' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.chart_strict' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.CHIMNEY_WELL' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.physical_variations' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.rational_posDef' depends on axioms: [propext, Classical.choice, Quot.sound]
'ChimneyCert.positive_leading_minors' depends on axioms: [propext, Classical.choice, Quot.sound]
```

</details>

RESULT: Both Lean kernels prove a strict non-global maximum for the printed twelve-link chimney at fixed staples, with zero gradient, 36 positive leading minors of −H, and a height margin above 218/10000. Exterior persistence, barrier scaling and exterior realization remain outside the formal result.
