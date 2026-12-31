import WilsonShearTwelfth

/-! The correction is computed after matching a fixed finite table.
The heat at one half here belongs solely to the continuum law. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

open Moments
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)

theorem charge (k : ℕ) :
    R (k+1)^12 * penalty K P k ≤ Moments.factor * (p.u (1/2)).V := by
  let c := (delta k).coeff
  let s := range (2*width (k+1)+1)
  let f (i : ℕ) (z : α) := c i *
    (exp (-time (k+1) i * p.law.E z) * amplitude K P z ^ 2)
  have u (i : ℕ) (_ : i ∈ s) : Integrable (f i) p.law.μ := by
    have := R_pos (k+1)
    exact (visible K P (r:=time (k+1) i) (by unfold time tick; positivity)).1.const_mul _
  have a : penalty K P k = ∫ z, ∑ i ∈ s, f i z ∂p.law.μ := by
    rw [penalty,deduction,integral_finsetSum _ u]
    refine sum_congr rfl fun i _ => ?_
    rw [signal,← integral_const_mul]
  rw [a,p.heat _ (by norm_num),CurlRay.heat,Real.exp_log (by norm_num : (0:ℝ)<1/2),
    ← integral_const_mul,← integral_const_mul]
  refine integral_mono ((integrable_finsetSum _ u).const_mul _)
    ((p.law.finite _ (by norm_num)).const_mul _) fun z => ?_
  change R (k+1)^12 * deduction k
    (fun i => exp (-time (k+1) i * p.law.E z)*amplitude K P z ^ 2) ≤ _
  rw [expansion]
  exact gain _ (p.law.positive _) (by nlinarith [abs_le.mp (amp_le K P z)])

theorem bounded_cost (k : ℕ) :
    R (k+1)^11 * penalty K P k ≤ Moments.factor * (p.u (1/2)).V := by
  have h : 1 ≤ R (k+1) := one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2)
  have v := (p.u (1/2)).bounds.1
  have b : 0 ≤ Moments.factor := by unfold Moments.factor; positivity
  apply le_of_mul_le_mul_left _ (R_pos (k+1))
  linarith only [charge K P k,mul_le_mul_of_nonneg_right h (mul_nonneg b v)]

#print axioms charge
#print axioms bounded_cost
end ObliqueWilson.Time.Shear.Probe.LocalTime
