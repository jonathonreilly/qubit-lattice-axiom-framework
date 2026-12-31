import WilsonShearUltraviolet

/-! Integrate a one-sided slope without differentiating the
spectral integral. Bisection removes the quadratic error. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}

theorem bisect (g : ℝ → ℝ) {x y C : ℝ} (xy : x ≤ y)
    (localBound : ∀ u v, x ≤ u → u ≤ v → v ≤ y → g v - g u ≤ C*(v-u)^2) :
    g y ≤ g x := by
  have h (n : ℕ) (u v : ℝ) (xu : x ≤ u) (uv : u ≤ v) (vy : v ≤ y) :
      2^n * (g v - g u) ≤ C*(v-u)^2 := by
    induction n generalizing u v with
    | zero => simpa using localBound u v xu uv vy
    | succ n ih =>
      have a := ih u ((u+v)/2) xu (by linarith) (by linarith)
      have b := ih ((u+v)/2) v (by linarith) (by linarith) vy
      rw [pow_succ]
      linarith only [a,b]
  by_contra! a
  obtain ⟨n,hn⟩ := pow_unbounded_of_one_lt (C*(y-x)^2/(g y-g x)) (by norm_num : (1:ℝ) < 2)
  exact (not_lt_of_ge (h n x y le_rfl xy le_rfl)) ((div_lt_iff₀ (sub_pos.mpr a)).mp hn)

theorem lower_support (p : FaceRay.Data α) {u v : ℝ} (hu : 0 < u) (uv : u ≤ v) :
    exp (6*(v-u)/v) * (p.u v).V ≤ (p.u u).V := by
  have hv := hu.trans_le uv
  have h := radial_floor (p.u v)
  rw [p.derivative v hv] at h
  refine le_trans ?_ (FaceRay.support (a:=6*(v-u)/v) p hu hv)
  apply mul_le_mul_of_nonneg_left _ (exp_pos _).le
  field_simp
  linarith only [mul_le_mul_of_nonneg_left h (sub_nonneg.mpr uv)]

theorem slope_error {x u v : ℝ} (hx : 0 < x) (xu : x ≤ u) (uv : u ≤ v) :
    6 * (log v - log u) - 6*(v-u)/v ≤ (6/x^2) * (v-u)^2 := by
  have hu := hx.trans_le xu
  have hv := hu.trans_le uv
  calc
    _ ≤ 6 * (v/u - 1) - 6*(v-u)/v := by
      rw [← log_div hv.ne' hu.ne']
      linarith only [log_le_sub_one_of_pos (div_pos hv hu)]
    _ = 6*(v-u)^2/(u*v) := by field_simp
    _ ≤ 6*(v-u)^2/x^2 := div_le_div_of_nonneg_left (by positivity) (by positivity)
      (by rw [sq]; exact mul_le_mul xu (xu.trans uv) hx.le hu.le)
    _ = _ := by ring

#print axioms bisect
#print axioms lower_support
#print axioms slope_error
end ObliqueWilson.Time.Shear.Smear
