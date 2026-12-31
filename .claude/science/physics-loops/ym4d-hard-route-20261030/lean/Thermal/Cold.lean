import Thermal.SpectralMass
import Thermal.ShiftSum

/-! At each fixed size the Wilson partition function decays more
slowly than every exponential in β. Use this on the error from shifting
the two ends of a cylinder. -/

namespace GapChain.Thermal
open Wilson MeasureTheory Set Filter
noncomputable section

theorem subexp_partition (N : Sides) {c : ℝ} (hc : 0 < c) :
    ∀ᶠ β : ℝ in atTop, 10 * Real.exp (-β * c) ≤ partition β N := by
  let A := {u : Config N | action u < c/2}
  have hm : IsOpen A := isOpen_lt (continuous_action N) continuous_const
  have h₁ : halfTrace 1 = 1 := by simpa using align_self 1
  have ha : (1 : Config N) ∈ A := by
    change action (1 : Config N) < c/2
    simpa [action,faceTrace,transport,h₁] using (half_pos hc)
  have hp : 0 < (haar N).real A := by
    rw [measureReal_def]
    exact ENNReal.toReal_pos (hm.measure_pos (haar N) ⟨_,ha⟩).ne' (measure_ne_top _ _)
  filter_upwards [eventually_ge_atTop 0,
    eventually_ge_atTop ((Real.log 10 - Real.log ((haar N).real A))/(c/2))] with β hβ hh
  let r := Real.exp (-β * (c/2))
  have he := integral_indicator (μ := haar N) (f := fun _ => r) hm.measurableSet
  rw [setIntegral_const,smul_eq_mul] at he
  refine le_trans (b := (haar N).real A * r) ?_ (he.ge.trans ?_)
  · unfold r
    rw [← Real.exp_log hp,← Real.exp_log (by norm_num : (0:ℝ) < 10),← Real.exp_add,
      ← Real.exp_add,Real.exp_le_exp]
    linarith only [(div_le_iff₀ (half_pos hc)).mp hh]
  · refine integral_mono ((integrable_const r).indicator hm.measurableSet)
      (integrable_density β N) (fun u => ?_)
    by_cases hu : u ∈ A
    · rw [indicator_of_mem hu]
      exact Real.exp_le_exp.mpr (mul_le_mul_of_nonpos_left
        (show action u < c/2 from hu).le (neg_nonpos.mpr hβ))
    · rw [indicator_of_notMem hu]
      exact (Real.exp_pos _).le

theorem pressure_of_cost {R : Box} {δ : ℝ} (ho : OrbitCost R δ) :
    ∀ β : ℝ, 0 ≤ β → ∀ m : ℕ, 0 < m →
      96 * Z β (2*(2*m)) R ≤ 91 * Z β (2*m) R ^ 2 + 30 * Real.exp (-β * δ / m) ^ 2 := by
  have hs := cylinder_of_cost ho
  intro β hβ m hm
  obtain ⟨t,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hm.ne'
  have hh := shift_sum_bound (hs β hβ t)
  rw [power_mass hβ hm (cylinder_lp β R t) (cylinder_operator β R t),overlap_operator hβ] at hh
  rw [Nat.cast_succ]
  linarith only [hh]

theorem swap_pressure {R : Box} (hR : R.Valid) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ β : ℝ, 0 ≤ β → ∀ m : ℕ, 0 < m →
      96 * Z β (2*(2*m)) R ≤ 91 * Z β (2*m) R ^ 2 + 30 * Real.exp (-β * δ / m) ^ 2 := by
  obtain ⟨δ,hd,ho⟩ := orbit_floor hR
  exact ⟨δ,hd,pressure_of_cost ho⟩

theorem cold_even {R : Box} (hR : R.Valid) {m : ℕ} (hm : 0 < m) :
    ∀ᶠ β : ℝ in atTop, 21/20 * Z β (2*(2*m)) R < Z β (2*m) R ^ 2 := by
  obtain ⟨δ,hd,hs⟩ := swap_pressure hR
  filter_upwards [eventually_ge_atTop 0,
    subexp_partition (sides (2*m) R) (c := δ / m) (by positivity)] with β hβ hx
  rw [← mul_div_assoc] at hx
  have hp : 0 < Z β (2*m) R := partition_pos _ _
  change 10 * Real.exp _ ≤ Z β (2*m) R at hx
  linarith only [pow_le_pow_left₀ (by positivity) hx 2,hs β hβ m hm,pow_pos hp 2]

#print axioms subexp_partition
#print axioms pressure_of_cost
#print axioms swap_pressure
#print axioms cold_even
end
end GapChain.Thermal
