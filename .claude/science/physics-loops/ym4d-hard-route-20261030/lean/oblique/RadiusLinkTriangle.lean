import RadiusGaugeChain

/-! Compare plaquette and link defects using the SU(2) embedding in the unit sphere. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

theorem chord (x y : SU) :
    ∑ i, (coord x i - coord y i)^2 = 2 * defect (x⁻¹*y) := by
  change _ = 2 * (1 - TraceApprox.inner x y)
  rw [TraceApprox.dot]
  simp only [sub_sq,sum_sub_distrib,sum_add_distrib,Response.norm,mul_assoc,← mul_sum]
  ring

theorem defect_inv (x : G.Carrier) : defect x⁻¹ = defect x :=
  congrArg (1 - ·) (Spatial.Spin.trace_inv x)

theorem defect_two (x y : G.Carrier) : defect (x*y) ≤ 2 * (defect x + defect y) := by
  have a := chord x⁻¹ y
  have b := chord x⁻¹ 1
  have c := chord 1 y
  change _ = 2 * defect ((x⁻¹)⁻¹*y) at a
  change _ = 2 * defect ((x⁻¹)⁻¹*1) at b
  change _ = 2 * defect (1⁻¹*y) at c
  rw [inv_inv] at a
  rw [inv_inv,mul_one] at b
  rw [inv_one,one_mul] at c
  have d (i : Fin 4) : (coord x⁻¹ i - coord y i)^2 ≤
      2 * ((coord x⁻¹ i - coord 1 i)^2 + (coord 1 i - coord y i)^2) := by
    linarith only [sq_nonneg (coord x⁻¹ i - 2 * coord 1 i + coord y i)]
  have h := sum_le_sum (s:=univ) (fun i _ => d i)
  rw [← mul_sum,sum_add_distrib,a,b,c] at h
  linarith only [h]

theorem defect_four (a b c d : G.Carrier) :
    defect (a*b*c⁻¹*d⁻¹) ≤ 4 * (defect a + defect b + defect c + defect d) := by
  rw [mul_assoc (a*b)]
  have h := defect_two c⁻¹ d⁻¹
  rw [defect_inv c,defect_inv d] at h
  linarith only [defect_two (a*b) (c⁻¹*d⁻¹),defect_two a b,h]

#print axioms chord
#print axioms defect_inv
#print axioms defect_two
#print axioms defect_four
end Line
end ObliqueWilson.Time.Staple.Radius
