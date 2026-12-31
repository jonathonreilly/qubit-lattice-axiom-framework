import WilsonShearProbeGap

/-! Exact Gram formula with different spatial sources on different
time slices, on a single finite periodic Wilson lattice. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Probe
open Smear
variable {B d : ℕ} (per : N = 2*B) (lo : 4 ≤ d) (hi : d+4 ≤ B)

theorem mixed {f g : Obs G N} (hf : f ∈ oddSlab) (hg : g ∈ oddSlab)
    {a b : ℕ} (ha : 4 ≤ a) (ad : a ≤ d) (hb : 4 ≤ b) (bd : b ≤ d) :
    bil β (predictAt β per lo hi f a) (predictAt β per lo hi g b) =
      -Columns.cross β 2 f g ((a+b:ℕ):ZMod N) := by
  let L := slab per lo hi
  let F := front d a f
  let H := front d b g
  let X := predictAt β per lo hi f a
  let Y := predictAt β per lo hi g b
  have keep : Kept L.depth (tailMask 3) X := project_kept _ _ _ _ _
  have fixed : theta (d:ZMod N) X = X :=
    fixed_view β (source per lo hi hf ha ad) (opposite per _)
  have px : bil β X Y = bil β X H := project_test L.depth _ ct β H X keep
  have py : bil β (theta (d:ZMod N) H) X = bil β (theta (d:ZMod N) H) F :=
    project_test L.depth _ ct β F _ (target per lo hi hg hb bd)
  have r : bil β H (theta (d:ZMod N) X) = bil β X (theta (d:ZMod N) H) :=
    adjoint ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β _ H X
  rw [fixed] at r
  rw [px,Columns.sym β X,r,Columns.sym β X,py,Columns.sym]
  unfold H F
  rw [reflected hg,map_neg,front]
  have z : (d:ZMod N)-(a:ZMod N)+((a:ZMod N)+b) = (d:ZMod N)+b := by ring
  simpa only [Nat.cast_add,z] using
    congrArg Neg.neg (shift_pair β 2 ((d:ZMod N)-(a:ZMod N)) ((a:ZMod N)+b) f g)

variable {m a b : ℕ} (F : Fin m → Obs G N)

def packet (a : ℕ) := ∑ i : Fin m, predictAt β per lo hi (F i) (a+i.val)

variable {l : ℕ} (H : Fin l → Obs G N)

def pair (r : ℕ) := ∑ i : Fin m, ∑ j : Fin l,
  -Columns.cross β 2 (F i) (H j) ((r+i.val+j.val:ℕ):ZMod N)

theorem packets (odd : ∀ i, F i ∈ oddSlab) (oddH : ∀ j, H j ∈ oddSlab)
    (ha : 4 ≤ a) (ad : a+m ≤ d) (hb : 4 ≤ b) (bd : b+l ≤ d) :
    bil β (packet β per lo hi F a) (packet β per lo hi H b) = pair β F H (a+b) := by
  rw [packet,packet,bil_sum,pair]
  apply sum_congr rfl
  intro i _
  rw [map_sum]
  apply sum_congr rfl
  intro j _
  rw [mixed β per lo hi (odd i) (oddH j) (by omega) (by omega) (by omega) (by omega),
    show a+i.val+(b+j.val) = a+b+i.val+j.val by omega]

include per lo hi in
theorem dual (odd : ∀ i, F i ∈ oddSlab) (oddH : ∀ j, H j ∈ oddSlab)
    (ha : 4 ≤ a) (ad : a+m ≤ d) (bd : a+l ≤ d) :
    2 * pair β F H (a+a) - pair β H H (a+a) ≤ pair β F F (a+a) := by
  have h := Columns.two β (packet β per lo hi F a) (packet β per lo hi H a)
  rw [Q,Q,packets β per lo hi F H odd oddH ha ad ha bd,
    packets β per lo hi F F odd odd ha ad ha ad,packets β per lo hi H H oddH oddH ha bd ha bd] at h
  linarith only [h]

#print axioms dual
#print axioms mixed
#print axioms packets
end Probe
end ObliqueWilson.Time.Shear
