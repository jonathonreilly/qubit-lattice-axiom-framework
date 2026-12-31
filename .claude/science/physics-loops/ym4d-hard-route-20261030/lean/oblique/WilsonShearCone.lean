import WilsonShearModeLimit
import WilsonTransversePeak

/-! Recover a later point reading from matched spatial averages,
assuming only the forward cone for the spatial momenta of the V law. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}

structure Momentum (p : FaceRay.Data α) where
  k : α → Fin 3 → ℝ
  measurable : ∀ i, Measurable (fun z => k z i)
  cone : ∀ z, ∑ i, k z i ^ 2 ≤ p.law.E z ^ 2

theorem one_coord (x : ℝ) : 1+x^2 ≤ exp |x| := by
  have h := Real.sum_le_exp_of_nonneg (abs_nonneg x) 4
  norm_num [sum_range_succ,Nat.factorial] at h
  have a := mul_nonneg (abs_nonneg x) (sq_nonneg (2*|x|-3))
  nlinarith [sq_abs x,abs_nonneg x]

variable (K : Momentum p) {r : ℝ}

theorem light (z : α) (hr : 0 < r) :
    denom r (K.k z) ≤ exp (2*r*p.law.E z) := by
  have a : ∑ i, |K.k z i| ≤ 2*p.law.E z := by
    have h := K.cone z
    simp only [Fin.sum_univ_three] at h ⊢
    have b := p.law.positive z
    nlinarith [sq_abs (K.k z 0),sq_abs (K.k z 1),sq_abs (K.k z 2),
      sq_nonneg (|K.k z 0|-|K.k z 1|),sq_nonneg (|K.k z 0|-|K.k z 2|),
      sq_nonneg (|K.k z 1|-|K.k z 2|)]
  refine (prod_le_prod (fun i _ => by positivity) (fun i _ => one_coord (r*K.k z i))).trans ?_
  rw [← Real.exp_sum]
  apply Real.exp_monotone
  simp only [abs_mul,abs_of_pos hr,← mul_sum]
  linarith only [mul_le_mul_of_nonneg_left a hr.le]

def M (r : ℝ) := ∫ z, exp (-r*p.law.E z) / denom r (K.k z) ∂p.law.μ

theorem sandwich (hr : 0 < r) : (p.u (3*r)).V ≤ M K r ∧ M K r ≤ (p.u r).V := by
  have a (z : α) : 0 < denom r (K.k z) := by linarith [denom_one r (K.k z)]
  have h (z : α) : exp (-r*p.law.E z) / denom r (K.k z) ≤ exp (-r*p.law.E z) :=
    div_le_self (exp_pos _).le (denom_one r (K.k z))
  have m : Measurable (fun z => denom r (K.k z)) := by
    unfold denom
    exact Finset.measurable_prod _ fun i _ =>
      measurable_const.add ((measurable_const.mul (K.measurable i)).pow_const _)
  have f := p.law.finite r hr
  have g : Integrable (fun z => exp (-r*p.law.E z) / denom r (K.k z)) p.law.μ :=
    f.mono_nonneg (f.aemeasurable.div m.aemeasurable).aestronglyMeasurable
      (.of_forall fun z => div_nonneg (exp_pos _).le (a z).le) (.of_forall h)
  rw [p.heat _ (by positivity),p.heat _ hr,CurlRay.heat,CurlRay.heat,
    Real.exp_log hr,Real.exp_log (by positivity : 0 < 3*r)]
  refine ⟨integral_mono (p.law.finite _ (by positivity)) g (fun z => ?_),integral_mono g f h⟩
  apply (le_div_iff₀ (a z)).mpr
  refine (mul_le_mul_of_nonneg_left (light K z hr) (exp_pos _).le).trans ?_
  rw [← Real.exp_add]
  exact le_of_eq (by ring_nf)

#print axioms one_coord
#print axioms light
#print axioms sandwich
end ObliqueWilson.Time.Shear.Smear
