# Repo search

Row 1815 starts at commit `6f1ff43a8`. The target-specific prior note is absent. This is a research note. It grants no status.

The lead's November 8 digest covers main and PRs 10114, 10133, 10134 and 10141. Its thirteen targets predate ISO-SD. I checked the registry and Lean tree at the lane pin. I also checked names on the five remote trees. Three nearby hits have different conclusions. Main's finite-clock Villain note, lines 79–94, uses discrete Abelian link angles. The identical `MASS_GAP_LOCAL_BLOCK_ASTRA.md` blob on PRs 10114 and 10133, lines 106–128, concerns a centered spatial loop and one-step transfer. PR 10141's `fp1.md`, lines 142–164, bounds a constrained flat curl energy. The two direct hits are the certificate and its replay. Row 1708 §3 gives the edge identity. Row 1787 §7 gives the two specialized equations, all block entries and all five integer duals. Row 1811 step 7 checks the Wilson derivation and obtains the same fractions by exact arithmetic. Its script did not invoke Lean. [Lead digest](prior/repo-search-2026-11-08.md) · [Row 1708](gap-largen-build-fable.md) · [Row 1787](gap-sk-dual-neon.md) · [Row 1811](gap-sk-dual-neon-check-opus.md)

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the Wilson plaquette convention in the outline, lines 240–268, and closedness of the reflection inequality in lines 525–549. CA-I 54228–54239 defines the weighted Wilson functional. The index search for ISO-SD, the loop equations and the named blocks gave no matching certificate. Both source files were fetched once at `31a47c543775`. [Outline index](sa-index/chunk-01.md) · [CA-I index](sa-index/ca-4.12-4.19/chunk-10.md)

The action, critical point and Hessian in the request belong to the fixed-exterior WELL of row 1753. Row 1763 already has their Lean proofs on the full 36-dimensional tangent space. This file reuses those declarations. The ISO-SD part has no critical-point input. [WELL receipt](gap-cont-well-lean-astra62.md) · [WELL source](../lean/well/WellCert.lean)

## Plan

1. Check the index, source equations, block order, certificate data and finite-volume conditions. Locate any separate WELL claim.
2. Encode the two equations and eight quadratic-form hypotheses on twelve real moments. Check each rational witness and the exact final inequality in Lean.
3. Check the scope of the action and Hessian request against the sources. Record the kernel axioms, resource limits and remaining hand inputs.

## Hypotheses and witnesses

The Lean source now contains the twelve coordinates, both equations (7.1), the box bounds and all eight symmetric blocks. For the eighth block it subtracts $t(u-1)$ from $u-q_{12}-v_p$. In an infinite-volume limit $t=0$. On an even cube of side $N$, equation (7.2) gives $t=2^{-k}$ for $k\ge1$ and $2^k+2\le N$. The index 2 in the loop equations is the SU(2) matrix size.

The source stores each of the 40 scaled matrices. A scratch script proposed a rational unit lower triangle and pivot vector for each one. Each Lean witness asks the kernel to check every matrix entry, every diagonal 1, every upper-triangular zero and every strict pivot inequality. The common trace lemma writes the dual pairing as the sum of the pivot times the primal quadratic form on the corresponding column. The five replay identities retain all twelve coefficients and the finite-volume term.

## Certified bounds

Here $u=x_1$ is the mean normalized plaquette trace for the isotropic Wilson law. Each entry applies to a moment vector satisfying the stated inputs. At side 34 the last certificate uses $k=5$. The other finite entries use $k=4$.

| Dimension and coupling | Infinite-volume subsequential limit | Even side $N\ge18$ | Even side $N\ge34$ |
|---|---|---|---|
| 4D, $\beta=2$ | $719/5003\le u\le8123/9999$ | $20365/157453\le u\le136665/166681$ | |
| 4D, $\beta=4$ | $u\ge1678/10001$ | $u\ge23787/156955$ | |
| 4D, $\beta=8$ | $u\ge1684/10001$ | $u\ge11605/78141$ | |
| 5D, $\beta=4$ | $u\ge809/6000$ | $u\ge11111/94167$ | $u\ge24055/190167$ |

Write $S$ for the twelve scaled coefficients at $t=0$, $r=\sum_{v=2}^{11}|S_v|$ and $\delta=Z_{\rm mono}t$ in the same scale. The box bounds give $0\le S_0+r+\delta+(S_1-\delta)u$. If $S_1>\delta$, then $u\ge(-S_0-r-\delta)/(S_1-\delta)$. If $S_1<\delta$, then $u\le(S_0+r+\delta)/(\delta-S_1)$.

The five values of $r$ are $13,11,19,28,83/3$. The first certificate gives

$$
0\le -1451+10006u+13-2643t(u-1).
$$

At $t=0$ this gives $719/5003$. At $t=1/16$ it gives $20365/157453$. The other lower bounds use the same sign of the coefficient of $u$. The upper certificate has coefficient $-9999-6697t$.

## Kernel check at 4.36.0

Lean 4.36.0 accepted the complete source on Mathlib `fc4f59e577fe`. All 34 axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The general theorem `certificate_bounds` proves both signed denominator formulas. The five concrete replays check the coefficients against the source matrices. The theorem `positive_duals` proves strict positive definiteness of all 40 matrices. The threshold comparison puts all three 4D finite lower bounds above $1/8$. In 5D the side-18 certificate is below $1/8$ and the side-34 certificate exceeds it.

The first prerequisite run used a search path whose first directory shadowed Mathlib on the case-insensitive filesystem. Reordering the path fixed it. A pilot found a missing real star-order import and needed explicit expansions of the finite sums. The full 4.36.0 run exited zero with warnings treated as errors. The first run at the older lane pin left literal matrix lookups at indices 2 and 3 unreduced. The final source invokes Mathlib's literal-vector simplifier explicitly for all five replay identities.

## Physical scope

ISO-SD starts with a normalized real moment vector, the coordinate bounds, two exact loop equations and the eight positivity conditions. For the Wilson law, row 1811 step 7 checks both equations by link integration and by the one-link Laplacian. It also checks the Gram entries, site and link reflection, the isotropic identifications, and the shifted-Hankel argument for the finite and limiting eighth block. These remain hand inputs. The Lean file proves the implication for every vector that satisfies them. It makes no assertion of convergence to a unique infinite-volume state. [Row 1811, step 7](gap-sk-dual-neon-check-opus.md#step-7-item-6-theorem-iso-sd-note-lines-304-403)

For WELL the file uses the fixed exterior and twelve rational unit quaternions from row 1753 §5.2. The score is the eight signed interaction terms plus the twelve fixed staple terms. At link $l$ the critical point is $w_l^2/(w_l\cdot w_l)$. The exact local field plus the staple equals the strength times that quaternion. The chart gradient is zero. The second derivative is strictly negative for every nonzero vector in the full 36-dimensional tangent space at fixed exterior. This covers all physical tangent directions there. Any infinitesimal symmetry of that fixed action would have zero tangent at the point. The proof uses row 1763's exact data and theorems. Its strict local maximum and higher competitor already have their own proof there. The exterior collar, persistence under changes of the exterior, and scaled shell depth lie outside this file. [Row 1753](gap-cont-wellsearch-fable.md) · [Row 1763](gap-cont-well-lean-astra62.md)

## Trusted base and reproduction

Lean's kernel checks the proof terms against the imported core and release Mathlib environments. The fixed-exterior section imports the lane's `WellCert.lean`, compiled from source in the same run sequence. Its source SHA-256 is `0fd84d7fea72b336985b9ff8bc13a9d901577256406e00ae5de80dfd106e1deb`. The factor generator supplies rational literals. Exact arithmetic checks them inside Lean. Neither proof source invokes `decide` or `native_decide`. The axiom reports below give the full dependency lists for the new theorems.

The SHA-256 of `IsoSD.lean` is `ad0c0f42afc21b2f418ab296da75ef05782e832a78542f541efb05b5bf940c0d`. A text comparison matched 40 matrices, ten scaled multipliers and all 60 coefficients to row 1787. It also matched each named theorem to one axiom report. [Lean source](../lean/isosd/IsoSD.lean)

To reproduce, use a matching Lean and Mathlib release. Copy both lane source files to a new build directory. Obtain Mathlib's search path with `lake env printenv LEAN_PATH` in its compiled project. Append the absolute build directory to that path. Run these commands in the build directory under the footprint guard.

```sh
lean -j1 -M 5500 -s 131072 -DwarningAsError=true -o WellCert.olean WellCert.lean
lean -j1 -M 5500 -s 131072 -DwarningAsError=true -o IsoSD.olean IsoSD.lean
```

The separate Darwin guard sums physical footprint across the build's process group. It reads the system-wide free percentage from `memory_pressure -Q`. It samples about every 0.1 seconds and kills the group at 5.2 billion physical bytes or below 40 percent free. The allocation flag `-M` is an additional limit. The raw compiler output, guard records and checked proof sources are in `/tmp/sa-gap-isosd-lean-astra62.ogwmRe`. The second release has its own `lane-pin.GNxN7z` subdirectory. The temporary Mathlib build caches were released after both import tests. The checked proof objects and logs remain.

A fresh consumer imported each compiled `IsoSD.olean`. It obtained the 4D limiting interval at coupling 2 and the strict 5D bound $u>1/8$ at coupling 4 on every even cube of side at least 34.

## Build receipt

Both kernels accepted the same source with warnings treated as errors. The older run uses the lane's Lake pin, Lean 4.33.1 with Mathlib `0df444a360ea`. The two runs use the same proof.

| Lean | File | Exit | Elapsed (s) | Peak physical bytes, macOS | Peak group sample (bytes) | Lowest free |
|---|---|---:|---:|---:|---:|---:|
| 4.36.0 | WellCert | 0 | 336.65 | 1,427,492,904 | 1,428,377,832 | 69% |
| 4.36.0 | IsoSD | 0 | 32.46 | 864,636,752 | 865,521,680 | 70% |
| 4.33.1 | WellCert | 0 | 362.39 | 1,582,487,168 | 1,583,372,096 | 70% |
| 4.33.1 | IsoSD | 0 | 14.58 | 981,046,504 | 969,299,368 | 70% |

## Axiom output

The 34 lines below are the verbatim output of the 4.36.0 run. The 4.33.1 run printed the same lines.

```text
'IsoSD.HasLDL.posDef' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.certificate_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.positive_duals' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.pairing_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.dualValue_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Lower4D2.factors' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Lower4D2.replay' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Lower4D2.estimate' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Upper4D2.factors' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Upper4D2.replay' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Upper4D2.estimate' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Lower4D4.factors' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Lower4D4.replay' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Lower4D4.estimate' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Lower4D8.factors' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Lower4D8.replay' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Lower4D8.estimate' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Lower5D4.factors' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Lower5D4.replay' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.Lower5D4.estimate' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.limit4D2' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.limit4D4' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.limit4D8' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.limit5D4' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.cube4D2' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.cube4D4' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.cube4D8' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.cube5D4' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.cube5D4_at34' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.eighth_comparison' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.FixedExterior.critical_value' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.FixedExterior.local_gradient' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.FixedExterior.critical_hessian' depends on axioms: [propext, Classical.choice, Quot.sound]
'IsoSD.FixedExterior.physical_second_derivative' depends on axioms: [propext, Classical.choice, Quot.sound]
```

RESULT: The Lean kernel checked all five ISO-SD certificates, strict positive definiteness of all 40 dual matrices, and all eleven rational endpoints from the stated moment hypotheses. The Wilson derivations remain the hand proofs of row 1811.
