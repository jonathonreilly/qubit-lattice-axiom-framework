import ArmEquivalence

/-! Compare against a translated nearer pair of walls. All
corrections except the ones indexed on that pair drop out.
No locality of their coefficients is used. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable (D : Region N) (z : Site N)

def hit (x : Site N) : Prop := D.has (x-z)

open scoped Classical in
def onCut (v : Site N → Obs G N) : Obs G N :=
  ∑ x, if hit D z x then v x else 0

omit [NeZero N] in
theorem outside {x : Site N} (miss : ¬ hit D z x)
    {g : Obs G N} (r : D.reads g) (tz : Fold.mirror z = z) :
    (keep D {x}).reads (tr z g) := by
  intro U V
  apply Band.same_kept D.d r (U:=Fold.move z ((keep D {x}).join U V)) (V:=Fold.move z U)
  intro y hy
  have k : D.has y := hy
  have a : z+y ≠ x := by
    rintro rfl
    apply miss
    rw [hit,add_sub_cancel_left]
    exact k
  have b : Fold.mirror (z+y) ≠ x := by
    rintro rfl
    apply miss
    have e : Fold.mirror (z+y) = z + Fold.mirror y := by
      change Fold.mirror z + Fold.mirror y = _
      rw [tz]
    rw [hit,e,add_sub_cancel_left,Region.has,D.d.stable]
    exact k
  exact if_pos ((kept_at D {x} (z+y)).mpr (Or.inr (by simpa only [mem_singleton] using And.intro a b)))

theorem cut_pair {g : Obs G N} (r : D.reads g) (tz : Fold.mirror z = z)
    {v : Site N → Obs G N} (c : Centered β D v) :
    bil β (tr z g) (∑ x, v x) = bil β (tr z g) (onCut D z v) := by
  classical
  rw [onCut,map_sum,map_sum]
  apply sum_congr rfl
  intro x _
  split_ifs with h
  · rfl
  have a : bil β (tr z g) (v x) =
      bil β (tr z g) ((keep D {x}).given ct β (v x)) :=
    pair_project ct β _ _ (outside D z h r tz) _
  rw [a,c x]

theorem required {H g : Obs G N} (r : D.reads g) (tz : Fold.mirror z = z)
    (a : bil β (tr z g) H = Q β (tr z g)) {v : Site N → Obs G N} (c : Centered β D v)
    (b : Q β (H - ∑ x, v x) ≤ 3/4 * Q β (tr z g)) :
    Q β (tr z g) ≤ 64 * Q β (onCut D z v) := by
  have m := nonneg β (H - (∑ x, v x) - tr z g)
  rw [dual_difference β _ (tr z g),map_sub,a,cut_pair β D z r tz c] at m
  let X := tr z g
  let Y := onCut D z v
  have w : Q β X ≤ 8 * bil β X Y := by linarith only [m,b]
  have t := nonneg β (X - (8:ℝ) • Y)
  rw [dual_difference β X,scaleQ,Columns.sym β _ X,map_smul,smul_eq_mul] at t
  change Q β X ≤ 64 * Q β Y
  linarith only [w,t]

#print axioms outside
#print axioms cut_pair
#print axioms required
end Arm
end ObliqueWilson.Time.Shear.Ward
