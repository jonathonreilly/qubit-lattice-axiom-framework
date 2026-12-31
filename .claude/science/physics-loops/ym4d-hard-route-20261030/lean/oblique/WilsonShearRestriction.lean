import WilsonShearRange

/-! Add the corrected score to the shear contribution. This
sum reads only the upper arm, even when the link is weighted. -/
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

variable (a : i ≠ 2)
include a

omit [NeZero N] in
theorem mag_fixed (U : Field G N) : mag j i N (R U) = mag j i N U := by
  change Wall.component j 0 i (R U) = Wall.component j 0 i U
  simp [Wall.component,Wall.impulse,Wall.at_origin,turn,a]

omit [NeZero N] in
theorem slope_fixed (U : Field G N) : slope j i N (R U) = slope j i N U := by
  have e (s) : act unit j i s (R U) = R (act unit j i s U) :=
    Wall.commute a _ _
  exact congrArg₂ (fun u v : ℝ => (u-v)/2)
    ((congrArg (mag j i N) (e true)).trans (mag_fixed j i a _))
    ((congrArg (mag j i N) (e false)).trans (mag_fixed j i a _))

omit [NeZero N] in
theorem at_wall (x : Site N) (h : x ∈ sites i N) : x 2 = 0 := by
  simp only [sites,mem_insert,mem_singleton] at h
  rcases h with h|h|h|h|h|h|h|h|h|h|h <;> rw [h] <;> simp [offset,Ne.symm a]

include per
theorem upper_eq (U : Field G N) :
    corrected β j i N U + signal β j i N U =
      2 * Wall.arm β unit j B i U * mag j i N U + slope j i N U := by
  have r := score_split β unit j i a per U
  have s := Wall.signed β unit j a per U
  simp only [show unit.y = 1 from rfl,one_mul,mul_one] at r s
  change score β j i U * mag j i N U + slope j i N U +
    β * Wall.impulse j 2 i true U * mag j i N U = _
  rw [← r,← s]
  ring

theorem upper_rev (U : Field G N) :
    corrected β j i N (R U) + signal β j i N (R U) =
      corrected β j i N U - signal β j i N U := by
  rw [upper_eq β per j i a,mag_fixed j i a,slope_fixed j i a]
  have r := score_split β unit j i a per U
  have s := Wall.signed β unit j a per U
  simp only [show unit.y = 1 from rfl,one_mul,mul_one] at r s
  change _ = score β j i U * mag j i N U + slope j i N U -
    β * Wall.impulse j 2 i true U * mag j i N U
  rw [← r,← s]
  ring

theorem upper_reads :
    Wall.reads B (fun U => corrected β j i N U + signal β j i N U) := by
  intro U V e
  have p : 0 < B := by have := NeZero.pos N; omega
  have m (x) (h : x ∈ sites i N) : U x = V x := by
    funext k
    exact e x k (Or.inl (by rw [at_wall i a x h,ZMod.val_zero]; exact p))
  have s (t) : mag j i N (act unit j i t U) = mag j i N (act unit j i t V) := by
    apply mag_local
    intro x h
    funext k
    simp only [act,changeLinks,m x h]
  have r : slope j i N U = slope j i N V :=
    congrArg₂ (fun u v : ℝ => (u-v)/2) (s true) (s false)
  dsimp only
  rw [upper_eq β per j i a,upper_eq β per j i a,mag_local j i m,r,
    Wall.arm_reads β unit j (i:=i) per U V e]

#print axioms upper_rev
#print axioms upper_reads
end Ward
end ObliqueWilson.Time.Shear
