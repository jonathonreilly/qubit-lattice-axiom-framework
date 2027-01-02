## Repo search

The task names the lead search but gives no “Repo prior work” lines. The named prior-search note is absent. I fetched `origin/main` and PR refs 10114, 10133, 10134 and 10141. I searched them for TERM, terminal datum, `betaAt`, neutral projection and release-purity identifiers. None had a hit. In this checkout, FINISH rows 1818 and 1825 name TERM and its reading test. The registry has related PUR-io rows (TWO-PER, WMIX-SLICE and ANISO-TAIL). None owns TERM. These rows are context, not a duplicate reading.

The requested 31a revision contains `YM4_sketch_500.tex` and the complete account, but no `YM4_1400.tex`; the raw request returned 404 and the Git tree confirms it is absent. Revision 2bc contains `YM4_1400.tex`, which I used for the specified Y ranges.

## Plan

1. Check prior work and repository ownership.
2. Check the workflow instructions; read the Fable test, SA indexes, cited SA passages and Lean statements.
3. Answer (k1)–(k4) from those sources only.

## Sources and reading method

The prior report and dated repo-search note are absent. `docs/ai_methodology/SCIENCE_WORKFLOW.md` is also absent. I read `GOAL.md` and the requested FINISH sections. The goal accepts computation as a proof step only when it is exact and checked by Lean. It also requires the trusted base. This task uses no computation.

I read Fable row 1818, `library/gap-purity-direction-fable2.md`, sections 6.1, 6.2 and 6.5 in full (lines 132–159, 174–183). It defines TERM as a proposed common formula and calls that claim guessed. Its reading test is the source of (k1)–(k4); this note does not treat TERM as established.

I read `library/sa-index/README.md`, `obligations.md`, and the neighboring index entries for the block map and terminal flow. The index classifies the block map as a definition and the first-passage flow as conditional on its stated inputs. I then read the cited source ranges. The downloaded source files are in `/tmp/sa-gap-term-read-luna.nyc5Z0`.

The outline and account are by Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text. I credit them for the source material used here.

## Reading test

**(k1) NO.** The long outline represents the partition function as a sum of label measures, `Z(w)=Σ_S τ_S(w)(𝒱)` (Y 97946–97955). It warns that this *“need not be a single coarse Wilson integral”* (Y 97942–97944). The displayed final-bond density covers only the all-small-field label, with no standing regions (Y 98082–98089). These lines give no single site-product normalization and integral for the full label sum on every tiled periodic box. Y 2404–2406 also says a pointwise polymer logarithm cannot supply the common formula.

**(k2) UNCLEAR.** A conditional weighted-label criterion gives constants independent of cutoff and volume (Y 97970–97986). The outline requires well-defined normalizers and uniform estimates (Y 97957–97966). It does not verify these hypotheses for the construction. It also does not state uniformity for boxes whose time side is exactly one five-hundred-twelfth of the space side. Its standard `T_ℓ` is a cubic torus (Y 1640–1647). The conditional volume bound does not settle this aspect ratio.

**(k3) UNCLEAR.** The outline defines the symmetric contour average and block map with straight transports (Y 696–717, 5025–5036). It does not state that spatial center translations commute with the map. The release defines the fine-slice center action and averages its eight spatial choices in `P₀` (Stage0.lean 36–72). Its terminal purity statement uses the fine-lattice projection (Purity.lean 24–34). I found no release statement that passes `P₀` through the block map. These sources do not decide commutation.

**(k4) YES, for the release’s scale geometry.** The outline sets `a_K=L^{-K}` and fixes physical side `ℓ` (31a YM4_sketch_500.tex 3783–3787; 2bc YM4_1400.tex 1640–1647). The release fixes `ℓ`, takes `Γ.side=ℓ L^K`, and evaluates at `betaAt L M K g₀` (Purity.lean 30–34). Its time is `Γ.side/512`. Stage0 defines `betaAt` as the inverse square of the renormalized bare coupling (Stage0.lean 150–166). The complete account states this scale convention conditionally on H1–H6 and its representation inputs. Its K steps run on a torus at spacing `L^{-K}`, and K is the first-passage index (CA-I 56419–56460, 56513–56523). This confirms the scale convention. It does not confirm TERM’s transfer formula.

## Result

RESULT: k1 NO; k2 UNCLEAR; k3 UNCLEAR; k4 YES (fixed physical side along `betaAt`, as encoded by the release).
