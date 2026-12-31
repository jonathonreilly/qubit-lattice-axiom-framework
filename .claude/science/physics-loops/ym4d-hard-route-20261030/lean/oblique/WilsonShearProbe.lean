import WilsonShearLossConverse

/-! One fixed compact probe. Use the spatially even part of a
probability measure on a bounded spacetime set. The time coordinate
is depth measured inward from the near face of the probe. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe
open Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p)

abbrev Point := ℝ × (Fin 3 → ℝ)

structure Shape where
  ν : Measure Point
  prob : IsProbabilityMeasure ν
  bounded : ∀ᵐ x ∂ν, 0 ≤ x.1 ∧ x.1 ≤ 1/2 ∧ ∑ i, |x.2 i| ≤ 1

attribute [local instance] Shape.prob
variable (P : Shape)

def mode (e : ℝ) (k : Fin 3 → ℝ) (x : Point) :=
  exp (-x.1*e) * cos (∑ i, x.2 i * k i)

def amplitude (z : α) := ∫ x, mode (p.law.E z) (K.k z) x ∂P.ν

theorem bound (z : α) : ∀ᵐ x ∂P.ν, ‖mode (p.law.E z) (K.k z) x‖ ≤ 1 := by
  filter_upwards [P.bounded] with x hx
  rw [mode,Real.norm_eq_abs,abs_mul,abs_of_pos (exp_pos _)]
  have e := mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hx.1) (p.law.positive z)
  exact mul_le_one₀ (exp_le_one_iff.mpr e) (abs_nonneg _) (abs_cos_le_one _)

theorem amp_le (z : α) : |amplitude K P z| ≤ 1 := by
  simpa [amplitude] using norm_integral_le_of_norm_le_const (bound K P z)

theorem amp_meas : AEMeasurable (amplitude K P) p.law.μ := by
  have E : AEMeasurable p.law.E p.law.μ := by
    apply (p.law.finite 1 one_pos).aemeasurable.log.neg.congr
    exact .of_forall fun x => by simp
  have m : Measurable (fun a : (ℝ × (Fin 3 → ℝ)) × Point => mode a.1.1 a.1.2 a.2) := by
    unfold mode
    fun_prop
  have k : Measurable K.k := measurable_pi_lambda _ K.measurable
  exact (m.stronglyMeasurable.integral_prod_right' (ν:=P.ν)).measurable.comp_aemeasurable
    (E.prodMk k.aemeasurable)

theorem low (z : α) (small : p.law.E z ≤ 1) : 1/4 ≤ amplitude K P z := by
  have m : Measurable (mode (p.law.E z) (K.k z)) := by unfold mode; fun_prop
  have h := Integrable.of_bound m.aestronglyMeasurable 1 (bound K P z)
  suffices (∫ _ : Point, (1:ℝ)/4 ∂P.ν) ≤ amplitude K P z by simpa using this
  apply integral_mono_ae (integrable_const _) h
  filter_upwards [P.bounded] with x hx
  have a : |∑ i, x.2 i * K.k z i| ≤ 1 := by
    refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum ?_).trans hx.2.2)
    intro i _
    have b := (single_le_sum (f:=fun j => K.k z j^2)
      (fun j _ => sq_nonneg _) (mem_univ i)).trans (K.cone z)
    rw [abs_mul]
    exact mul_le_of_le_one_right (abs_nonneg _)
      (by nlinarith [sq_abs (K.k z i),p.law.positive z])
  have c : 1/2 ≤ cos (∑ i, x.2 i * K.k z i) := by
    apply le_trans _ one_sub_sq_div_two_le_cos
    nlinarith [abs_le.mp a]
  have e : 1/2 ≤ exp (-x.1*p.law.E z) := by
    refine le_trans ?_ (Real.add_one_le_exp _)
    nlinarith only [mul_le_mul_of_nonneg_left small hx.1,hx.2.1]
  exact le_trans (by norm_num : (1:ℝ)/4 ≤ 1/2*(1/2)) (mul_le_mul e c (by norm_num) (exp_pos _).le)

#print axioms amp_meas
#print axioms amp_le
#print axioms low
end ObliqueWilson.Time.Shear.Probe
