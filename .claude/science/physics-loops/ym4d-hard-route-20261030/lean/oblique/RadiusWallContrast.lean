import RadiusWallCurrent

/-! An extreme signed trace sum forces all eight magnetic plaquettes close to the center. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

omit [NeZero N]
variable (U : Field G N) (i : Fin 4) (s t : Bool)

theorem trace_le : |traceAt i s t U| ≤ 1 := Line.scalar_bound _

theorem split_le : |splitAt i s U| ≤ 2 :=
  ((abs_sub _ _).trans (add_le_add (trace_le U i s false) (trace_le U i s true))).trans_eq (by norm_num)

theorem contrast_le : |contrast U| ≤ 8 := by
  unfold contrast
  refine ((abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans
    (add_le_add (split_le U 1 true) (split_le U 1 false))) ((abs_add_le _ _).trans
    (add_le_add (split_le U 3 true) (split_le U 3 false))))).trans_eq (by norm_num)

theorem split_near (b : i = 1 ∨ i = 3) :
    |contrast U| ≤ 6 + |splitAt i s U| := by
  have k := (abs_add_le (splitAt 1 true U + splitAt 1 false U)
    (splitAt 3 true U + splitAt 3 false U)).trans
      (add_le_add (abs_add_le _ _) (abs_add_le _ _))
  unfold contrast
  rcases b with rfl|rfl <;> cases s <;>
    linarith only [k,split_le U 1 true,split_le U 1 false,split_le U 3 true,split_le U 3 false]

def defect (U : Field G N) := Real.sqrt (2*(8-|contrast U|))

theorem defect_sq : defect U ^ 2 = 2*(8-|contrast U|) :=
  Real.sq_sqrt (mul_nonneg (by norm_num) (sub_nonneg.mpr (contrast_le U)))

theorem small_im (b : i = 1 ∨ i = 3) (j : Fin 3) :
    |coord (plaquette U i 0 s t) j.succ| ≤ defect U := by
  have a : |contrast U| ≤ 7 + |traceAt i s t U| := by
    have k := split_near U i s b
    have r : |splitAt i s U| ≤ |traceAt i s false U| + |traceAt i s true U| :=
      abs_sub _ _
    cases t <;> linarith only [k,r,trace_le U i s true,trace_le U i s false]
  let w : SU := plaquette U i 0 s t
  have l : (coord w j.succ)^2 ≤ 1 - traceAt i s t U ^ 2 := by
    rw [show traceAt i s t U = τ w from rfl,← Line.tangent_norm]
    exact single_le_sum (fun k _ => sq_nonneg (coord w k.succ)) (mem_univ j)
  apply le_of_sq_le_sq _ (show 0 ≤ defect U from Real.sqrt_nonneg _)
  rw [sq_abs,defect_sq]
  apply l.trans
  have r := sq_nonneg (1-|traceAt i s t U|)
  rw [sub_sq,sq_abs] at r
  linarith only [a,r]

#print axioms contrast_le
#print axioms split_near
#print axioms defect_sq
#print axioms small_im
end Surface
end ObliqueWilson.Time.Staple.Radius
