# Referee 13: report on Section B.9 (Proposition B.5, Consequences 1 and 2, U(1) remark)

(Fresh subagent, did not see the reasoning; it read only `text.md` of this directory. Saved from its final message.)

## Verdict
Yes. Given B.1 to B.8, Proposition B.5 and both consequences are proved as written. I found no step that fails: no FATAL finding, no GAP. The findings below are MINOR.

## Findings

1. **MINOR: which constant C (statement of B.5, step (4)).**
   - "The assumptions of Theorem 5" import s >= exp(C(1+β_M)²) with a C that Theorem 4 only asserts to exist.
   - Step (4) needs P(k_1,…,k_l ∈ S) <= 32^{-l}, that is, Proposition B.4 with ε = ζ = 1/64.
   - The norm bound at the same s would not be enough. In a toy model (Q8 spins, weight 1+0.76·Re(σσ'^{-1}), n_1 = 2), the norm ratio on the charged states is 0.249 <= 4^{-1/s} with s = 1. The charged fraction of Tr t² is 0.245, while (N/6)4^{-2} = 0.042.
   - Repair: say that C is the constant of B.4 for ε = ζ = 1/64 and b = max(1,𝖽β_M), as used in the proof of Theorem B.

2. **MINOR: the box-test sentence (end of Consequence 1).** It is correct, but three things are unsaid.
   - (a) Directions 2 and 3 are not covered by the trace bound. No bound is needed there: substituting U_2(x,y) → U_2(x,y)h^{-1}, with h independent of x, leaves the weights w_{β_M}(U_2(x+e_μ,y)U_2(x,y)^{-1}) invariant. So T_2 = T_2P_h, and T_2 vanishes on non-invariant functions; the same holds for T_3. One line should say so, since the T_i there act on all functions.
   - (b) The statement holds only up to an error. If the charged fractions are at most δ in both boxes of a direction, then d_i changes by at most 2δ/(1-δ). This must be small against 1/100.
   - (c) "Boxes" must mean the boxes (n_i;2n_j) and (2n_i;2n_j) of the test, with their own |Y| and N, and n_0, n_1 ∈ 2sN.

3. **MINOR: "for every a (and all n_0, n_1)".** Section 0 allows n_μ = 1, but B.2, and so Lemma B.1, assumes n_μ >= 2. The Hölder argument also works for n_μ = 1 (|Tr PR| <= Tr P for P >= 0, R unitary). Say so, or restrict the claim.

4. **MINOR: "T^{n_0} >= 0 by 1.1".** T here is the operator with frozen links. Its positivity comes from 𝒦' = P'𝒦 >= 0 in item 1 of B.8. For the model of Theorem 4 it is t >= 0 from B.1.

5. **MINOR: step (3), "prolonged by this translate".** If k̂' already is the translate of k̂, nothing may be appended, because the definition requires successive cells to differ. The conclusion is unaffected.

6. **MINOR: notation.** 𝒟 is an event in B.4 (5) and a set of directions here. N is both the number of cells and the natural numbers in "2sN".

## Checked by hand
- **First claim.**
  - The mixed plaquettes over e with a_e inserted are exactly w_e(σ_x,a_eσ_{x+e_μ};𝐮), also for d = 4 and several frozen sites.
  - The twist R(c_j) commutes with 𝒦 and P'. It need not commute with 𝒱_j.
  - Both Hölder steps hold, and the plaquettes over y give factors <= 1.
- **(1)** The tree gauge gives constant seam values g_0, g_1, and the corner plaquette makes them commute. The covering description agrees with the seam weights.
- **(2)**
  - Φ_α̂ is quasi-periodic, and the choice of lift does not matter.
  - The four corners of a cell are distinct vertices because N_μ >= 2. So α → α̂ is a bijection on the corner values, and m_k is the same.
- **(3)**
  - A lifted component covers its whole class.
  - Two lifts of a corner in K̂ cannot differ in a direction of 𝒟. They may differ in the other direction, where θ_μ = 0, so this is harmless.
  - The substitution is well defined and has the right sign.
- **(4)**
  - Both cutting cases give a shorter winding chain with a non-zero 𝒟-component.
  - l >= min{N_μ: μ ∈ 𝒟}, which also gives L = N_0 when the holonomy in direction 1 is trivial.
  - The count N·8^{l-1} and the sum (N/8)(4/3)4^{-L} = (N/6)4^{-L} are right. B.5's bound is used only for distinct cells and for the untwisted law.
- **Consequence 1.**
  - 1-Π𝖯_y <= Σ(1-𝖯_y) holds for commuting projections, and Tr T^{n_0}𝖯_y = ∫Z_y(a^{(g)})dg. The field a^{(g)} is flat with trivial holonomy in direction 1.
  - The root for n_0 → ∞ in 2sN at fixed n_1 gives Theorem 5 (a), since N grows only linearly.
  - The transfer to Theorem 4 with any ν and every β_T is correct for M_i >= 2.
- **Consequence 2.**
  - Z_y(a) is the diagonal kernel of T_2^{M_2}, including the factors w_{β_L}(a_p). The bound does not depend on M_2, so both inequalities pass to Ω.
- **U(1) remark.**
  - Equality with one frozen site is correct.
  - If the bound on P held for two frozen sites, the rest of the proof would give (B.6). So it is the step that must fail if the expected twist free energy stays away from 0.

## Checked by program
All sources are in `work/referee13/scratch`. No test contradicted the text.

- **`comb.c`:** all sets S on 2×2, 2×3, 3×2, 3×3, 2×4, 4×2, 4×3, 2×6, 6×2, 3×5, 5×3 and 4×4, with 𝒟 = {0}, {1}, {0,1}.
  - Winding by the definition agrees with an independent period-lattice test.
  - q_μ (μ ∈ 𝒟) is single-valued exactly when S does not wind.
  - The shortest l always lies between L and N.
  - For independent cells with probability 1/32, P(S winds) is below (N/6)4^{-L}. On 2×2 it is 5.6e-3 against 4.2e-2.
- **`rnd.c`, `rnd2.c`:** random S on tori up to 8×8.
  - There were no mismatches.
  - About 829,000 globally shortest winding chains had no repeated cell. Chains that are shortest only from a fixed start can repeat cells, so the global minimum in the text is needed.
- **`expand.c`:** random cell functions, angles in Z_3 and Z_4.
  - Terms of non-winding S agree to about 1e-14, and all terms are non-negative.
  - Z(θ) >= Z(0)·P(no winding) always held.
- **`integ.c`:** SU(2) spins, s = 2, random background, seam holonomies, N_μ = 2 and 4.
  - The product of the u_k^θ equals the seam-twisted weight, u_k^θ is independent of the lift, and the minima agree (errors about 1e-14).
  - Non-winding terms are unchanged; winding terms do change.
- **`first.c`, `first2.c`, `omega.c`:** d = 3 with SU(2) replaced by Q8, for which the proof of Lemma B.1 is unchanged.
  - On the 2×2 torus with M_2 = 2 and 3 and one or two frozen sites, about 9,800 random a and all seam-form flat a gave Z_y(a) <= Z_y(1).
  - On the 2×1 torus (n_1 = 1), all 4096 fields satisfied Z(a) <= Z(1) and Ω(a) <= Ω(1), up to rounding.
- **`quant.c`:** the toy example in finding 1.

## Not checked
- Lemma A.4, Propositions B.3 and B.4, and the proofs in B.8 beyond what B.9 uses. I took these as given.
- (B.6) itself at an admissible s, which is far too large for a direct computation.
- Section 2.1 is not in the file. I derived the transverse transfer operators from the definition of the face model.
- The statements marked as expectations (small torus at weak coupling, U(1) twist free energy) and all literature claims.
