import WilsonShearClover
import WilsonShearRows

/-! Both active axes give an odd slab. Translates tangent to a
reflecting plane preserve its support condition and its sign. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

open Tangent

theorem exchange (F : Bool → Bool → Bool → Bool → ℝ) :
    (alt fun s t => alt (F s t)) = (alt fun u v => alt fun s t => F s t u v) := by
  unfold alt
  ring

omit [NeZero N] in
theorem other : rotate 0 (clover N) = clover N := by
  ext U
  have e (b : Fin 4) (h : swap 0 b = b) : term (field 0 U) b = term U b := by
    have k (a b : Overlap.Two.SU) : contraction a b = contraction b a := by
      rw [three,three]
      exact sum_congr rfl fun _ _ => mul_comm _ _
    simp only [term,swap_square,swap_two,swap_self,h]
    rw [exchange]
    refine congrArg alt ?_
    funext u v
    refine congrArg alt ?_
    funext s t
    exact k _ _
  exact congrArg₂ (· + ·) (e 1 (by decide)) (e 3 (by decide))

omit [NeZero N] in
theorem self (f : Obs G N) : rotate 2 f = f := by
  have e (U : Field G N) : field 2 U = U := by
    funext x i
    have a : Columns.site 2 x = x := by funext k; simp [Columns.site,swap]
    simp [field,a,swap]
  ext U
  exact congrArg f (e U)

omit [NeZero N] in
theorem tangent {f : Obs G N} (h : f ∈ oddSlab) {x : Site N} (p : x 2 = 0) :
    tr x f ∈ oddSlab := by
  constructor
  · intro U V e
    apply h.1 (Fold.move x U)
    intro y hy
    exact e (x+y) (by simpa [p] using hy)
  intro r
  have a : theta r (tr x f) = tr x (theta r f) := by
    ext U
    change f (Fold.move x (Time.reflect r U)) = f (Time.reflect r (Fold.move x U))
    apply congrArg f
    funext y i
    have t : rev r (x+y) = x+rev r y := by
      funext k
      by_cases z : k = 2 <;> simp [rev,p,z]
    simp only [Fold.move,Time.reflect,invert,perm,t]
    by_cases z : i = 2 <;> simp [z,add_sub_assoc]
  rw [a,h.2,map_neg,Columns.slide,← tr_add,← tr_add,add_comm x]

omit [NeZero N] in
theorem along_axis {j : Fin 4} {f : Obs G N} (h : rotate j f ∈ oddSlab)
    {x : Site N} (p : x j = 0) : rotate j (tr x f) ∈ oddSlab := by
  rw [rotate_tr]
  exact tangent h (by simp [Columns.site,p])

omit [NeZero N] in
theorem active {j : Fin 4} (h : j = 0 ∨ j = 2) : rotate j (clover N) ∈ oddSlab := by
  rcases h with rfl|rfl
  · rw [other]; exact odd
  rw [self]; exact odd

theorem axis_sum {B : ℕ} (per : N = 2*B) {j : Fin 4} (h : j = 0 ∨ j = 2) :
    (∑ d ∈ range B, |cross β j (clover N) (clover N) (2*d)|) +
      chi β B j (clover N) ≤ 16 * Q β (clover N) :=
  summed β per (active h)

#print axioms other
#print axioms along_axis
#print axioms axis_sum
end ObliqueWilson.Time.Shear
