import RadiusPinProject

/-! Conditional density at a single site. The Wilson weight cancels to leave only the local action difference. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

omit [NeZero N] in
theorem join_put (U V : Field G N) : (retained N).join U V = Local.put 0 U V := by
  funext x
  by_cases h : x = 0
  · have k := mt (retained_at x).mp (not_not.mpr h)
    exact (if_neg k).trans (if_pos h).symm
  have k := (retained_at x).mpr h
  exact (if_pos k).trans (if_neg h).symm

def price (U V : Field G N) := Real.exp (β * Local.delta 0 U V)

theorem conditional (F : Obs G N) (U : Field G N) :
    (retained N).given ct β F U =
      (∫ V, price β U V * F (Local.put 0 U V) ∂base G N) /
        ∫ V, price β U V ∂base G N := by
  have e (V : Field G N) :
      weight β ((retained N).join U V) = weight β U * price β U V := by
    rw [join_put,weight,weight,price,Local.delta,← Real.exp_add]
    congr 1
    ring
  change (∫ V, weight β ((retained N).join U V) * F ((retained N).join U V) ∂base G N) /
    (∫ V, weight β ((retained N).join U V) ∂base G N) = _
  simp_rw [e,mul_assoc,join_put]
  rw [integral_const_mul,integral_const_mul,mul_div_mul_left _ _ (show weight β U ≠ 0 from (Real.exp_pos _).ne')]

theorem local_omit (y : Site N) (far : y ∉ Local.nbr 0) (h : blind y f) :
    blind y ((retained N).given ct β f) := by
  intro U W eq
  have e (V : Field G N) : price β U V = price β W V := by
    rw [price,price,Local.delta_local 0 y far U W V eq]
  have a (V : Field G N) : f (Local.put 0 U V) = f (Local.put 0 W V) := by
    apply h
    intro z hz
    simp only [Local.put,eq z hz]
  rw [conditional,conditional]
  simp only [e,a]

#print axioms join_put
#print axioms conditional
#print axioms local_omit
end Pin
end ObliqueWilson.Time.Staple.Radius
