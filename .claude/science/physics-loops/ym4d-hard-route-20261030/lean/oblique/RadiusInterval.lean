import RadiusOctave

/-! Step from the interval mean to the later endpoint for
sufficiency. Use the earlier endpoint for necessity. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Averages
open Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)


variable {r : ℕ}

theorem sufficient (hr : 1 ≤ r) (test : Pass L r) : Occasional L (twin L) r := by
  obtain ⟨C,hC,m⟩ := test
  refine ⟨1024*C,frequently_atTop.2 fun J => ?_⟩
  obtain ⟨j,high,h⟩ := frequently_atTop.1 m J
  refine ⟨j+1,by omega,?_⟩
  refine (h.and_eventually ((ends L j).and
    ((ends L 0).and (Shear.Probe.positive L (twin L) (j+1))))).mono ?_
  rintro n ⟨a,b,c,d⟩
  rw [← at_scale] at d
  rw [pow_zero] at c
  have w := mul_le_mul_of_nonneg_right (factor r j hr) d
  have v := mul_le_mul_of_nonneg_left b.1 (show 0 ≤ multiplier r j by
    unfold multiplier R; positivity)
  linarith only [w,v,a,mul_le_mul_of_nonneg_left c.2 hC.le]

theorem necessary (g : Local p L) (live : ∀ t, 0 < t → 0 < (p.u t).V)
    {δ : ℝ} (hd : 0 < δ) (edge : ∀ᵐ z ∂p.law.μ, 0 < p.law.E z → δ ≤ p.law.E z)
    (r : ℕ) : Pass L r := by
  have t := Drift.dyadic p L (twin L) (rev L) (Averages.thin p L g) (live _ one_pos)
  have ok := Drift.reference p L (twin L) (Averages.thin p L g) (live _ one_pos)
  refine ⟨1,one_pos,(cooling p hd edge (live _ (R_pos 1))).frequently.mono fun j hj => ?_⟩
  apply Eventually.frequently
  filter_upwards [ok,((t j).const_mul (R j^10)).eventually_lt (t 1) hj,
    ends L 0,ends L j,Shear.Probe.positive L (twin L) j] with n u v a b nn
  rw [mul_left_comm] at v
  have e := lt_of_mul_lt_mul_left v (div_pos (live _ one_pos) u).le
  rw [← at_scale] at nn
  have k := (mul_le_mul_of_nonneg_right (multiplier_le r j) nn).trans e.le
  have z : 0 ≤ multiplier r j := by unfold multiplier R; positivity
  rw [one_mul]
  linarith only [k,mul_le_mul_of_nonneg_left b.2 z,a.1]

#print axioms sufficient
#print axioms necessary
end Averages
end ObliqueWilson.Time.Staple.Radius
