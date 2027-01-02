## Repo search

Row 2008. Numerical guide at `d5aaf4296`. On `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141`, two searches found no matching Markdown or TeX file. Terms included `Theorem G-BN`, `abar_G`, `gap-gbn-guide`, two-neighbour recursion or criterion, conditional-mean score, temporal-gauge stack, exact conditional layer density and held-out Wilson loops. The target prior digest was absent. The November 8 repo digest covers earlier construction problems. The open registry has no matching owner. FINISH row 2007 checks the theorem. Row 2008 owns this experiment.

- A broader search for plaquette sums, Wilson loop sums, Dirichlet quotients and conditional scores found terminology matches. On `pr/10114`, `REVIEW_MATCHB.md` lines 63–74 gives a fibre with zero conditional score and full log derivative A. Its `REVIEW_RECOVERY_ALIGNMENT_ASTRA.md` line 13 bounds the mass of a plaquette filling. Both files are under `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/`. On `origin/main`, `docs/FINITE_CLOCK_CONDITIONAL_GAUSSIAN_MIXTURE_WARD_RESIDUAL_AND_HAAR_QUADRATURE_BOUNDED_THEOREM_NOTE_2026-09-14.md` lines 284–289 checks finite-clock boundary characters on two squares. None measures this SU(2) score.
- Row 2005, `library/gap-crux-after-bn-fable.md` §§4–5, defines the induced score as a conditional spin mean. Its one-step recursion needs both an end response below 1/2 and a separate base bound. Section 5 extends the argument to longer slabs. This experiment uses one step.
- Row 1992, `library/gap-ec-fable.md` §5, selects a linear link mode on one half and measures it on the other. Its frame-space estimates include 0.578(5) at 1.02 and 1.548(21) at 1.30 on the 6³ torus. Row 1995, `library/gap-bntyp-fable.md` §6, gets 0.580(21), 1.478(22), 4.49(17) for that control. Its drawn-neighbour A2 estimates are 0.374(5), 0.844(25), 2.31(6). Neither observable is an invariant loop response.
- Sussman and Alpoge with Claude and Codex give common-frame coordinates and the exact two-neighbour layer density in `YM4_sketch_500.tex`, lines 2456–2498 (GL13–14, source snapshot `31a47c543775`). These formulas explain the two hopping factors. The index points to them in `library/sa-index/chunk-02.md`. The target-name and score searches in the outline index and account index found no estimate for this test. The two neighbouring slabs in CA-II, lines 18407–18416, are boxes in a geometric covering argument.

## Protocol fixed before production

Use the product round metric on unit quaternions. The Wilson action sums the real parts of oriented plaquettes, once per unoriented plaquette. With two site-spin fields, use the hopping terms
`beta <w_ij, g_i x_ij g_j*>` and `beta <w_ij, h_i y_ij h_j*>`. Heat-bath sweeps update links and both spin fields. At a recorded link field hold the links fixed. Average four further conditional x-spin sweeps to estimate the score. For a unit tangent field v its projection is the conditional mean of `beta sum <g_i* w_ij g_j, v_ij>`. A stationary spin chain suffices by conditional expectation. Serial dependence enters the block error.

Use four end pairs at each size and coupling. The flat pair has all links equal to one. At the twisted end, the third-direction links on the plane z=0 alternate between the two signs of the third imaginary unit in checkerboard order. Its partner is flat. For rough ends use two separate pure Wilson heat-bath trajectories at the test coupling. Freeze their endpoints across all splits. For an adverse pair use equal ends with constant links of angle pi/4 about three distinct quaternion axes. Their plaquettes have a nonzero angle derivative. The unit flat end is a null control. Simultaneous conjugation fixes that end and rotates every tangent colour, so its invariant response vector vanishes.

Use four loop sums. They contain all plaquette planes, both orientations of the 1 by 2 rectangle in each plane, all 2 by 2 squares, and the winding line in direction three. Weight each base point by 1, the sine or cosine at momentum (1,0,0) in lattice units of 2 pi/L, or the transverse checkerboard sign. All 16 features enter a single fit. Compute their link gradients by differentiating every factor in the trace. Use their gradients at the fixed end x as score directions. Add tangent fields for uniform angle changes in each direction and a checkerboard twist on the sheet. Orthonormalize and remove dependent directions. Projection can only reduce the population response.

For feature vector F, let D be the mean gradient Gram matrix and C the covariance between F and the projected score vector. On the training half, whiten with D, discard eigenvalues below 1e-9 of the largest, and take the leading singular vectors of the whitened C. Freeze the loop coefficients a and the unit score direction v. On fresh held-out chains form the signed ratio r = 2 Cov(a.F, v.score)/sqrt(E|grad(a.F)|²). Its population square is a lower bound for (2 abar_G)². A finite-sample square can be positive even at zero signal.

Use two independently seeded chains in each half, one cold and one hot. Equilibrate each for 256 full sweeps. Record 512 observations per chain, two full sweeps apart. Accumulate equal contiguous blocks of 32 observations. For the held-out signed r use the larger delete-block jackknife SE from blocks of 32 and 64, keeping chain boundaries. Map the signed five-SE interval through the square, including zero when it crosses zero. This avoids a zero delta-method error at a null response. Report r² and the mapped interval. These are pointwise Monte Carlo errors, conditional on the training fit and fixed end samples. Flag incompatible held-out chain estimates (difference above five combined SE), or a flat control inconsistent with zero at five SE. A flagged or incomplete coupling cannot receive ROOM.

ROOM requires every tested upper endpoint below 0.8. NO ROOM requires a tested lower endpoint above 1 with a consistent held-out pair. Otherwise report UNRESOLVED. ROOM concerns these trial directions only. No result in this guide supplies a proof step.

## First measurements and precision run

All 24 cases finished. The largest five-SE upper endpoints were 0.001316, 0.002373 and 0.049825, in coupling order. All flat controls included zero. At 1.02 and 1.30 every interval included zero. At 1.60 the twisted end on the 4³ torus gave 0.01548 with interval [0.000657, 0.04983]. The first runs leave small responses poorly resolved.

Before further sampling, keep all 24 first-run cases and their fits. Repeat all 24 cases with fresh random streams for the four chains and the same frozen ends. Use 16,384 observations per chain to improve precision by about a factor of five in the signed response. Keep the original estimator, features, split and error rules. Count both experiments in the decision. Reduce storage by saving each training chain's mean sufficient statistics and the held-out scalar moments in blocks of 32. The experiment ends after this fixed repeat.

The launcher invoked nice for each case. The sandbox denied an additional priority change. Its inherited niceness is already +15. All 24 precision workers reported +15.

## Implementation checks

The link update draws a unit quaternion with density proportional to exp(q·H). It samples the scalar component with density proportional to exp(|H|t) sqrt(1−t²), then samples a uniform direction on the two-sphere. The site update uses the six incident hopping terms. The rough ends each have a hot start and 512 pure Wilson sweeps.

At a random field, the code compared loop derivatives against central differences. It also compared local link and spin action changes against complete action differences. A separate site gauge change preserved all 16 loop values. The maximum residual over those checks was 2.24e-10 on the 4³ torus and 7.80e-10 on the 6³ torus. These checks use floating point.

For an independent score check, use four hopping bonds around one plaquette with fixed links. The end holonomy has angle 0.9. Use the Wilson convolution coefficient from Sussman and Alpoge, `YM4_sketch_500.tex` lines 2197–2231 (GL3). The four-link integration also appears in `library/gap-outside-box-max.md` lines 251–259. For representation dimension d, their coefficient without the constant exp(−beta) is
`h_d = (2/(pi d)) integral_0^pi exp(beta cos t) sin(t) sin(dt) dt`.
Four convolutions around the loop give a partition sum proportional to
`sum_d d h_d^4 sin(d theta)/sin(theta)`. Its logarithmic angle derivative tests the sign, the beta factor and the tangent projection of the sampled score. This control uses beta 1.60. It has no role in selection.

## Reproduction

All scripts and data are under `ym4d-gbn-guide/`. From that directory, `sh run.sh` runs the first design. For the repeat, pass a fresh scratch directory as argument one and `precision` as argument two. Mode `check` reruns the four-bond control and rebuilds both tables. The launcher takes the shared numeric lock. It runs one sampler at a time and sets the numerical libraries to one thread.

End IDs 0, 1, 2 and 3 denote flat, twisted, rough and adverse. In each fit the loop order is plaquette, rectangle, square, winding. Within each shape the weights are constant, cosine, sine and checkerboard. Each winding line starts on z=0. The score basis starts with the independent end gradients in that same order. Gram–Schmidt then adds the independent angle directions. All scalar products sum over links with unit weight.

The compressed first-run files hold chain and block IDs, feature means, score means, mixed moments and Dirichlet matrices. The precision archives hold both training-chain means, the fitted vectors and the held-out scalar block moments. The reduction checks the signed estimate and its error against the full block matrices before writing each archive. The end seed is 170003 + 1000 times the integer hundredths of beta + 10L + end ID. The source fixes the chain offsets.

## Held-out results

The longer chains resolved a positive response at each coupling. The largest precision estimate at each coupling came from the twisted end on the 4³ torus. The table gives the held-out square of the signed response. Each entry estimates a population lower bound for that torus.

| beta | L | Flat ends | Twisted end | Rough ends | Adverse ends |
|---|---:|---:|---:|---:|---:|
| 1.02 | 4 | 4.46e−7 | 0.00007309 | 0.00005853 | 0.00005707 |
| 1.02 | 6 | 9.96e−9 | 0.000001167 | 0.00003405 | 0.00006879 |
| 1.30 | 4 | 3.43e−8 | 0.0007490 | 0.0003030 | 0.0005188 |
| 1.30 | 6 | 8.05e−7 | 0.00001073 | 0.0003584 | 0.0005852 |
| 1.60 | 4 | 5.67e−6 | 0.01690 | 0.002754 | 0.004107 |
| 1.60 | 6 | 1.37e−6 | 0.001137 | 0.001932 | 0.004030 |

At 1.30 and 1.60, the selected test for the twisted end on the 4³ torus mainly followed the zero-momentum winding line. Its absolute cosine with that line, in the training Dirichlet metric, was 0.929 and 0.938. At 1.02 the closest single feature was the cosine-weighted winding line (0.678). This describes the fitted combinations after selection. On the 6³ torus the twist gave a smaller response at all three couplings. The equal noncommuting ends gave the largest 6³ torus values.

The flat control included zero at five SE in both experiments at every size and coupling. The largest hot–cold difference was 2.71 combined SE. The four-bond reference score was −0.0530453. The spin sampler gave −0.051603 ± 0.002417 (one block SE). Doubling the angular quadrature and character cutoff changed the reference by 2.5e−16.

Each sampling batch released the shared numeric lock. Each case took at most 45 seconds, including its data reduction. The lowest sampled system free memory was 30 percent. Peak sampled sampler RSS was 3.31 MB. Full signed ratios, errors and endpoints are in `ym4d-gbn-guide/results.tsv` and `ym4d-gbn-guide/precision.tsv`. Run records are `run.log`, `precision.log` and `checks.log` in the same directory.

## Verdict per coupling

The five-SE interval below belongs to the strongest precision trial. The next column takes the largest upper endpoint over **all 16 trial fits** at that coupling, including the first experiment.

| beta | Strongest precision estimate | Its five-SE interval | Largest tested upper endpoint | GUIDE verdict |
|---|---:|---:|---:|---|
| 51/50 | 0.00007309 | [0.00001565, 0.0001727] | 0.001316 | ROOM |
| 1.30 | 0.0007490 | [0.0004368, 0.001145] | 0.002373 | ROOM |
| 1.60 | 0.01690 | [0.01370, 0.02044] | 0.04983 | ROOM |

The invariant trials stayed below the 0.8 decision threshold even at 1.60, where the earlier frame tests crossed 1. Those tests used linear links in a pinned frame. The invariant score at a flat end vanishes, so the earlier flat-frame enhancement cannot serve as a lower bound here.

At 51/50 the finite-volume evidence leaves room to pursue the invariant hypothesis. The end pairs, momenta and tangent directions cover a finite trial family. Each size and coupling used one rough pair. The upper endpoints apply only to the fitted responses. The supremum over ends and invariant functions, its behavior on larger tori, and the separate base condition remain open.

RESULT: ROOM at 51/50, 1.30 and 1.60 for the tested invariant responses. The strongest resolved lower-bound estimate is 0.01690 for a twisted end at 1.60 on the 4³ torus. Numerical GUIDE only. No proof step or status change.
