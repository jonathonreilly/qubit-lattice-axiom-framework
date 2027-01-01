import RadiusMeetingForm

/-! Characterize the lower edge of the measured energy law by a sparse exponential bound. The vanishing late heat removes the possible zero mass in a support argument. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open StressCharge Real
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

variable {m : ℝ}

theorem measured_of_sparse {C : ℝ}
    (h : ∃ᶠ t : ℝ in atTop, exp (t*m) * (p.u t).V ≤ C) : FaceEdge.Edge p m := by
  let a := ∫ z, FaceEdge.deficit p m z ∂p.law.μ
  have nn : 0 ≤ᵐ[p.law.μ] FaceEdge.deficit p m := ae_of_all _ fun _ => le_max_right _ _
  have zero : a = 0 := by
    apply le_antisymm _ (integral_nonneg_of_ae nn)
    by_contra! ap
    obtain ⟨t,k,lo,hi⟩ := (h.and_eventually ((eventually_gt_atTop 1).and
      (eventually_gt_atTop (1+exp (-m)*C/a)))).exists
    have b := mul_le_mul_of_nonneg_left k (exp_pos (-m)).le
    rw [← mul_assoc,← exp_add,show -m+t*m=(t-1)*m by ring] at b
    have l : (t-1)*a ≤ exp (-m)*C := (FaceEdge.restrict p lo).trans b
    exact (not_lt.mpr l) ((div_lt_iff₀ ap).mp (by linarith only [hi]))
  have eq := (integral_eq_zero_iff_of_nonneg_ae nn (FaceEdge.finite p m)).mp zero
  filter_upwards [eq] with z hz
  change max _ 0 = (0:ℝ) at hz
  have h := le_trans (le_max_left _ _) hz.le
  exact le_of_mul_le_mul_right (sub_nonpos.mp h) (exp_pos _)

theorem measured_budget (e : FaceEdge.Edge p m) {t : ℝ} (a : 1 < t) :
    exp (t*m) * (p.u t).V ≤ exp m * (p.u 1).V := by
  have tp : 0 < t := one_pos.trans a
  rw [p.heat _ tp,p.heat _ one_pos,CurlRay.heat,CurlRay.heat,exp_log tp,exp_log one_pos,
    ← integral_const_mul,← integral_const_mul]
  refine integral_mono_ae ((p.law.finite t tp).const_mul _)
    ((p.law.finite 1 one_pos).const_mul _) ?_
  filter_upwards [e] with z hz
  rw [← exp_add,← exp_add]
  exact exp_le_exp.mpr (by linarith only [mul_le_mul_of_nonneg_left hz (sub_nonneg.mpr a.le)])

theorem no_atom (e : ∀ᵐ z ∂p.law.μ, 0 < p.law.E z → m ≤ p.law.E z) :
    FaceEdge.Edge p m := by
  apply measured_of_sparse p (C:=exp m * (p.u 1).V)
  apply Eventually.frequently
  filter_upwards [eventually_gt_atTop 1] with t a
  by_contra! bad
  have b := sub_pos.mpr bad
  obtain ⟨r,rp,h⟩ := late_heat p (div_pos b (exp_pos (t*m)))
  have tp := one_pos.trans a
  apply (not_lt.mpr (le_refl (exp (t*m)*(p.u t).V)))
  apply lt_of_le_of_lt _ (show exp m*(p.u 1).V + exp (t*m)*(p.u r).V <
      exp (t*m)*(p.u t).V by linarith only [(lt_div_iff₀ (exp_pos (t*m))).mp h])
  rw [p.heat _ tp,p.heat _ one_pos,p.heat _ rp,CurlRay.heat,CurlRay.heat,CurlRay.heat,
    exp_log tp,exp_log one_pos,exp_log rp,← integral_const_mul,← integral_const_mul,
    ← integral_const_mul]
  have i := (p.law.finite 1 one_pos).const_mul (exp m)
  have j := (p.law.finite r rp).const_mul (exp (t*m))
  rw [← integral_add i j]
  refine integral_mono_ae ((p.law.finite t tp).const_mul _) (i.add j) ?_
  filter_upwards [e] with z hz
  rcases (p.law.positive z).eq_or_lt with v|v
  · simp only [← v,mul_zero,exp_zero,mul_one]
    exact le_add_of_nonneg_left (exp_pos _).le
  apply le_add_of_le_of_nonneg _ (by positivity)
  rw [← exp_add,← exp_add]
  exact exp_le_exp.mpr (by linarith only [mul_le_mul_of_nonneg_left (hz v) (sub_nonneg.mpr a.le)])

#print axioms measured_of_sparse
#print axioms measured_budget
#print axioms no_atom
end Channel
end ObliqueWilson.Time.Staple.Radius
