import WilsonTime

/-!
A slab exterior on a periodic lattice, for sites with time in
[a,b]. Its depth-three layer consists of just its boundary planes.
The mark at zero lies on the other side, across the periodic seam.
-/
noncomputable section
open YangMills.Wilson
namespace ObliqueWilson.Time
open Fold

structure Slab (N : ℕ) where
  a : ℕ
  b : ℕ
  left : 3 ≤ a
  span : a+2 ≤ b
  right : b+3 ≤ N

namespace Slab
variable {N : ℕ} [NeZero N] (L : Slab N)

def level (i : ℕ) :=
  if i < L.a then 3 - (L.a-i) else if L.b < i then 3 - (i-L.b)
  else 3 + min (i-L.a) (L.b-i)

theorem edge (z : ZMod N) :
    L.level (z+1).val ≤ L.level z.val + 1 ∧ L.level z.val ≤ L.level (z+1).val + 1 := by
  have := L.left
  have := L.right
  have := L.span
  rw [show z+1 = ((z.val + 1 : ℕ) : ZMod N) by simp,ZMod.val_natCast]
  have := z.val_lt
  by_cases e : z.val + 1 < N
  · rw [Nat.mod_eq_of_lt e]
    unfold level
    split_ifs <;> omega
  · rw [show z.val+1=N by omega,Nat.mod_self]
    unfold level
    split_ifs <;> omega

omit [NeZero N] in
theorem inc (x : Site N) (i : Fin 4) :
    (x + Pi.single i 1 : Site N) 2 = x 2 ∨ (x + Pi.single i 1 : Site N) 2 = x 2 + 1 := by
  by_cases h : 2 = i <;> simp [h]

def depth : Depth N where
  r x := L.level (x 2).val
  stable _ := rfl
  origin := by
    have := L.left
    simp [level,show 0 < L.a by omega,show 3-L.a = 0 by omega]
  near x a := by
    rcases inc x a with h|h <;> rw [h]
    · omega
    · exact L.edge _
  face x a b := by
    have h := L.edge (x 2)
    rcases inc x a with ha|ha <;> rcases inc x b with hb|hb <;> rw [ha,hb] <;> omega

theorem wall (x : Site N) : L.depth.r x = 3 ↔ (x 2).val = L.a ∨ (x 2).val = L.b := by
  have := L.span
  change L.level _ = _ ↔ _
  unfold level
  split_ifs <;> omega

theorem exterior (x : Site N) :
    3 ≤ L.depth.r x ↔ L.a ≤ (x 2).val ∧ (x 2).val ≤ L.b := by
  change 3 ≤ L.level _ ↔ _
  unfold level
  split_ifs <;> omega

theorem far (x : Site N) (h : L.a+2 ≤ (x 2).val) (k : (x 2).val+2 ≤ L.b) :
    5 ≤ L.depth.r x := by
  change 5 ≤ L.level _
  unfold level
  split_ifs <;> omega

theorem disjoint (x : Site N) (h : L.depth.r x = 3) :
    L.depth.r (x - Pi.single 2 1) ≠ 3 := by
  rw [L.wall] at h
  rw [ne_eq,L.wall]
  have := L.left
  have := L.span
  have := L.right
  have e : (x - Pi.single 2 1 : Site N) 2 = (((x 2).val - 1 : ℕ) : ZMod N) := by
    rw [Pi.sub_apply,Pi.single_eq_same,Nat.cast_sub (by omega : 1 ≤ (x 2).val)]
    simp
  rw [e,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
  omega

def opposed : Prop := L.b + L.b = N + (L.a + L.a)

theorem mirror_wall (hp : L.opposed) (x : Site N) (h : L.depth.r x = 3) :
    rev (L.a : ZMod N) x = x := by
  apply fixed
  rw [← ZMod.natCast_zmod_val (x 2)]
  rcases (L.wall x).mp h with ha|hb
  · rw [ha]
  · rw [hb,← Nat.cast_add,hp,Nat.cast_add,ZMod.natCast_self,zero_add,Nat.cast_add]

#print axioms depth
#print axioms wall
#print axioms disjoint
#print axioms mirror_wall
end Slab
end ObliqueWilson.Time
