import WilsonShearRatio

/-! The slope controls any possible zero energy term. In an
integral estimate we may dominate it by an arbitrarily late heat. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}
open Filter Topology Wave.Band.Transverse
variable {A : Axis} {D : ℕ} (P : Rotation A D) (K : Momentum p) (L : Mesh)

theorem M_pos (live : p.law.μ ≠ 0) {r : ℝ} (hr : 0 < r) : 0 < M K r := by
  refine lt_of_lt_of_le ?_ (sandwich K hr).1
  have a : 0 < 3*r := by positivity
  rw [p.heat _ a,CurlRay.heat,Real.exp_log a,
    integral_pos_iff_support_of_nonneg (fun _ => (exp_pos _).le) (p.law.finite _ a)]
  simpa [Function.support,Real.exp_ne_zero] using Measure.measure_univ_pos.mpr live

theorem M_integrable (live : p.law.μ ≠ 0) {r : ℝ} (hr : 0 < r) :
    Integrable (fun z => exp (-r*p.law.E z) / denom r (K.k z)) p.law.μ := by
  by_contra h
  exact (M_pos K live hr).ne' (integral_undef h)

theorem late_heat (p : FaceRay.Data α) {ε : ℝ} (he : 0 < ε) :
    ∃ t : ℝ, 0 < t ∧ (p.u t).V < ε := by
  have h (n : ℕ) : R n * (p.u (R n)).V ≤ (p.u 1).V := by
    induction n with
    | zero => simp [R]
    | succ n ih =>
      have a := R_pos n
      have q := half p (R_pos (n+1))
      rw [R_succ,mul_div_cancel_left₀ _ (by norm_num : (2:ℝ) ≠ 0)] at q
      have b : 2 * (p.u (2*R n)).V ≤ (p.u (R n)).V := by
        apply le_of_mul_le_mul_left _ (show 0 < R n ^ 4 by positivity)
        linarith only [q,mul_nonneg (show 0 ≤ R n ^ 4 by positivity) (p.u (2*R n)).bounds.1]
      rw [R_succ]
      linarith only [ih,mul_le_mul_of_nonneg_left b a.le]
  obtain ⟨n,hn⟩ := pow_unbounded_of_one_lt ((p.u 1).V / ε) (by norm_num : (1:ℝ) < 2)
  refine ⟨R n,R_pos n,lt_of_mul_lt_mul_left ?_ (R_pos n).le⟩
  exact (h n).trans_lt ((div_lt_iff₀ he).mp hn)

#print axioms M_pos
#print axioms M_integrable
#print axioms late_heat
end ObliqueWilson.Time.Shear.Smear
