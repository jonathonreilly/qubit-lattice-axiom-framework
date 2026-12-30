import WilsonTimeDichotomy

/-!
Positive spectral support implies that the terminal term in
the finite recovery estimate disappears, without assuming
a spectral gap or a power bound at the last index.
-/
noncomputable section
open MeasureTheory Real StressCharge Filter Topology
namespace ObliqueWilson.Time.Regular
open ObliqueWilson.Time.Dyadic

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  {A : Axis} (sup : supported p A)

include sup in
theorem vanishing : Tendsto (Z p) atTop (𝓝 0) := by
  let F (n : ℕ) (z : α) := exp (-R (n+7) * p.law.E z)
  have finite (n) : Integrable (F n) p.law.μ := p.law.finite _ (R_pos _)
  have bound (n) : ∀ᵐ z ∂p.law.μ, ‖F n z‖ ≤ F 0 z := by
    apply ae_of_all
    intro z
    have e : R (0+7) ≤ R (n+7) := pow_le_pow_right₀ (by norm_num) (by omega)
    rw [norm_of_nonneg (exp_pos _).le]
    exact exp_monotone (mul_le_mul_of_nonneg_right (neg_le_neg e) (p.law.positive _))
  have high : Tendsto (fun n : ℕ => R (n+7)) atTop atTop := by
    apply tendsto_atTop_mono (f:=fun n : ℕ => (2:ℝ)^n)
    · exact fun n => pow_le_pow_right₀ (by norm_num) (by omega)
    exact tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have lim : ∀ᵐ z ∂p.law.μ, Tendsto (fun n => F n z) atTop (𝓝 0) := by
    filter_upwards [sup] with z hz
    simpa only [Function.comp_def,F,neg_mul] using
      tendsto_exp_neg_atTop_nhds_zero.comp (high.atTop_mul_const hz.2)
  have t := tendsto_integral_of_dominated_convergence (F:=F) (f:=fun _ => 0)
    (F 0) (fun n => (finite n).aestronglyMeasurable) (finite 0) bound lim
  rw [integral_zero] at t
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds t (Z_nn p)
  intro n
  have u := dominates p n
  rw [envelope,p.heat _ (R_pos _),CurlRay.heat,exp_log (R_pos _)] at u
  exact le_of_mul_le_mul_left u (by positivity)

theorem weighted (gap : Gap A) (s : supported p A) :
    Tendsto (fun k : ℕ => 256^k * Z p k) atTop (𝓝 0) := by
  obtain ⟨B,_,b⟩ := bounded p A s gap
  have u : Summable (fun k : ℕ => 256^k * Z p k) :=
    summable_of_sum_range_le (fun k => mul_nonneg (by positivity) (Z_nn p k))
      (fun m => (b m).le)
  exact u.tendsto_atTop_zero

#print axioms vanishing
#print axioms weighted
end ObliqueWilson.Time.Regular
