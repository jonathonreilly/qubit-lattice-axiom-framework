import WilsonResponseResidual
import WilsonTimeGrid

/-! Exact contact subtraction at every displacement used by the annular test. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave
open Time.Angular

variable (L : Window) (c : Cutoff) (k : ℕ)

theorem grid_large (ok : room c k) : 2 ≤ periodN c := by
  rw [Time.Dyadic.period_eq]
  have := Time.Dyadic.fit c ok
  omega

theorem grid_far (ok : room c k) {z : Grid} (hz : z ∈ Time.Angular.box (shell c k))
    (nz : smear L (loc (shell c k) z) ≠ 0) :
    4 < (Fold.box (periodN c)).r (Time.Angular.site (periodN c) z) := by
  have t := separated L c k ok hz nz
  have b : 16 ≤ shell c 0 := by
    have a : 0 < c.L^c.K := pow_pos (NeZero.pos _) _
    unfold shell index
    norm_num
    omega
  have h := b.trans ((growing c).monotone (Nat.zero_le k))
  change 4 < extent _
  omega

set_option maxHeartbeats 600000 in
theorem contact_free (ok : room c k) :
    Time.Angular.bare G L c k =
      (∑ z ∈ Time.Angular.box (shell c k),
        smear L (loc (shell c k) z) *
          residual c.beta 0 (Time.Angular.site (periodN c) z)) / (shell c k : ℝ)^4 := by
  unfold Time.Angular.bare
  dsimp only
  apply congrArg (· / (shell c k : ℝ)^4)
  apply sum_congr rfl
  intro z hz
  by_cases e : smear L (loc (shell c k) z) = 0
  · rw [e,zero_mul,zero_mul]
  have hf := grid_far L c k ok (z := z) hz e
  let D := Fold.box (periodN c)
  have h : D.r 0 + 4 < D.r (Time.Angular.site (periodN c) z) := by
    rw [D.origin,zero_add]
    exact hf
  rw [Response.same c.beta (grid_large c k ok) D 0 _ h,sub_zero]

theorem strictly_smaller (ok : room c k)
    {z : Grid} (hz : z ∈ Time.Angular.box (shell c k))
    (nz : smear L (loc (shell c k) z) ≠ 0) :
    |pair G c.beta (Time.Angular.site (periodN c) z)| + loss c.beta ≤
      pair G c.beta (0 : Site (periodN c)) :=
  strict_bound c.beta (grid_large c k ok) (Fold.box _) _ (grid_far L c k ok hz nz)

#print axioms grid_far
#print axioms contact_free
#print axioms strictly_smaller
end ObliqueWilson.Response
