import RadiusCooling
import FaceEdge

/-! Sharp lower edge for the auxiliary measured energy law from
the dyadic estimates. The first moment at time one controls the deficit. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)

variable (g : Tables p L (Circle.localBlock L)) (ok : Shear.Probe.LocalTime.Aligned L)
    (live : 0 < (p.u 1).V) {q : ℝ} (pos : 0 < q) (lt : q < 1) (w : Tests L q)
include g ok live pos lt w

theorem edge : FaceEdge.Edge p (-Real.log q) := by
  let c := -Real.log q
  let a := ∫ z, FaceEdge.deficit p c z ∂p.law.μ
  have nn : 0 ≤ᵐ[p.law.μ] FaceEdge.deficit p c := ae_of_all _ fun _ => le_max_right _ _
  have zero : a = 0 := by
    apply le_antisymm _ (integral_nonneg_of_ae nn)
    by_contra! ap
    have u : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
    obtain ⟨j,hj,ht⟩ := ((u.eventually (eventually_gt_atTop (1 + (p.u 1).V/a))).and
      (u.eventually (eventually_gt_atTop 1))).exists
    have e : (((2:ℕ)^j - 1:ℕ):ℝ) = R j - 1 := by
      rw [Nat.cast_sub (Nat.one_le_pow _ _ (by decide))]
      simp [R]
    have b : Real.exp ((R j-1)*c) * q^(2^j-1 : ℕ) = 1 := by
      rw [← Real.exp_log pos,← Real.exp_nat_mul,← Real.exp_add,e]
      unfold c
      rw [show (R j-1)* -Real.log q + (R j-1)*Real.log q = 0 by ring,Real.exp_zero]
    have l : (R j-1)*a ≤ (p.u 1).V := by
      refine (FaceEdge.restrict p (c:=c) ht).trans ?_
      have t := mul_le_mul_of_nonneg_left (Radius.decay p L g ok live pos lt w j)
        (Real.exp_pos ((R j-1)*c)).le
      rw [← mul_assoc,b,one_mul] at t
      exact t
    exact (not_lt.mpr l) ((div_lt_iff₀ ap).mp (by linarith only [hj]))
  have eq := (integral_eq_zero_iff_of_nonneg_ae nn (FaceEdge.finite p c)).mp zero
  filter_upwards [eq] with z hz
  change max _ 0 = (0:ℝ) at hz
  have h := le_trans (le_max_left _ _) hz.le
  exact le_of_mul_le_mul_right (sub_nonpos.mp h) (Real.exp_pos _)

#print axioms edge
end ObliqueWilson.Time.Staple.Radius
