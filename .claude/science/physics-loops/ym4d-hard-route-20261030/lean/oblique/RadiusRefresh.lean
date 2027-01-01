import RadiusIntervals

/-! A quantitative lower bound on the conditional variance lost
when resampling one entire plane of outgoing links, with a pin.
The cost here still depends exponentially on the plane volume. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Sweep
variable {a b s i j : ℕ}

theorem center (ne : a ≠ j) (h : (wallsAt N a j).reads f)
    (zero : baseAt β a f = 0) :
    fraction β N * Q β f ≤ innovation β j f := by
  let A := planes N (insert j {a})
  let H := planes N {a}
  let R := rest N j
  let g := R.given ct β f
  let v := A.given ct β g
  have k : R.reads g := project_kept _ _ ct β f
  have l : A.reads v := project_kept _ _ ct β g
  have c : A.reads f := by
    have e : A = wallsAt N a j := by unfold A wallsAt; congr 1; ext; simp [or_comm]
    rwa [e]
  have ha : H.sub R := by
    intro x m
    rw [Strip.off]
    exact ne ∘ ((mem_singleton.mp ((Strip.has _ _).mp m)).symm.trans ·)
  have z : H.given ct β g = 0 := (H.given_tower R ct β ha _).trans zero
  have b := Strip.noise β j (g-v)
  rw [discard {a} j (by simpa using Ne.symm ne) g v k l,
    show Q β (g-v) = Q β g - Q β v from
      difference β _ _ (project_test _ _ ct β g _ l).symm] at b
  have u := Strip.optimal β H g _ (H.reads_avg v)
  rw [z,show Q β (0 : Obs G N) = 0 from map_zero _,sub_zero] at u
  have m : Q β v ≤ (1-fraction β N)*Q β g := by
    linarith only [b,mul_le_mul_of_nonneg_left u
      (show 0 ≤ fraction β N from (Real.exp_pos _).le)]
  have w : bil β f v = Q β g := by
    apply Eq.trans (show bil β f v = bil β f g from project_test _ _ ct β g _ c)
    rw [Columns.sym]
    exact (project_test _ _ ct β f _ k).symm
  have d : (bil β f v)^2 ≤ Q β f * Q β v := Orbit.cs β _ _
  rw [w] at d
  have t : Q β g ≤ (1-fraction β N)*Q β f := by
    rcases (Columns.nonneg β g).eq_or_lt with e|p
    · rw [← e]
      exact mul_nonneg (strict β N).1 (Columns.nonneg β _)
    apply le_of_mul_le_mul_right _ p
    linarith only [d,mul_le_mul_of_nonneg_left m (Columns.nonneg β f)]
  change _ ≤ Q β f - Q β g
  linarith only [t]

#print axioms center
end Sweep
end ObliqueWilson.Time.Staple.Radius
