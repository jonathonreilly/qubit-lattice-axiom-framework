# Do the release files say what the run files cite? (statement comparison only)

Read on 2026-12-23 in `_releases/`. I compared statements. I did not re-check or recompile any proof of the releases.

| Used by | What the run file needs | Where the release states it | Match |
|---|---|---|---|
| FB BI.1, (BH.3); the bound of row 2467 (GE: two- and three-stress comparison; GL: all words) | Stress functions approach free Maxwell theory at short distance | November, `YangMills/ShortDistance.lean` 98-108, `MaxwellLimit.mixed`: any number of insertions, any marked slots carrying the stress, all derivatives, compact separated sets, and "for all r near 0, for all phases" | Yes. Uniform over the phases, which is more than the bound needs. (BH.3) follows from two marked slots. |
| FB BI.1 | Symmetric conserved tensor with the boost action, in every phase | November, `YangMills/VacuumReconstruction.lean` 52-89, `ContinuedStress.implements` | Yes |
| FB A, input 2 | Polynomial growth on slices in every phase | November, same file 119-123, `sliceGrowth` (constants may depend on the phase) | Yes |
| Both | These clauses are part of the final theorem | November, `YangMills/Existence.lean`, `ContinuumLimit.vacuumSectors`, `.ultraviolet`; `Comparators/Existence/Challenge.lean` | Yes |
| MT (1254) | Centered price B_m = 1 + C a_m^(-d-delta), C independent of m, at every site | October, `YM/Cells/Packing.lean`, `CellHyp.centered` | Yes |
| MT (1848), (1864)-(1867) | The same price for every period once the mesh is fine enough at a fixed level m | October, `YM/Extraction/Center.lean`, `Wcmain`; on the actual run by `YM/FullVolume/Cross.lean`, `Run.again` | Yes |
| MT (1254), (1864) | Reflection bound for a product of cells by the product of the repeated cells | October, `YM/Cells/Certificate.lean`, `Seam.inequality`, `laws` | Yes |

Not compared: the inputs of MT from the construction of Sussman and Alpoge ((518), (713), (714)), and the October statements behind
(814), (906), (909), (1256).
