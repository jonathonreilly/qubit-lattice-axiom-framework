import Thermal.Shifted

namespace GapChain.Thermal
open MeasureTheory Wilson
noncomputable section

theorem shift_sum_bound {R : Box} {β ε : ℝ} {t : ℕ}
    (h : ∀ p : Four (Slice R), ∃ b, crossed (cylinder β R t) (bothEnds R b * p) ≤ ε) :
    5 * mass2 (sliceHaar R) (cylinder β R t) ^ 2 ≤
      96 * (mass2 (sliceHaar R) (cylinder β R t) ^ 2 -
        mass2 (sliceHaar R) (overlap (sliceHaar R) (cylinder β R t))) + 30 * ε ^ 2 := by
  let μ := sliceHaar R
  let k := cylinder β R t
  let f (p : Four (Slice R)) := (direct k p - crossed k p)^2
  let F (b : Bits) (p : Four (Slice R)) := f (bothEnds R b * p)
  have hi (b) (_ : b ∈ Finset.univ) : Integrable (F b) (fourLaw μ) :=
    Continuous.integrable_of_hasCompactSupport (by unfold F f; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  have hl : Integrable (fun p => 5 * direct k p ^ 2) (fourLaw μ) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hr : Integrable (fun p => 6 * (∑ b, F b p)) (fourLaw μ) :=
    Continuous.integrable_of_hasCompactSupport (by unfold F f; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  have hs := integral_mono hl (hr.add (integrable_const (30 * ε^2)))
    (fun p => shift_point p (h p))
  have move (b : Bits) : (∫ p, F b p ∂fourLaw μ) = ∫ p, f p ∂fourLaw μ := by
    let e := (MeasurableEquiv.mulLeft (seam R b)).prodCongr
      (MeasurableEquiv.mulLeft (1 : Slice R))
    have hp : MeasurePreserving e (μ.prod μ) (μ.prod μ) :=
      (measurePreserving_mul_left μ (seam R b)).prod (measurePreserving_mul_left μ 1)
    have hq : MeasurePreserving (e.prodCongr e) (fourLaw μ) (fourLaw μ) := hp.prod hp
    exact hq.integral_comp' f
  have he (b) : (∫ p, F b p ∂fourLaw μ) =
      2 * (mass2 μ k ^ 2 - mass2 μ (overlap μ k)) :=
    (move b).trans (swap_mass μ k)
  change (∫ p, 5 * direct k p ^ 2 ∂fourLaw μ) ≤
    ∫ p, 6 * (∑ b, F b p) + 30 * ε^2 ∂fourLaw μ at hs
  rw [integral_const_mul,product_mass,integral_add hr (integrable_const _),
    integral_const_mul,integral_finsetSum _ hi] at hs
  simp only [he,Finset.sum_const,Finset.card_univ,nsmul_eq_mul,
    show Fintype.card Bits = 8 by simp [Bits],integral_const,probReal_univ,one_smul] at hs
  push_cast at hs
  change 5 * mass2 μ k ^ 2 ≤ 96 * (mass2 μ k ^ 2 - mass2 μ (overlap μ k)) + 30 * ε^2
  linarith only [hs]

#print axioms shift_sum_bound
end
end GapChain.Thermal
