import WilsonShearAtom

/-! A lower edge for positive energies forces exponential decay of
the ratio even if the support hypothesis allows zero energy. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}
open Filter Topology Wave.Band.Transverse
variable {A : Axis} {D : ℕ} (P : Rotation A D) (K : Momentum p) (L : Mesh)

theorem double_denom (r : ℝ) (k : Fin 3 → ℝ) : denom r k ≤ denom (2*r) k := by
  unfold denom
  exact prod_le_prod (fun _ _ => by positivity) fun i _ => by
    linarith only [sq_nonneg (r*k i)]

theorem rate (live : p.law.μ ≠ 0) {δ : ℝ}
    (edge : ∀ᵐ z ∂p.law.μ, 0 < p.law.E z → δ ≤ p.law.E z)
    {r : ℝ} (hr : 0 < r) : M K (2*r) ≤ exp (-r*δ) * M K r := by
  by_contra! h
  obtain ⟨t,ht,ht'⟩ := late_heat p (sub_pos.mpr h)
  apply (not_le.mpr ht')
  rw [sub_le_iff_le_add',p.heat _ ht,CurlRay.heat,Real.exp_log ht]
  have i := p.law.finite t ht
  have j := (M_integrable K live hr).const_mul (exp (-r*δ))
  rw [M,M,← integral_const_mul,← integral_add j i]
  refine integral_mono_ae (M_integrable K live (by positivity)) (j.add i) ?_
  filter_upwards [edge] with z hz
  have a : 0 < denom r (K.k z) := by linarith [denom_one r (K.k z)]
  rcases (p.law.positive z).eq_or_lt with e|e
  · rw [← e]
    simp only [mul_zero,exp_zero]
    exact (div_le_self zero_le_one (denom_one _ _)).trans
      (le_add_of_nonneg_left (by positivity))
  · apply le_add_of_le_of_nonneg _ (exp_pos _).le
    rw [← mul_div_assoc,← Real.exp_add]
    refine (div_le_div_of_nonneg_left (exp_pos _).le a (double_denom _ _)).trans ?_
    apply div_le_div_of_nonneg_right _ a.le
    apply Real.exp_monotone
    linarith only [mul_le_mul_of_nonneg_left (hz e) hr.le]

#print axioms double_denom
#print axioms rate
end ObliqueWilson.Time.Shear.Smear
