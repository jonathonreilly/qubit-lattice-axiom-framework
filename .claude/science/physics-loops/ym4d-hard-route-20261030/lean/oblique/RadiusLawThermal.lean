import RadiusLawIntegers

/-! The independently supplied continuum heat law gives a normalized positive Hankel kernel with a compact representation on the same interval. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

open Real
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

def shifted (t : ℝ) := if 0 ≤ t then (p.u (1+t)).V else 0

theorem shifted_at {t : ℝ} (h : 0 ≤ t) :
    shifted p t = ∫ z, exp (-(1+t) * p.law.E z) ∂p.law.μ := by
  have a : 0 < 1+t := by linarith
  rw [shifted,if_pos h,p.heat _ a,CurlRay.heat,exp_log a]

theorem shifted_gram {ι : Type} [Fintype ι] (c s : ι → ℝ)
    (hs : ∀ i, 0 ≤ s i) (t : ℝ) (a : 0 ≤ t) : 0 ≤ form c (shifted p) s t := by
  let f (i j : ι) (z : α) := c i*c j * exp (-(1+(s i+s j+t)) * p.law.E z)
  have h (i j : ι) (_ : j ∈ univ) : Integrable (f i j) p.law.μ :=
    (p.law.finite _ (by linarith [hs i,hs j] : 0 < 1+(s i+s j+t))).const_mul _
  have k : form c (shifted p) s t = ∫ z, ∑ i, ∑ j, f i j z ∂p.law.μ := by
    rw [integral_finsetSum _ (fun i _ => integrable_finsetSum _ (h i))]
    refine sum_congr rfl fun i _ => ?_
    rw [integral_finsetSum _ (h i)]
    refine sum_congr rfl fun j _ => ?_
    rw [shifted_at p (add_nonneg (add_nonneg (hs i) (hs j)) a),← integral_const_mul]
  rw [k]
  apply integral_nonneg
  intro z
  let E := p.law.E z
  apply le_of_le_of_eq (mul_nonneg (exp_pos (-(1+t)*E)).le
    (sq_nonneg (∑ i, c i * exp (-(s i)*E))))
  rw [sq,Finset.sum_mul_sum,mul_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [mul_sum]
  refine sum_congr rfl fun j _ => ?_
  unfold f
  rw [show -(1+(s i+s j+t))*p.law.E z = -(1+t)*E + (-(s i)*E + -(s j)*E) by
    unfold E; ring,exp_add,exp_add]
  ring

theorem thermal_family (v : 0 < (p.u 1).V) :
    ((p.u 1).V)⁻¹ • shifted p ∈ family := by
  have k : shifted p 0 = (p.u 1).V := by simp [shifted]
  refine ⟨?_,by rw [Pi.smul_apply,smul_eq_mul,k,inv_mul_cancel₀ v.ne']⟩
  constructor
  · intro t
    rw [Pi.smul_apply,smul_eq_mul,← div_eq_inv_mul]
    rcases lt_or_ge t 0 with b|b
    · simp [shifted,b.not_ge]
    refine ⟨div_nonneg ?_ v.le,(div_le_one v).mpr ?_⟩
    · rw [shifted_at p b]
      exact integral_nonneg fun z => (exp_pos _).le
    rw [← k,shifted_at p b,shifted_at p le_rfl]
    apply integral_mono (p.law.finite _ (by linarith)) (p.law.finite _ (by norm_num))
    intro z
    exact exp_le_exp.mpr (mul_le_mul_of_nonneg_right (by linarith) (p.law.positive z))
  · intro t b
    simp [shifted,b.not_ge]
  intro ι inst c s hs t a
  rw [form_smul]
  exact mul_nonneg (inv_nonneg.mpr v.le) (shifted_gram p c s hs t a)

#print axioms shifted_at
#print axioms shifted_gram
#print axioms thermal_family
end ObliqueWilson.Time.Staple.Radius.Channel.Law
