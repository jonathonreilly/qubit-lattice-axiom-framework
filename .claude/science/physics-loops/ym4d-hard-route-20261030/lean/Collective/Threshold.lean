import Lag

/-! Gap above the entire zero-energy space, allowing arbitrary
spectral type. Energies are measured in inverse units of the lag. -/
open Real Set MeasureTheory Filter
namespace Collective
noncomputable section

def aboveZero (μ : Measure ℝ) (m : ℝ) : Prop :=
  ∀ᵐ E ∂μ, E = (0:ℝ) ∨ m ≤ E

variable {μ : Measure ℝ} [IsFiniteMeasure μ] (spec : ∀ᵐ E ∂μ, 0 ≤ E)
include spec

theorem lagForward {m : ℝ} (cut : aboveZero μ m) (n : ℕ) :
    dropAt μ (n+1) ≤ exp (-m) * dropAt μ n := by
  rw [dropIntegral spec, dropIntegral spec, ← integral_const_mul]
  refine integral_mono_ae (dropIntegrable spec _) ((dropIntegrable spec _).const_mul _) ?_
  filter_upwards [spec, cut] with E h he
  rcases he with h0 | hm
  · simp [h0]
  have hx := exp_le_one_iff.mpr (show -E ≤ 0 by linarith)
  rw [pow_succ, ← mul_assoc (exp (-m)), mul_comm (exp (-m))]
  exact mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left (exp_le_exp.mpr (neg_le_neg hm)) (by positivity))
    (sub_nonneg.mpr hx)

/-- A bound at arbitrarily large lags suffices. No limit of
ratios, no division by a possibly zero moment, no centering. -/
theorem lagReverse {m : ℝ} (hm : 0 < m)
    (often : ∃ᶠ n in atTop, dropAt μ (n+1) ≤ exp (-m) * dropAt μ n) :
    aboveZero μ m := by
  let q := exp (-m)
  have hq : 0 < q := exp_pos _
  have hq' : q ≤ 1 := exp_le_one_iff.mpr (by linarith)
  have nn : ∀ᵐ E ∂μ, 0 ≤ lagWeight q E := by
    filter_upwards [spec] with E h
    exact mul_nonneg (sub_nonneg.mpr (exp_le_one_iff.mpr (neg_nonpos.mpr h)))
      (sq_nonneg _)
  have z : ∫ E, lagWeight q E ∂μ = 0 := by
    refine le_antisymm ?_ (integral_nonneg_of_ae nn)
    by_contra! h
    obtain ⟨k,hk⟩ := exists_nat_gt (q*μ.real univ / ∫ E, lagWeight q E ∂μ)
    obtain ⟨n,t,le⟩ := (often.and_eventually (eventually_ge_atTop k)).exists
    have b := lagOne spec n hq hq' t
    exact (not_lt.mpr b) ((div_lt_iff₀ h).mp (hk.trans_le (by exact_mod_cast le)))
  have hz := (integral_eq_zero_iff_of_nonneg_ae nn (lagIntegrable spec hq)).mp z
  filter_upwards [hz] with E he
  change (1 - exp (-E)) * (max (exp (-E)-q) 0)^2 = 0 at he
  rcases mul_eq_zero.mp he with left | right
  · left
    have e := (sub_eq_zero.mp left).symm
    rw [← exp_zero] at e
    simpa using exp_injective e
  · right
    have t : max (exp (-E)-q) 0 = 0 := by nlinarith
    have u : exp (-E) ≤ exp (-m) := sub_nonpos.mp ((le_max_left _ _).trans t.le)
    exact neg_le_neg_iff.mp (exp_le_exp.mp u)

theorem lagCriterion {m : ℝ} (hm : 0 < m) :
    aboveZero μ m ↔ (∃ᶠ n in atTop, dropAt μ (n+1) ≤ exp (-m) * dropAt μ n) :=
  ⟨fun cut => (Eventually.of_forall (lagForward spec cut)).frequently, lagReverse spec hm⟩

#print axioms lagForward
#print axioms lagReverse
#print axioms lagCriterion
end
end Collective
