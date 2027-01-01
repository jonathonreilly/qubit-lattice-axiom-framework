import ArmCoercivity
import ArmExponential

/-! The product of opposite conditional Haar partition functions
has a pointwise lower bound, uniform in the retained values. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Raw
open ObliqueWilson.Local
variable (D : Region N)

variable (U : Field G N)

theorem local_int (b : ℝ) :
    Integrable (fun V => weight b (D.join U V)) (base G N) := by
  have c : Continuous (D.join (G:=G) U) :=
    (sew_cont D.d D.k).comp (continuous_const.prodMk continuous_id)
  exact ((weight_cont ct b).comp c).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)

theorem upper :
    (∫ V, (β * action G (D.join U V) + Real.log (D.density ct β U))^2 ∂base G N)
      ≤ 4 * (D.density ct β U * D.density ct (-β) U - 1) := by
  let a := D.density ct β U
  have ap : 0 < a := D.pos ct β U
  have l : Continuous (fun V => (β * action G (D.join U V) + Real.log a)^2) := by
    have c : Continuous (fun V => action G (D.join U V)) := by
      have h := (stitched D U).continuous
      simpa only [stitched,ContinuousMap.coe_mk,full_value] using h
    exact ((continuous_const.mul c).add continuous_const).pow 2
  refine (integral_mono (l.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    ((((local_int D U (-β)).const_mul a).add ((local_int D U β).div_const a)).sub
      (integrable_const 2) |>.const_mul 4) (log_bound β D U)).trans_eq ?_
  have c := (local_int D U (-β)).const_mul a
  have b := (local_int D U β).div_const a
  simp only [Pi.sub_apply]
  rw [integral_const_mul,integral_sub (c.add b) (integrable_const 2)]
  simp only [Pi.add_apply]
  rw [integral_add c b,
    integral_const_mul,integral_div,integral_const,probReal_univ,one_smul]
  change 4 * (a * D.density ct (-β) U + a/a - 2) = 4 * (a * D.density ct (-β) U - 1)
  rw [div_self ap.ne']
  ring

theorem product (hn : 2 ≤ N) {S : Finset (Face N)} (off : Free D S) :
    1 + (S.card:ℝ) * β^2 / 76800 ≤ D.density ct β U * D.density ct (-β) U := by
  linarith only [variance β D hn off U (Real.log (D.density ct β U)),upper β D U]

#print axioms upper
#print axioms product
end Raw
end Arm
end ObliqueWilson.Time.Shear.Ward
