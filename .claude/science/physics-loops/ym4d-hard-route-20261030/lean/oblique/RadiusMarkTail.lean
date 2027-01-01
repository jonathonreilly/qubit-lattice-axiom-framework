import RadiusFaceTail

/-! The absolute energy contrast mark scaled by β/128 admits the same exponential moment and tail estimates as a single scaled face. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

variable (bp : 0 ≤ β) (side : β/2 ≤ 2^N) (per : N = 2*B)
include bp side per

theorem bound_face (p : Face N) :
    ExpBound β (fun U => β/32 * energy G U p) := by
  refine ⟨continuous_const.mul (face_cont G ct _),?_⟩
  have h (U : Field G N) : |β/32 * energy G U p| = β/32 * energy G U p :=
    abs_of_nonneg (mul_nonneg (by positivity) (Line.pos_face U p))
  simp_rw [h]
  exact face_exp β bp side per p

theorem bound_corner (x : Site N) (i j : Fin 4) (h : i < j) :
    ExpBound β (fun U => β/32 * atCorner G x i j h U) := by
  let k (y : Site N) := bound_face β bp side per (plaque h y)
  have a := ((k x).mid (k (x-Pi.single i 1))).mid
    ((k (x-Pi.single j 1)).mid (k (x-Pi.single i 1-Pi.single j 1)))
  refine Eq.mp (congrArg (ExpBound β) ?_) a
  funext U
  unfold atCorner plaque
  ring

theorem bound_mark (x : Site N) :
    ExpBound β (fun U => β/128 * mark G x U) := by
  have a := bound_corner β bp side per x
  have b := ((a 0 2 (by decide)).mid (a 0 3 (by decide))).mid
    ((a 1 2 (by decide)).mid (a 1 3 (by decide))).neg
  refine Eq.mp (congrArg (ExpBound β) ?_) b
  funext U
  simp only [mark,sides,Bool.false_eq_true,↓reduceIte]
  ring

theorem mark_tail (x : Site N) (r : ℝ) :
    (law G N β).real {U | 128*(3500+r) ≤ β * |mark G x U|} ≤ Real.exp (-r) := by
  have a := (bound_mark β bp side per x).tail (3500+r)
  have h (U : Field G N) : 3500+r ≤ |β/128 * mark G x U| ↔
      128*(3500+r) ≤ β * |mark G x U| := by
    rw [abs_mul,abs_of_nonneg (by positivity : 0 ≤ β/128)]
    constructor <;> intro e <;> linarith only [e]
  simpa only [h,show 3500-(3500+r) = -r by ring] using a

#print axioms bound_face
#print axioms bound_corner
#print axioms bound_mark
#print axioms mark_tail
end Board
end ObliqueWilson.Time.Staple.Radius
