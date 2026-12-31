import WilsonShearBisection

/-! The nonnegative shell coefficients and first moment force
a power of six at every scale, prior to any mass edge hypothesis. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}

theorem sixth (p : FaceRay.Data α) {x y : ℝ} (hx : 0 < x) (xy : x ≤ y) :
    y^6 * (p.u y).V ≤ x^6 * (p.u x).V := by
  have hy := hx.trans_le xy
  rcases (p.u y).bounds.1.eq_or_lt with zero|live
  · rw [← zero,mul_zero]
    exact mul_nonneg (by positivity) (p.u x).bounds.1
  have pos (z : ℝ) (hz : 0 < z) (zy : z ≤ y) : 0 < (p.u z).V :=
    lt_of_lt_of_le (mul_pos (exp_pos _) live) (lower_support p hz zy)
  let g (z : ℝ) := log (z^6 * (p.u z).V)
  have eq (z : ℝ) (hz : 0 < z) (zy : z ≤ y) :
      g z = 6*log z + log (p.u z).V := by
    unfold g
    rw [log_mul (by positivity : z^6 ≠ 0) (pos z hz zy).ne',log_pow]
    norm_num
  apply (log_le_log_iff (mul_pos (by positivity) live)
    (mul_pos (by positivity) (pos x hx xy))).mp
  apply bisect g (C:=6/x^2) xy
  intro u v xu uv vy
  have hu := hx.trans_le xu
  have hv := hu.trans_le uv
  have b := Real.log_le_log (mul_pos (exp_pos _) (pos v hv vy)) (lower_support p hu uv)
  rw [log_mul (exp_pos _).ne' (pos v hv vy).ne',log_exp] at b
  rw [eq u hu (uv.trans vy),eq v hv vy]
  linarith only [b,slope_error hx xu uv]

theorem comparison (K : Momentum p) {x y : ℝ} (hx : 0 < x) (h : 3*x ≤ y) :
    y^6 * M K y ≤ (3*x)^6 * M K x := by
  have a : 0 < 3*x := by positivity
  exact (mul_le_mul_of_nonneg_left (sandwich K (a.trans_le h)).2 (by positivity)).trans
    ((sixth p a h).trans (mul_le_mul_of_nonneg_left (sandwich K hx).1 (by positivity)))

#print axioms sixth
#print axioms comparison
end ObliqueWilson.Time.Shear.Smear
