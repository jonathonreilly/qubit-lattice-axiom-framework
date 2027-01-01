import ArmBackward

/-! Pointwise exponential bounds. They avoid exchanging the
degree limit with an unbounded Taylor series. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial Moments
namespace Earlier

theorem below (x : ℝ) (h : 0 < 1+x) : exp (x/(1+x)) ≤ 1+x := by
  rw [← inv_le_inv₀ h (exp_pos _),← exp_neg]
  exact le_trans (le_of_eq (by field_simp; ring)) (add_one_le_exp _)

theorem bracket {h E : ℝ} (hh : 0 < h) (he : 0 ≤ E) {n i : ℕ} :
    let u := (n:ℝ)*h*E
    let w := (reach n i).eval (exp (-h*E))
    0 ≤ w ∧ exp (u/(1+h*E+u/lengthAt i)) ≤ w ∧ w ≤ exp u := by
  let X := (n:ℝ)/lengthAt i * (1-exp (-h*E))
  let y := (n:ℝ)*h*E / ((1+h*E)*lengthAt i)
  have d := len_pos i
  have l : 0 ≤ y := by unfold y; positivity
  have g : y ≤ X := by
    have q : exp (-h*E) ≤ (1+h*E)⁻¹ := by
      rw [neg_mul,exp_neg]
      exact (inv_le_inv₀ (exp_pos _) (by positivity)).mpr
        (by linarith only [add_one_le_exp (h*E)])
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (sub_le_sub_left q 1)
      (by positivity : 0 ≤ (n:ℝ)/lengthAt i))
    unfold y
    exact le_of_eq (by field_simp; ring)
  rw [formula]
  have pos : 0 < 1+y := by positivity
  have a := pos.le.trans (add_le_add_right g 1)
  refine ⟨pow_nonneg a _,?_,?_⟩
  · have r := pow_le_pow_left₀ (exp_pos _).le ((below y pos).trans
      (add_le_add_right g 1)) (lengthAt i)
    rw [← exp_nat_mul] at r
    apply le_trans _ r
    apply exp_monotone
    unfold y
    exact le_of_eq (by field_simp)
  · have r := pow_le_pow_left₀ a (show 1+X ≤ exp X by rw [add_comm]; exact add_one_le_exp _) (lengthAt i)
    rw [← exp_nat_mul] at r
    apply r.trans
    apply exp_monotone
    unfold X
    rw [← mul_assoc,mul_div_cancel₀ _ d.ne',mul_assoc]
    exact mul_le_mul_of_nonneg_left (by linarith only [add_one_le_exp (-h*E)]) (by positivity)

#print axioms below
#print axioms bracket
end Earlier
end ObliqueWilson.Time.Shear.Probe.LocalTime
