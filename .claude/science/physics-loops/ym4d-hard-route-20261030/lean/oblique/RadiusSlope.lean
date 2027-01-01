import RadiusSquare

/-! A bounded orbit with a one-sided second difference bound.
Continuing for the ceiling of the first increment gives a
pointwise estimate even on rare configurations. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

variable (a : ℕ → ℝ) (curv : ∀ k, 2*a (k+1) ≤ a k + a (k+2) + 1)
include curv

theorem slope (k : ℕ) :
    a 1 - a 0 - k ≤ a (k+1) - a k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.cast_succ]
    linarith only [ih,curv k]

theorem chord (k : ℕ) :
    k*(a 1 - a 0) - (k:ℝ)*(k-1:ℝ)/2 ≤ a k - a 0 := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.cast_succ]
    linarith only [ih,slope a curv k]

theorem bound {K : ℝ} (cap : ∀ k, a k - a 0 ≤ K) :
    a 1 - a 0 ≤ Real.sqrt (2*K) := by
  rcases le_or_gt (a 1 - a 0) 0 with m|m
  · exact m.trans (Real.sqrt_nonneg _)
  let x := a 1 - a 0
  let k := ⌈x⌉₊
  have h : x ≤ k := Nat.le_ceil x
  have u : (k:ℝ) < x+1 := Nat.ceil_lt_add_one m.le
  have v : (k:ℝ)*x - (k:ℝ)*(k-1:ℝ)/2 ≤ K := (chord a curv k).trans (cap k)
  apply Real.le_sqrt_of_sq_le
  change x^2 ≤ 2*K
  linarith only [v,mul_le_mul_of_nonneg_left (show (k:ℝ)-1 ≤ x by linarith only [u])
    (Nat.cast_nonneg k),mul_le_mul_of_nonneg_right h (show 0 ≤ x from m.le)]

#print axioms slope
#print axioms chord
#print axioms bound
end Spatial
end ObliqueWilson.Time.Staple.Radius
