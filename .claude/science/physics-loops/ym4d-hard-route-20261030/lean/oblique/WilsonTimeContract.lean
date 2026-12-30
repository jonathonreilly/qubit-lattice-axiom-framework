import WilsonTimeGrid

/-!
Positive physical heat energies and a gap imply strict contraction
on late annuli. The moving boundary of the annulus presents no
limit interchange, since both arguments are at the same x.
-/
noncomputable section
open Real Filter StressCharge MeasureTheory
namespace ObliqueWilson.Time.Angular
open ObliqueWilson.Time.Dyadic

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Window)
  {A : Axis} (sup : supported p A) (live : p.law.μ ≠ 0)
  (defined : ∀ k, SummableAt p L k)

include live in
theorem heat_positive {t : ℝ} (tp : 0 < t) : 0 < (p.u t).V := by
  rw [p.heat _ tp,CurlRay.heat,exp_log tp]
  apply (integral_pos_iff_support_of_nonneg (fun z => (exp_pos _).le)
    (p.law.finite _ tp)).mpr
  rw [show Function.support (fun z => exp (-t*p.law.E z)) = Set.univ from
    Set.eq_univ_of_forall fun _ => (exp_pos _).ne',pos_iff_ne_zero]
  exact Measure.measure_univ_ne_zero.mpr live

theorem contraction {m : ℝ} (support : ∀ᵐ z ∂p.law.μ, m ≤ p.law.E z) (mp : 0 < m)
    {k : ℕ} (big : 258 ≤ R (k+6)*m) (x : X) :
    258 * density p L (k+1) x ≤ density p L k x := by
  by_cases b : L.f x = 0
  · simp [density,weight,b]
  have u := (fits k (L.admissible.2.2 x b)).1
  have tp := (R_pos _).trans_le u
  have e : radius (k+1) x = 2 * radius k x := by
    rw [radius,show R (k+1+7)=2*R (k+6+1) from R_succ _,radius,mul_assoc]
  have r : 258 ≤ exp (radius k x*m) := by
    have v := big.trans (mul_le_mul_of_nonneg_right u mp.le)
    linarith only [v,add_one_le_exp (radius k x*m)]
  rw [density,density,e,mul_left_comm]
  exact mul_le_mul_of_nonneg_left ((mul_le_mul_of_nonneg_right r
    (p.u _).bounds.1).trans (decay p support tp)) (nonnegative L _)

include sup live defined in
theorem strict (gap : Gap A) :
    ∀ᶠ k : ℕ in atTop, 257 * value p L (k+1) < value p L k := by
  obtain ⟨m,mp,h⟩ := gap.2
  have s : ∀ᵐ z ∂p.law.μ, m ≤ p.law.E z := by
    filter_upwards [sup] with z hz
    exact h _ hz.1 hz.2
  obtain ⟨j,hj⟩ := pow_unbounded_of_one_lt (258/m) (by norm_num : (1:ℝ) < 2)
  filter_upwards [eventually_ge_atTop j] with k hk
  have b : 258 ≤ R (k+6)*m :=
    (div_le_iff₀ mp).mp (hj.le.trans (pow_le_pow_right₀ (by norm_num) (by omega)))
  have v : 0 < value p L (k+1) := (mul_pos (positive L)
    (heat_positive p live (R_pos _))).trans_le (bounds p L (defined (k+1))).1
  apply (mul_lt_mul_of_pos_right (by norm_num : (257:ℝ) < 258) v).trans_le
  obtain ⟨x,a⟩ := combined p L (defined (k+1))
  obtain ⟨y,d⟩ := combined p L (defined k)
  rw [a,d,← integral_const_mul]
  exact integral_mono (x.const_mul _) y (contraction p L s mp b)

#print axioms heat_positive
#print axioms contraction
#print axioms strict
end ObliqueWilson.Time.Angular
