# Ladder SU2: fixed-rank SU(2) attack on (PUR-io)

Opened 2026-11-29T01:31:31Z (date -u) by the lead after two independent direction reviews agreed: Astra row 1779 (`library/gap-purity-direction2-astra62.md`) and Neon row 1781 (`library/gap-purity-direction-neon.md`). Both say: park the large-N route as a path to rank two (ladders LD, PS, THM-T and large-N LANGEVIN), keep the bare Wilson action (the Lean consumer needs it), and attack SU(2) directly. Reason: no bridge from large N to N = 2, and the large-N obstructions of rows 1740-1782 (first-order bulk transition, centre-winding collapse, multi-cut wells, non-unique planar solutions) are void or absent for SU(2). Both reviews are ARGUED; their PROVED pieces are under check in row 1785.

| Rung | Statement | Status | Rows | Gate |
|---|---|---|---|---|
| S1 | Row 1779 first lemma (4): one gradient-flow-smoothed frustrated SU(2) cell (outer-staple class C_x containing WELL) has a detectable signed response H_1(v) to the time period, and the absolute cost A shrinks by half when the box doubles, A(2v) <= A(v)/2 and A(2v) <= h/8, constants fixed before K | GUESSED; proof lane queued | 1779, 1784 | (4) proved or rejected |
| S2 | Row 1781 Lemma O1-STEP: closure of the regular-analytic plus integrated-bad-plaquette class under the exact-marginal L_c = 4 SU(2) block, and the strict decrement y - 1/2 <= y' <= y - 3/32 for y in [1/2, 2] | OPEN; kill test plus first sub-lemma running (Neon) | 1781, 1783 | kill test survives, then proof |
| S3 | Entry of FLOOR and CONT CT4 into S1: a two-sided decrement with a moderate threshold on the actions reached from Wilson (or an analytic class proved to contain them), and preservation of that class | open; FL2b (row 1770) computes the bare sign | 1766, 1770 | |
| S4 | The remaining terms of (5) of row 1779: D_ref <= 3h/4 by a common-rule estimate and R_>=2 <= h/8 | open | 1779 | after S1 |

Parked (not deleted): LD, PS, THM-T, large-N LANGEVIN. Kept: LOOPEQ (strong-coupling base, beta <= 69/250), CARRY (supporting), LEAN (consumer), FLOOR, CONT.
