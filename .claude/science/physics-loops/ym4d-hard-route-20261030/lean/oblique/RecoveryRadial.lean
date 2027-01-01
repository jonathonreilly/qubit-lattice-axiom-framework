import RecoveryHeat

/-! The extra radial integration by parts for the s q column.
It is separate from the two identities in FaceRay.Data. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

def Radial : Prop := ∀ t, 0 < t → HasDerivAt (fun u => (p.u u).B)
  (-(4*(p.u t).B+3*(p.u t).C)/t) t

theorem radial_of_moment {β : Type*} [MeasurableSpace β] (S : CurlRay.Spectrum β)
    (heat : ∀ t, 0 < t → (p.u t).B = CurlRay.heat S (log t))
    (moment : ∀ t, 0 < t → 4*(p.u t).B + 3*(p.u t).C = t*CurlRay.moment S (log t)) :
    Radial p := by
  intro t ht
  rw [moment t ht,neg_div,mul_div_cancel_left₀ _ ht.ne']
  exact (heat_deriv S ht).congr_of_eventuallyEq
    ((lt_mem_nhds ht).mono fun u hu => heat u hu)

def scaled (t : ℝ) := t^6 * (p.u t).V

def adjust (x t : ℝ) := scaled p t - 20/9 * x * (t-x) * (t^4 * (p.u t).B)

def loss (x t : ℝ) := t^5 * ((p.u t).D-6*(p.u t).V) +
  20/9*x*t^4*(p.u t).B - 20/3*x*(t-x)*t^3*(p.u t).C

theorem adjust_deriv (b : Radial p) (x : ℝ) {t : ℝ} (ht : 0 < t) :
    HasDerivAt (adjust p x) (-loss p x t) t := by
  have i := hasDerivAt_id' t
  have h := ((i.fun_pow 6).mul (V_deriv p ht)).sub
    (((i.sub_const x).const_mul (20/9*x)).mul ((i.fun_pow 4).mul (b t ht)))
  convert h using 1 <;> try rfl
  simp only [loss,Pi.mul_apply,Nat.cast_ofNat,Nat.reduceSub]
  field_simp
  ring

theorem loss_bound {x t : ℝ} (hx : 0 < x) (h : x ≤ t) :
    x * t^4 * (p.u t).H ≤ 3 * loss p x t := by
  have ht := hx.trans_le h
  obtain ⟨_,b,c,_,_,C⟩ := (p.u t).pos
  have q : 0 ≤ 4*t^2 - 4*x*(t-x) - x*t := by
    nlinarith only [sq_nonneg (t-x),sq_nonneg t,sq_nonneg x]
  unfold loss FaceRay.Shell.D FaceRay.Shell.V FaceRay.Shell.H
  linarith only [mul_nonneg q (mul_nonneg (pow_nonneg ht.le 3) C),
    mul_nonneg (pow_nonneg ht.le 5) (add_nonneg b c)]

#print axioms radial_of_moment
#print axioms adjust_deriv
#print axioms loss_bound
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
