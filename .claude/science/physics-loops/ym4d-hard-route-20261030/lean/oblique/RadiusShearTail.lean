import RadiusShearDominate

/-! A uniform exponential moment and tail for the off-diagonal clover used in the reflection-odd channel. -/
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

open Tangent
variable (bp : 0 ≤ β) (side : β/2 ≤ 2^N) (per : N = 2*B)
include bp side per

theorem contraction_exp {i : Fin 4} (a : 2 ≠ i) (b : 0 ≠ i) (s t u v : Bool) :
    ExpBound (N:=N) β (fun U => β/64 *
      contraction (plaquette U 2 i s t) (plaquette U 0 i u v)) := by
  have p := plaquette_cont (N:=N) 2 i s t
  have q := plaquette_cont (N:=N) 0 i u v
  have h := (square_bound β bp side per a s t).mid (square_bound β bp side per b u v)
  refine h.dom (continuous_const.mul
    ((ct.comp (p.inv.mul q)).sub ((ct.comp p).mul (ct.comp q)))) ?_
  intro U
  rw [abs_mul,abs_of_nonneg (by positivity : 0 ≤ β/64)]
  have w := dot_defect (plaquette U 2 i s t) (plaquette U 0 i u v)
  linarith only [mul_le_mul_of_nonneg_left w bp]

theorem term_exp {i : Fin 4} (a : 2 ≠ i) (b : 0 ≠ i) :
    ExpBound (N:=N) β (fun U => β/64 * term U i) := by
  unfold term
  apply signed_alt
  intro s t
  apply signed_alt
  exact contraction_exp β bp side per a b s t

theorem shear_exp : ExpBound (N:=N) β (fun U => β/128 * clover N U) := by
  have a := (term_exp β bp side per (i:=1) (by decide) (by decide)).mid
    (term_exp β bp side per (i:=3) (by decide) (by decide))
  refine Eq.mp (congrArg (ExpBound β) ?_) a
  funext U
  simp only [clover,ContinuousMap.coe_mk]
  ring

theorem shear_tail (r : ℝ) :
    (law G N β).real {U | 128*(3500+r) ≤ β * |clover N U|} ≤ Real.exp (-r) := by
  have a := (shear_exp β bp side per).tail (3500+r)
  have h (U : Field G N) : 3500+r ≤ |β/128 * clover N U| ↔
      128*(3500+r) ≤ β * |clover N U| := by
    rw [abs_mul,abs_of_nonneg (by positivity : 0 ≤ β/128)]
    constructor <;> intro e <;> linarith only [e]
  simpa only [h,show 3500-(3500+r) = -r by ring] using a

#print axioms contraction_exp
#print axioms term_exp
#print axioms shear_exp
#print axioms shear_tail
end Board
end ObliqueWilson.Time.Staple.Radius
