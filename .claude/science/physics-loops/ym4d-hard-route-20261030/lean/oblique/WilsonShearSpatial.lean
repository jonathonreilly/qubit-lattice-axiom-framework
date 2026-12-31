import WilsonShearRestriction

/-! The reflection test works on an arbitrary spatial sum with
signed coefficients. Its right side has finite covariance range. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Ward
open Information Information.Junction Overlap.Two
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ} (per : N = 2*B) (d : Step) (j : Fin 3) (i : Fin 4)

def spatial (c : Site N → ℝ) := ∀ x, c x ≠ 0 → x 2 = 0

theorem apply_sum (c : Site N → ℝ) (f : Obs G N) (U : Field G N) :
    expand c f U = ∑ x, c x * f (Fold.move x U) := by
  rw [Columns.expand,ContinuousMap.sum_apply]
  rfl

omit [NeZero N] in
theorem rev_move (z : Site N) (U : Field G N) :
    Fold.move z (R U) = R (Fold.move (rev 0 z) U) := by
  funext y a
  have e : rev 0 (z+y) = rev 0 z + rev 0 y := by
    funext k
    by_cases h : k = 2 <;> simp [rev,h,add_comm]
  simp only [Fold.move,Time.reflect,invert,perm,e]
  by_cases h : a = 2 <;> simp [h,add_sub_assoc]

theorem compare (per : N = 2*B) {c : Site N → ℝ} (hc : spatial c)
    (Z P : Obs G N) (a : Wall.reads B (fun U => Z U + P U))
    (e : ∀ U, Z (R U) + P (R U) = Z U - P U) :
    Q β (expand c P) ≤ Q β (expand c Z) := by
  let X := expand c Z
  let Y := expand c P
  have upper : Wall.reads B (fun U => X U + Y U) := by
    intro U V h
    simp only [X,Y,apply_sum,← sum_add_distrib,← mul_add]
    apply sum_congr rfl
    intro x _
    by_cases z : c x = 0
    · simp [z]
    apply congrArg (c x * ·)
    apply a
    intro y k hy
    exact h (x+y) k (by simpa [Wall.upper,hc x z] using hy)
  have equal (U) : X (R U) + Y (R U) = X U - Y U := by
    simp only [X,Y,apply_sum,← sum_add_distrib,← sum_sub_distrib,← mul_add,← mul_sub]
    apply sum_congr rfl
    intro x _
    by_cases z : c x = 0
    · simp [z]
    have r : rev 0 x = x := Time.fixed 0 (by rw [hc x z])
    rw [rev_move,r,e]
  have p := Wall.positive β per upper (X.continuous.add Y.continuous)
  have k (U) : (X U + Y U) * (X (R U) + Y (R U)) = X U * X U - Y U * Y U := by
    rw [equal]; ring
  simp only [k] at p
  rw [integral_sub (mul_int _ X X) (mul_int _ Y Y)] at p
  exact sub_nonneg.mp p

theorem forward (per : N = 2*B) (b : i = 1 ∨ i = 3) (bp : 0 ≤ β)
    {c : Site N → ℝ} (hc : spatial c) :
    Q β (expand c (signal β j i N)) ≤ 37324872 * norm2 c := by
  have a : i ≠ 2 := by rcases b with rfl|rfl <;> decide
  exact (compare β per hc _ _ (upper_reads β per j i a)
    (upper_rev β per j i a)).trans (bulk β j i per b bp c)

#print axioms compare
#print axioms forward
end Ward
end ObliqueWilson.Time.Shear
