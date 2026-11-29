# Repo search

At checkout `8d6c75749`, I searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141`. The Markdown/TeX terms were `WideEdge438|cert8\.py|985317897803|gap-wide438-lean|alpha_2L\(Q_8`. The Lean terms were `WideEdge438|985317897803|cert8\.py|alpha2L|gf2_all`. Both searches returned zero matches.

The bounded method search used tree gauge with coupling, plaquette or partition, gauge-fixed or multi-link Dobrushin, and Dobrushin with Shlosman or plaquette. Two hits describe the relevant limitation. On `origin/main`, `.claude/science/physics-loops/su2-gauge-aligned-response-20261108/sources/connected-response-literature-scan-20261109.md` lines 169–183 require uniform finite-volume and boundary tests. On the same ref, `archive_unlanded/historic_intake_originals/branch04/1129_MASSIVE_WILSON_STAGGERED_DOBRUSHIN_SPATIAL_UNIQUENESS_WEDGE_BOUNDED_THEOREM_NOTE_2026-07-12.md` line 354 leaves optimized block influences uncomputed.

[Neon §4](gap-strong-edge-neon.md) states GF2 and gives 498080871661/500000000000. [Opus §7 and Appendix A.6–7](gap-strong-edge-neon-check-opus.md) supply the 39 structures and the tighter 985317897803/10¹². The Lean precedents cover a strip at 88/201 and a 60-link square. Row 1882 owns this port. The task-specific prior note was absent. The November 8 search digest predates both certificates. The SA index had no GF2 or 219/500 certificate hit. In Sussman and Alpoge’s `YM4_sketch_500.tex` at the supplied revision `31a47c543775`, lines 238–257 define the bonds and plaquettes. Lines 2209–2239 give the positive Bessel series used here and the GL4 ratio estimate.

## Plan and checkpoints

1. Recover the Appendix A inputs. The Python replay reproduced all 39 rounded costs. Readback of the Lean labels in sorted source order recovered all 15,600 A.7 bytes. Their SHA-256 is `170044b5e407bf696e54d1b3b40b5342c2ac376049e5b408138e06f13c690402`.
2. Enter the rational bounds. A separate common-denominator calculation matched 823 Bessel, 58 log, 44 exp, 162 upper-root and three lower-root calls. The Lean source attaches an equality proof to each cached value. The square-root check tests both adjacent integer squares.
3. Rebuild the geometry and GF2 sums. Each tree adds one vertex per edge, starting with the outward link. Each partition has 336 free links. The table and weight denominators are 10¹² and 10⁹. Their nested product gives a common response denominator of 10³³.
4. Read back the emitted witnesses and evaluate them with Opus’s rational `Cert.M`. All 6,113 stored price vectors, 439 incidence stencils and 1,252 exterior codes matched their source definitions. All 13,104 GF2 inequalities passed. All 39 exterior responses matched the stored integers before rounding. The unrounded orbit average was **12316473720660433440989/12500000000000000000000**. Rounding each orbit upward as in A.6 gave **985317897803/10¹²**.

## Lean theorem map

All names are in `StrongEdge.Wide438` in [WideEdge438.lean](../lean/strongedge/WideEdge438.lean). The first comment of the extracted `cert8.py` is line 1.

| Lean theorems | A.6 lines | Content |
|---|---|---|
| `reserve_step`, `reserve_many`, `geometric_tail`, `sum_grows`, `lower_partial`, `upper_partial` | 12–16, 32–36, 47–50 | Common-denominator recurrence and bounds for every further finite positive-series truncation satisfying the ratio test. |
| `bessel_ratios`, `bessel_partial_bounds`; `log_ratios`, `log_partial_bounds`; `exp_ratios`, `exp_partial_bound` | 10–16, 27–40, 46–50 | Bessel terms from 45, odd atanh terms from 60 and exponential terms from 40. The exp proof gives a reserve of 2t inside the source’s 3t. |
| `functionBounds` | 8–59 | Cross-multiplied enclosures at the actual inputs, log range reduction, directed rounding and squared root bounds. |
| `pareto_tables`, `tableBounds` | 60–163, 286–287 | Exact maximal sets, every fine and coarse cell, and the scalar ceiling. The table sizes are 9, 65 and 19. The scalar numerator is 109914641747. |
| `below_elim`, `allAt_sound`, `page_sound` | 89–115, 150–162, 263–265 | Extract indexed propositions from separately checked finite conjunctions. Private `singleBins_N`, `jointBins_N` and `tripleBins_N` end at 12, 144 and 64. Private `driftK_N` covers orbit indices K = 0…38 and 50 pages of eight links. Prefix endpoints N increase by eight, with a final shorter prefix where needed. |
| `block_incidence`, `geometry` | 164–180, 198–204, 268–290 | Check local lookup, 400 block links, 913 plaquettes and exact coverage of 1,252 exterior links by 39 orbits under the 64 signed permutations. Private `incidentPages_N` uses the same prefix convention through 50. |
| `grow_sound`, `structuresAdmissible`, `partition_unique` | 181–215, 294–301 | Spanning tree plus outward link. Each free link has a unique sub-block. Every pair and triple has exactly one common plaquette. |
| `gf2_all` | 216–237, 260–267 | Reconstruct touching sub-blocks from plaquette incidence and prove the GF2 inequality at each free link of each representative. |
| `mass_exact`, `alpha_unrounded`, `alpha_bound`, `rounded_alpha` | 266, 301–306 | Sum actual responses, check the unrounded value, prove the requested inequality and recover the rounded fraction. |
| `window_injective`, `torus_embedding`, `distinct_map`, `projected_mass_eq`, `torus_alpha_bound` | 268–284, 302–305 and Appendix A.5 | Injection for four independently chosen periods ≥ 10. The quotient coefficient counts distinct projected links in each orbit and in the denominator. |
| `wideEdge438` | 285–306 | Packages the finite analytic inputs, geometry, admissibility, GF2 and both coefficient bounds. |

## Proof boundary

The file imports only `Init`. Its intended trusted base is the Lean kernel and the core constants reported by the final `#print axioms` commands. Python supplied witnesses. The Lean file omits the floating search at lines 238–262, base64/zlib decoding, allocation order, timings and diagnostic printing. It checks the expanded labels, prices, weights and rounding. Pareto comparison uses set equality. The printed per-orbit sub-block counts serve as diagnostics. Ordered tree growth specializes the more general forest test at lines 181–197.

The special-function statements concern rational series and all further finite truncations. Their identification with the real functions, the character-tail majorants behind lines 126–129 and 139–142, the joint-response inequalities and the Wilson coupling implication use the hand arguments in Neon and Opus. The orbit sum uses their transport of an ordered witness by local lattice symmetry. Lean checks the orbit images, their coverage, their embedding and the resulting finite sum.

Lean is unavailable on this laptop. Elaboration, kernel acceptance, the axiom reports and the 6 GB peak-memory limit await the lead’s run. This is row 1882 research text.

RESULT: All 39 rational witnesses and the stated 985317897803/10¹² < 1 bound reproduced from the Lean data. Formal computation remains a gap pending kernel replay.
