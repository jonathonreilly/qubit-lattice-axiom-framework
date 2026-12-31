import WilsonShearContact

/-! Use the same two walls at every height. All three slices
around the source stay outside, and the reflected copy is inside. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B d a : ℕ} (per : N = 2*B) (lo : 4 ≤ d) (hi : d+4 ≤ B)
  {f : Obs G N} (h : f ∈ oddSlab) (ha : 4 ≤ a) (ad : a ≤ d)

def front (d a : ℕ) (f : Obs G N) := slide 2 ((d:ZMod N)-(a:ZMod N)) f

omit [NeZero N] in
theorem reflected (h : f ∈ oddSlab) :
    theta (d:ZMod N) (front d a f) = -slide 2 ((d:ZMod N)+(a:ZMod N)) f := by
  let z := (d:ZMod N)-(a:ZMod N)
  have p : theta (d:ZMod N) (slide 2 z f) = slide 2 (-z) (theta (d:ZMod N) f) := by
    ext U
    change f (Fold.move (Pi.single 2 z) (Time.reflect _ U)) =
      f (Time.reflect _ (Fold.move (Pi.single 2 (-z)) U))
    apply congrArg f
    funext x i
    have t : rev (d:ZMod N) (Pi.single 2 z + x) = Pi.single 2 (-z) + rev d x := by
      funext k
      by_cases v : k = 2 <;> simp [rev,v]; ring
    simp only [Fold.move,Time.reflect,invert,perm,t]
    by_cases v : i = 2 <;> simp [v,add_sub_assoc]
  rw [front,p,h.2,map_neg,← slide_add,show -z + 2*(d:ZMod N) = (d:ZMod N)+(a:ZMod N) by unfold z; ring]

include h ha ad
theorem source :
    Kept (slab per lo hi).depth (fun i => decide (i = 0)) (front d a f) := by
  intro U V
  apply h.1 (Fold.move _ _)
  intro x hx
  let z : Site N := Pi.single 2 ((d:ZMod N)-(a:ZMod N)) + x
  have eq : z 2 = (d:ZMod N)-(a:ZMod N)+x 2 := by simp [z]
  have r : (z 2).val ≤ d-3 ∨ (z 2).val = N-1 := by
    rcases hx with e|e|e
    · by_cases p : a = d
      · have k : (-1:ZMod N) = ↑(N-1:ℕ) := by
          rw [Nat.cast_sub (by omega : 1 ≤ N),ZMod.natCast_self]; simp
        rw [eq,e,p,sub_self,zero_add,k,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
        exact Or.inr rfl
      rw [eq,e,← sub_eq_add_neg,← Nat.cast_sub ad,← Nat.cast_one (R:=ZMod N),
        ← Nat.cast_sub (by omega : 1 ≤ d-a),ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
      omega
    · rw [eq,e,add_zero,← Nat.cast_sub ad,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
      omega
    rw [eq,e,← Nat.cast_sub ad,← Nat.cast_one (R:=ZMod N),← Nat.cast_add,
      ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
    omega
  have p : (slab per lo hi).depth.r z = 0 := by
    change (slab per lo hi).level (z 2).val = 0
    have u : (slab per lo hi).a = d := rfl
    have v : (slab per lo hi).b = B+d := rfl
    unfold Slab.level
    split_ifs <;> omega
  change sew _ _ U V z = U z
  simp [sew,p]

theorem target :
    Kept (slab per lo hi).depth (tailMask 3) (theta (d:ZMod N) (front d a f)) := by
  rw [reflected h]
  intro U V
  apply congrArg Neg.neg
  apply h.1 (Fold.move _ _)
  intro x hx
  let z : Site N := Pi.single 2 ((d:ZMod N)+(a:ZMod N)) + x
  have eq : z 2 = ((d+a:ℕ):ZMod N)+x 2 := by simp [z]
  have r : 3 ≤ (slab per lo hi).depth.r z := by
    rw [Slab.exterior,eq]
    simp only [slab,cut]
    rcases hx with e|e|e
    · rw [e,← sub_eq_add_neg,← Nat.cast_one (R:=ZMod N),← Nat.cast_sub (by omega : 1 ≤ d+a),
        ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
      omega
    · rw [e,add_zero,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
      omega
    rw [e,← Nat.cast_one (R:=ZMod N),← Nat.cast_add,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
    omega
  change sew _ _ U V z = U z
  simp [sew,tailMask,r]

#print axioms reflected
#print axioms source
#print axioms target
end ObliqueWilson.Time.Shear
