import WilsonShearSupport

/-! The negatives of the ordinary pairs form a Gram matrix.
Both odd and even separations occur as sums of the heights. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B d : ℕ} (per : N = 2*B) (lo : 4 ≤ d) (hi : d+4 ≤ B)
  {f : Obs G N} (h : f ∈ oddSlab)

def predictAt (f : Obs G N) (a : ℕ) :=
  Curvature.view ct β (slab per lo hi) (front d a f)

def V (f : Obs G N) (t : ℕ) := -cross β 2 f f (t:ZMod N)

include per lo hi h
theorem gram {a b : ℕ} (ha : 4 ≤ a) (ad : a ≤ d) (hb : 4 ≤ b) (bd : b ≤ d) :
    bil β (predictAt β per lo hi f a) (predictAt β per lo hi f b) = V β f (a+b) := by
  let L := slab per lo hi
  let F := front d a f
  let H := front d b f
  let X := predictAt β per lo hi f a
  let Y := predictAt β per lo hi f b
  have keep : Kept L.depth (tailMask 3) X := project_kept _ _ _ _ _
  have fixed : theta (d:ZMod N) X = X :=
    fixed_view β (source per lo hi h ha ad) (opposite per _)
  have px : bil β X Y = bil β X H := project_test L.depth _ ct β H X keep
  have py : bil β (theta (d:ZMod N) H) X = bil β (theta (d:ZMod N) H) F :=
    project_test L.depth _ ct β F _ (target per lo hi h hb bd)
  have r : bil β H (theta (d:ZMod N) X) = bil β X (theta (d:ZMod N) H) :=
    adjoint ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β _ H X
  rw [fixed] at r
  rw [px,Columns.sym β X,r,Columns.sym β X,py,Columns.sym]
  unfold H F
  rw [reflected h,map_neg,front,slide_pair,
    show (d:ZMod N)+b-((d:ZMod N)-a) = ((a+b:ℕ):ZMod N) by push_cast; ring]
  rfl

theorem diagonal {a : ℕ} (ha : 4 ≤ a) (ad : a ≤ d) :
    Q β (predictAt β per lo hi f a) = V β f (2*a) := by
  rw [Q,gram β per lo hi h ha ad ha ad,two_mul]

theorem chords {a b : ℕ} (ha : 4 ≤ a) (ad : a ≤ d) (hb : 4 ≤ b) (bd : b ≤ d) :
    2 * V β f (a+b) ≤ V β f (2*a) + V β f (2*b) := by
  have k := Columns.two β (predictAt β per lo hi f a) (predictAt β per lo hi f b)
  rw [gram β per lo hi h ha ad hb bd,diagonal β per lo hi h ha ad,
    diagonal β per lo hi h hb bd] at k
  exact k

#print axioms gram
#print axioms diagonal
#print axioms chords
end ObliqueWilson.Time.Shear
