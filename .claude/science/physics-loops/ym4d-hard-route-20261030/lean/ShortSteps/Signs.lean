import GapChain.Wilson

namespace GapChain.ShortSteps
open MeasureTheory Wilson
noncomputable section

theorem two_signs (b x : ℝ) (hl : -1 ≤ x) (hu : x ≤ 1) :
    Real.exp (b*x-b^2/2) + Real.exp (b*(-x)-b^2/2) ≤ 2 := by
  have hsq : (b*x)^2 ≤ b^2 := by
    rw [mul_pow]
    exact mul_le_of_le_one_right (sq_nonneg _) (by nlinarith)
  have h := (Real.cosh_le_exp_half_sq (b*x)).trans
    (Real.exp_le_exp.mpr (div_le_div_of_nonneg_right hsq (by norm_num)))
  rw [Real.cosh_eq] at h
  rw [mul_neg, Real.exp_sub, Real.exp_sub, ← add_div, div_le_iff₀ (Real.exp_pos _)]
  linarith

variable {n : Sides} {I : Type}

def score (b : ℝ) (X : I → Config n → ℝ) (s : Finset I) (U : Config n) : ℝ :=
  ∑ i ∈ s, (b*X i U-b^2/2)

theorem continuous_score (b : ℝ) {X : I → Config n → ℝ}
    (hc : ∀ i, Continuous (X i)) (s : Finset I) : Continuous (score b X s) :=
  continuous_finsetSum s fun i _ => (continuous_const.mul (hc i)).sub continuous_const

/-- Pair the integrand with its translate by a sign change of a single
trace. The rest of the score is invariant under that translation. -/
theorem sign_moment [DecidableEq I] (b : ℝ) {X : I → Config n → ℝ}
    (hc : ∀ i, Continuous (X i)) (hb : ∀ i U, -1 ≤ X i U ∧ X i U ≤ 1)
    (s : Finset I) (hf : ∀ i ∈ s, ∃ g : Config n, ∀ j ∈ s, ∀ U,
      X j (g * U) = if i = j then -X j U else X j U) :
    (∫ U, Real.exp (score b X s U) ∂haar n) ≤ 1 := by
  have hi (t : Finset I) :
      Integrable (fun U => Real.exp (score b X t U)) (haar n) :=
    (continuous_score b hc t).rexp.integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  induction s using Finset.induction_on with
  | empty => simp [score]
  | @insert i t hit ih =>
    obtain ⟨g,hg⟩ := hf i (Finset.mem_insert_self i t)
    have hrest := ih fun j hj => by
      obtain ⟨a,ha⟩ := hf j (Finset.mem_insert_of_mem hj)
      exact ⟨a,fun k hk => ha k (Finset.mem_insert_of_mem hk)⟩
    let f := fun U => Real.exp (score b X (insert i t) U)
    have hif : Integrable (fun U => f (g*U)) (haar n) :=
      by
        apply Continuous.integrable_of_hasCompactSupport _ (HasCompactSupport.of_compactSpace _)
        exact (continuous_score b hc (insert i t)).rexp.comp
          ((continuous_const (y := g)).mul continuous_id)
    have hp (U : Config n) : f U + f (g*U) ≤ 2 * Real.exp (score b X t U) := by
      have hfix : score b X t (g*U) = score b X t U := by
        apply Finset.sum_congr rfl
        intro j hj
        have hne : i ≠ j := by rintro rfl; contradiction
        rw [hg j (Finset.mem_insert_of_mem hj), if_neg hne]
      have he (V : Config n) :
          f V = Real.exp (b*X i V-b^2/2) * Real.exp (score b X t V) := by
        unfold f score
        rw [Finset.sum_insert hit, Real.exp_add]
      rw [he, he, hfix, hg i (Finset.mem_insert_self _ _), if_pos rfl, ← add_mul]
      exact mul_le_mul_of_nonneg_right (two_signs _ _ (hb i U).1 (hb i U).2) (Real.exp_pos _).le
    have h := integral_mono ((hi (insert i t)).add hif) ((hi t).const_mul 2) hp
    change (∫ U, f U + f (g*U) ∂haar n) ≤ ∫ U, 2 * Real.exp (score b X t U) ∂haar n at h
    rw [integral_add (hi _) hif, integral_mul_left_eq_self f g, integral_const_mul] at h
    unfold f at h
    linarith

#print axioms two_signs
#print axioms continuous_score
#print axioms sign_moment
end
end GapChain.ShortSteps
