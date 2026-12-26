## Repo search

Row 1763. Research text at `7e79a610d3a1`. The Nov 8 search covered main and PRs 10114, 10133, 10134 and 10141. Row 1757 records the later search for this well on those five refs. I checked the nonconvexity example on main (`gap-skeleton-max-b.md:199`, `8b11ae2bb95e`) and the gauge-copy and small-field results on PR 10114 (`MINCB55.md:475`, `SF.md:2034`, `f76f6c649cff`). They concern a different Hessian or one gauge orbit. The open registry has no other owner for the kernel check. [Search digest](prior/repo-search-2026-11-08.md)

The printed certificate comes from row 1753, §5.2, by Claude Fable. Row 1757 checked the same data with rational polarization and integer elimination. Its hand example uses different staples. The work here starts at the kernel obligation on the printed data. [Row 1753](gap-cont-wellsearch-fable.md) · [Row 1757](gap-cont-wellsearch-fable-check-astra62.md)

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the Wilson conditional law and the quaternion trace convention in outline lines 2094–2110 and 2775–2780 at `31a47c543775`. CA-I 450–465 gives the oriented plaquette product. I checked the neighboring rows in index chunks 02 and 03, the 4.12 index and CA-I 42951–42960. Outline 5653–5661 and obligations line 220 concern a regular constrained background. They supply no certificate for this soft block. [Outline index](sa-index/README.md) · [Wilson conventions](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L450-L465)

## The fixed block

The plan was to identify the action, check its first and second variations, prove strict descent on the twelve spheres, and compare the two heights. The Lean file contains all the data. [WellCert.lean](../lean/well/WellCert.lean)

Take $a=b=1$ and $V=(1,1,1,-1)$. The coarse holonomy is $-1$. Each fine term is the real part of $S_i B_i A_{i+1}\overline{S}_{i+1}$, with cyclic indices. Add the real parts of $A_iB_i$ with signs $+,+,+,-$, then add the twelve terms $f_l\cdot U_l$. This fixes the sign of the action being maximized.

The 24 seed vectors and 12 strengths match the printed rationals component by component. For each printed seed $w$, the link is $w^2/(w\cdot w)$. Multiplying the seeds by 64 leaves the link value unchanged. For link $l$, evaluate the interaction with that slot set to each quaternion basis vector and subtract its zero-slot value. These four differences give $I_l$. The staple is $f_l=c_l U_l^*-I_l$. Lean checks all 24 unit norms, all twelve positive $c_l$, and the field identity $f_l+I_l=c_l U_l^*$. It checks $\lVert f_l\rVert<33/100$ on boundary links and $\lVert f_l\rVert<12/100$ on spokes.

## The strict maximum

1. At each link put $r=(1+|x|^2/4)^{-1}$ and multiply $U_l^*$ on the right by $(2r-1,rx)$. This quaternion has unit norm. For a relative unit quaternion $(s,v)$ near $(1,0)$ the inverse is $x=2v/(1+s)$. This gives all 36 tangent coordinates. Lean checks the inverse and its continuity at the center.
2. Lean differentiates the eight signed words and the fixed staple terms. All 36 first derivatives vanish. For every direction $v$, the second derivative at zero along the chart line $tv$ equals $v^T H v$. The entries of $H$ are rational. The proof also gives the exact action difference as its linear term plus $x^T H(x)x/2$, where $H(x)$ is continuous and $H(0)=H$.
3. Let $B$ be the integer table `factors` divided by $10^7$. Lean checks each of the 666 entries on and above the diagonal and proves symmetry. The exact bound is
   $$
   |H_{ij}+(BB^T)_{ij}+10^{-3}\delta_{ij}|<10^{-5}.
   $$
   The Gram form is a sum of squares. An error matrix bounded entrywise by $\epsilon$ contributes at most $36\epsilon\sum_i v_i^2$. Thus $v^T H v<0$ for every nonzero real $v$. Mathlib also gives positive determinants for all 36 leading principal submatrices of the rational matrix $-H$.
4. The strict entry bounds hold on a common neighborhood by continuity. The exact remainder gives strict descent there. The inverse chart carries this comparison to every nearby admissible physical configuration. With the same staples, Lean proves
   $$
   F(U^{**})-F(U^*)>\frac{212853}{10000000}.
   $$
   This is a difference of heights. The escape depth requires a bound on a separating shell.

Lean uses the unit-quaternion model of SU(2) cited above. The theorem covers the full tangent space at fixed exterior. A continuous symmetry of that action cannot give a nonzero null tangent at this point. No choice of a gauge slice enters the check. Corollary W1’s construction of an exterior collar, W2’s persistence under changes of the exterior and holonomy, and W3’s scaled shell depth and Poincaré bound are outside the Lean statement. The second candidate at $a=61/100$ is also outside it. The result grants no audit or physical status.

## Kernel receipt

Lean 4.36.0 (`611c117bfaf7`) checked the file with Mathlib `fc4f59e577fe`. The SHA-256 of the Lean source is `0fd84d7fea72b336985b9ff8bc13a9d901577256406e00ae5de80dfd106e1deb`. The lane project pins Lean 4.33.1 and Mathlib `0df444a360ea`. The same source also passed on that exact pin (Lean commit `819816b2e0a3`).

| Kernel | Exit | Elapsed | macOS peak physical footprint | Minimum free |
|---|---:|---:|---:|---:|
| Lean 4.36.0 | 0 | 325.61 s | 1,437,224,976 bytes | 64% |
| Lean 4.33.1 | 0 | 358.20 s | 1,560,450,616 bytes | 66% |

The build guard sampled the sum of Darwin physical footprints for the process groups. It stops the run at 5.4 GB or on a system-wide free-memory reading below 40%. The final checks ran in series. Both runs used one Lean thread, a 6000 MB internal allocation limit and a 131072 KiB thread stack. The independent high-water reading in the table comes from macOS `time -l`. Peak resident set size is a different counter.

The trusted base is the Lean kernel, its core arithmetic and the imported release Mathlib environment. An untrusted calculation proposed the integers in `factors`. The kernel checks their products and the resulting inequalities on the specified action by exact conversion. No numerical eigenvalue or external factorization is a premise. The file uses neither `decide` nor `native_decide`.

During development, a whole-triangle check hit its heartbeat budget. Another reached a 3500 MB internal limit at a measured 1.29 GB of physical memory. The final proof splits the rows and uses verified sparse coefficient rules.

From the matching Mathlib environment, the compiler invocation was `lean -j1 -M 6000 -s 131072 <lane>/lean/well/WellCert.lean`. The scratch directory `/tmp/sa-gap-cont-well-lean-astra62.9tzGIR` holds both full logs, `rows436.log` and `rows433.log`. The source contains every witness needed for a new check.

### Axiom output

Both kernels printed these same 112 lines, one for each named theorem.

```text
'WellCert.radius_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.rho_den_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.linear_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.linear_scale' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.form_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.form_scale' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.form_outer' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.form_slot' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Expr.value_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Expr.kernel_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Expr.first_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Expr.expansion' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Expr.continuous_radius' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Expr.continuous_rho' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Expr.continuous_value' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Expr.continuous_kernel' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.error_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.gram_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.form_diag' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.descent_of_gram' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.unit_table_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.field_table_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.isum_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.gram_cast' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.positive_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.action_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Sparse.val_plus' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Sparse.val_scale' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Sparse.val_times' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Sparse.val_neg' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Sparse.d_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Sparse.dd_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.read_write' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.write_read' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.one_slot' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.radius_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.LineJet.add' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.LineJet.neg' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.LineJet.mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.ray_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.radius_ray' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.rho_jet' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.line_derivatives' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.chart_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.value_chart' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.norm_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.norm_stereo' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.unit_points' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.dot_cast' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.admissible_points' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.admissible_chart' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.inverse_axis' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.relative_center' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.inverse_center' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.relative_unit' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.reconstruct' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.hess_symmetric' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.residual_symmetric' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r00' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r01' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r02' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r03' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r04' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r05' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r06' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r07' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r08' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r09' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r10' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r11' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r12' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r13' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r14' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r15' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r16' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r17' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r18' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r19' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r20' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r21' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r22' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r23' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r24' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r25' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r26' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r27' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r28' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r29' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r30' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r31' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r32' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r33' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r34' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.Rows.r35' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.checked_triangle' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.gram_error' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.gradient_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.negative_hessian' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.chart_strict' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.local_field_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.strength_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.staple_cap' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.central_holonomy' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.height_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.physical_point' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.continuous_relative_scalar' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.inverse_continuousAt' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.well_of_chart' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.WELL' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.physical_variations' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.rational_posDef' depends on axioms: [propext, Classical.choice, Quot.sound]
'WellCert.positive_leading_minors' depends on axioms: [propext, Classical.choice, Quot.sound]
```

RESULT: Both Lean kernels checked Theorem WELL for the printed fixed staples. Open-set persistence and depth scaling remain outside this certificate.
