import RadiusWeight

/-! A squared response estimate that incorporates the exact
marginal likelihood ratio. The coefficient does not depend on
the angle, the number of sites, or the order of dependencies. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

namespace Schedule

variable {j : ℕ} (s : Schedule N j) (v : Obs G N)

def weighted := ∑ p ∈ s.D, charge β p (s.move p) (s.A p) v

theorem exposure (hn : 2 ≤ N) : s.weighted β v ≤ 4 * Sweep.innovation β j v := by
  let h := fun p => damped β p (s.move p) (s.A p) v
  have b (p) (_ : p ∈ s.D) : (s.A p).reads (h p) := Spatial.reads β p _ _ _
  let w := s.make h
  have g : w.gain β v = s.weighted β v :=
    sum_congr rfl fun p _ => benefit β p (s.move p) (s.A p) v
  have t : w.cost β ≤ 4*s.weighted β v := by
    unfold w weighted
    rw [s.diagonal_sum β h b,mul_sum]
    exact sum_le_sum fun p _ => debit β p (s.move p) (s.A p) v
  have z : 0 ≤ Sweep.innovation β j v := sub_nonneg.mpr (Strip.ceiling _ _ _)
  rcases le_or_gt (s.weighted β v) 0 with k|k
  · exact k.trans (by positivity)
  have m := (w.detects β hn s.plane v).trans (mul_le_mul_of_nonneg_right t z)
  rw [g,sq] at m
  exact le_of_mul_le_mul_left (by linarith only [m]) k

def energy := ∑ p ∈ s.D, Q β (responseAt β p (s.move p) (s.A p) v)

end Schedule

#print axioms Schedule.exposure
end Spatial
end ObliqueWilson.Time.Staple.Radius
