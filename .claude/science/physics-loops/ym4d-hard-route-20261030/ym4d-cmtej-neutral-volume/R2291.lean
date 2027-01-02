/-! Row 2291. Finite character and arithmetic margins for the neutral Wilson
    spatial comparison. The transfer estimates and model identities are proved
    analytically in the accompanying note. Core Lean, with plain decide. -/
namespace R2291

private def four : List Nat := [0, 1, 2, 3]

private def character (m e : Nat) : Int :=
  if ((m % 2) * (e % 2) + (m / 2) * (e / 2)) % 2 = 0 then 1 else -1

theorem transverse_character_sum :
    four.all (fun a => four.all (fun b =>
      (four.map (fun m => character m a * character m b)).foldl (· + ·) 0 ==
        (if a = b then (4 : Int) else 0))) = true := by decide
#print axioms transverse_character_sum

theorem eight_twists :
    four.flatMap (fun m => [2 * m, 2 * m + 1]) = [0, 1, 2, 3, 4, 5, 6, 7] := by
  decide
#print axioms eight_twists

theorem face_budget :
    4^2 * 2 = 32 ∧ 2 * 32 = 64 ∧ 2 * 8 - 1 = 15 ∧
    2 * 4 + 7 = 15 ∧ 2 * 15 < 128 := by decide
#print axioms face_budget

theorem interface_area : 4 * (3 * 2) = 24 := by decide
#print axioms interface_area

theorem kinetic_tail :
    8^4 = 4 * 4^5 ∧ 16 * 2 * 8^5 = 32^4 := by decide
#print axioms kinetic_tail

theorem wilson_ratio :
    6 * 16 = 3 * 32 ∧ 16 - 3 = 13 ∧ 2 * 16 + 1 = 33 ∧ 33 < 3 * 13 := by decide
#print axioms wilson_ratio

theorem wilson_face_margin :
    2 * 33 - 4 * 13 = 14 ∧ 4 * 16 = 64 ∧
    2 * (14 * 16 + 13) < 3 * 13 * 16 := by decide
#print axioms wilson_face_margin

theorem spatial_window :
    32 * 3 = 96 ∧ 32 * (3 * 2^2) = 384 := by decide
#print axioms spatial_window

theorem magnetic_purity : (2 + 1)^2 = 9 ∧ 2^2 + 1^2 = 5 := by decide
#print axioms magnetic_purity

theorem spatial_admissibility :
    64 * 4^0 < 7688 ∧ 64 * 4^1 < 7688 ∧
    64 * 4^2 < 7688 ∧ 64 * 4^3 < 7688 := by decide
#print axioms spatial_admissibility

theorem dyadic_budget :
    4^3 = 64 ∧ (4^3)^2 = 4096 ∧ 0 < 4096 ∧ 4096 < 7688 ∧
    4096 * 961 = 7688 * 512 ∧ 512 < 961 := by decide
#print axioms dyadic_budget

theorem terminal_prefactor : 64 * 64 = 4096 := by decide
#print axioms terminal_prefactor

end R2291
