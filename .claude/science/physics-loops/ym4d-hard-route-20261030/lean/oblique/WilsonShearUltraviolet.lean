import WilsonShearCone

/-! Even the minimal spectral slope of the shell formulas excludes
a nonzero shear response bounded by a constant times radius⁻⁴. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}

theorem radial_floor (v : FaceRay.Shell) : 6*v.V ≤ v.D := by
  obtain ⟨a,b,c,d,e,f⟩ := v.pos
  unfold FaceRay.Shell.V FaceRay.Shell.D
  linarith

theorem half (p : FaceRay.Data α) {r : ℝ} (hr : 0 < r) :
    5/4 * (r^4 * (p.u r).V) ≤ (r/2)^4 * (p.u (r/2)).V := by
  have h := radial_floor (p.u r)
  rw [p.derivative r hr] at h
  have e : 20 ≤ exp 3 := by
    have a := pow_le_pow_left₀ (by norm_num) Real.exp_one_gt_d9.le 3
    have b := Real.exp_nat_mul 1 3
    norm_num at a b
    linarith
  have q : 20*(p.u r).V ≤ (p.u (r/2)).V := by
    refine le_trans ?_ (FaceRay.support (a:=3) p (by positivity) hr)
    exact mul_le_mul e (by linarith only [h]) (p.u r).bounds.1 (exp_pos _).le
  linarith only [mul_le_mul_of_nonneg_left q (by positivity : 0 ≤ r^4)]

theorem arbitrarily_large (K : Momentum p) {x : ℝ} (hx : 0 < x)
    (live : 0 < (p.u x).V) (C : ℝ) :
    ∃ r, 0 < r ∧ r ≤ x/3 ∧ C < r^4 * M K r := by
  have seq (n : ℕ) : (5/4:ℝ)^n * (x^4 * (p.u x).V) ≤
      (x/2^n)^4 * (p.u (x/2^n)).V := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ',mul_assoc,pow_succ (2:ℝ) n,show x/(2^n*2) = x/2^n/2 by ring]
      exact (mul_le_mul_of_nonneg_left ih (by norm_num)).trans (half p (by positivity))
  obtain ⟨n,hn⟩ := pow_unbounded_of_one_lt (81*C/(x^4*(p.u x).V)) (by norm_num : (1:ℝ) < 5/4)
  let r := x/2^n/3
  have hp : 0 < r := by unfold r; positivity
  refine ⟨r,hp,div_le_div_of_nonneg_right (div_le_self hx.le (one_le_pow₀ (by norm_num))) (by norm_num),?_⟩
  have b := ((div_lt_iff₀ (by positivity)).mp hn).trans_le (seq n)
  rw [show x/2^n = 3*r by unfold r; ring] at b
  linarith only [b,mul_le_mul_of_nonneg_left (sandwich K hp).1 (by positivity : 0 ≤ r^4)]

#print axioms radial_floor
#print axioms half
#print axioms arbitrarily_large
end ObliqueWilson.Time.Shear.Smear
