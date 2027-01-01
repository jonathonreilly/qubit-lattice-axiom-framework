import RecoveryRadial

/-! Integrate the loss in the adjusted heat between two times.
The coefficient of the endpoint error tends to zero. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

theorem spend (b : Radial p) {x u v a : ℝ} (hx : 0 < x) (h : x ≤ u) (k : u ≤ v)
    (pay : ∀ t, u ≤ t → t ≤ v → a ≤ 3 * loss p x t) :
    a * (v-u) ≤ 3 * (adjust p x u - adjust p x v) := by
  rcases k.eq_or_lt with rfl|k
  · simp
  obtain ⟨t,ht,e⟩ := exists_hasDerivAt_eq_slope (adjust p x)
    (fun r => -loss p x r) k
    (fun r hr => (adjust_deriv p b x ((hx.trans_le h).trans_le hr.1)).continuousAt.continuousWithinAt)
    (fun r hr => adjust_deriv p b x ((hx.trans_le h).trans hr.1))
  have d := (eq_div_iff (sub_pos.mpr k).ne').mp e
  linarith only [d,mul_le_mul_of_nonneg_right (pay t ht.1.le ht.2.le) (sub_nonneg.mpr k.le)]

theorem refund {x y : ℝ} (hx : 0 < x) (xy : x ≤ y) :
    scaled p y - adjust p x y ≤ x/y * scaled p x := by
  have hy := hx.trans_le xy
  have l : 20/9 * (p.u y).B ≤ (p.u y).V := by
    obtain ⟨a,b,_,A,_⟩ := (p.u y).pos
    unfold FaceRay.Shell.V
    linarith
  have d := (p.u y).pos.2.2.2.2.1
  calc
    _ = x * (y-x) * y^4 * (20/9 * (p.u y).B) := by unfold adjust; ring
    _ ≤ x * y * y^4 * (p.u y).V := by
      have h := sub_nonneg.mpr xy
      gcongr
      linarith
    _ = x/y * scaled p y := by unfold scaled; field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (sixth p hx xy) (by positivity)

variable (A : Axis)

theorem drop (b : Radial p) (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)
    {x y : ℝ} (hx : 0 < x) (xy : 2*x ≤ y) :
    x^8 * A.Q (2*x) ≤ 3 * (scaled p x - scaled p y + x/y * scaled p x) := by
  have h : x ≤ 2*x := by linarith
  have first := spend p b hx le_rfl h (a:=x^7*A.Q (2*x)) (by
    intro t xt ty
    have ht := hx.trans_le xt
    have q := A.pos (2*x) (by positivity)
    calc
      _ ≤ x * t^6 * A.Q t := by
        rw [show x^7 = x*x^6 by ring]
        exact mul_le_mul (by gcongr) (A.decay _ _ ht ty) q (by positivity)
      _ = x * t^4 * A.signal t := by rw [A.realize t ht]; ring
      _ ≤ x * t^4 * (p.u t).H := mul_le_mul_of_nonneg_left (upper t ht) (by positivity)
      _ ≤ _ := loss_bound p hx xt)
  have last := spend p b hx h xy (a:=0) (by
    intro t xt _
    exact le_trans (mul_nonneg (by positivity) (p.u t).bounds.2.2.1)
      (loss_bound p hx (h.trans xt)))
  rw [show adjust p x x = scaled p x by simp [adjust]] at first
  linarith only [first,last,refund p hx (h.trans xy)]

#print axioms spend
#print axioms refund
#print axioms drop
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
