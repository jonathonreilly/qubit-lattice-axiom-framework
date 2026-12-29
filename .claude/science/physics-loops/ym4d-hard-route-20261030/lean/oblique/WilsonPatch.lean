import WilsonBox

/-!
Pack r link changes at radius r. The last two coordinates are
fixed by the mirror. Every face sees at most one patch in those
coordinates, even after the partial exchange.
-/
noncomputable section
open YangMills.Wilson
namespace ObliqueWilson.Overlap
open Fold
variable {N : ℕ}

def e (N : ℕ) (a : Fin 4) : Site N := Pi.single a 1

def center (N r : ℕ) (i : Fin r) : Site N :=
  ![↑(r+1),0,↑(3+3*(i.val%4)),↑(3+3*(i.val/4))]

def hit (x y : Site N) := ∀ a : Fin 4, 2 ≤ a →
  y a = x a ∨ y a = x a + 1 ∨ y a = x a + 1 + 1

variable [NeZero N]

private theorem close {a b : ℕ} (x : ZMod N) (ha : 3 ≤ a) (hb : 3 ≤ b)
    (ua : a < N) (ub : b < N)
    (u : (a : ZMod N) = x ∨ (a : ZMod N) = x+1 ∨ (a : ZMod N) = x+1+1)
    (v : (b : ZMod N) = x ∨ (b : ZMod N) = x+1 ∨ (b : ZMod N) = x+1+1) :
    a ≤ b+2 ∧ b ≤ a+2 := by
  have t (j : ℕ) (h : 3 ≤ j) (g : j < N)
      (w : (j : ZMod N) = x ∨ (j : ZMod N) = x+1 ∨ (j : ZMod N) = x+1+1) :
      x.val ≤ j ∧ j ≤ x.val + 2 := by
    have z : ((j : ZMod N)).val = j := by rw [ZMod.val_natCast,Nat.mod_eq_of_lt g]
    have s (y : ZMod N) : (y+1).val = y.val+1 ∨ (y+1).val = 0 := by
      rw [show y+1 = ((y.val+1 : ℕ) : ZMod N) by simp,ZMod.val_natCast]
      have := y.val_lt
      rcases lt_or_ge (y.val+1) N with a|a
      · exact Or.inl (Nat.mod_eq_of_lt a)
      · right
        rw [show y.val+1 = N by omega,Nat.mod_self]
    have a := s x
    have b := s (x+1)
    rcases w with w|w|w <;> rw [w] at z <;> omega
  have := t a ha ua u
  have := t b hb ub v
  omega

theorem disjoint {r : ℕ} (hr : 24 ≤ r) (room : 2*r+6 ≤ N)
    (x : Site N) (i j : Fin r) (u : hit x (center N r i)) (v : hit x (center N r j)) : i = j := by
  have a := close (a := 3+3*(i.val%4)) (b := 3+3*(j.val%4)) (x 2)
    (by omega) (by omega) (by omega) (by omega) (u 2 (by decide)) (v 2 (by decide))
  have b := close (a := 3+3*(i.val/4)) (b := 3+3*(j.val/4)) (x 3)
    (by omega) (by omega) (by omega) (by omega) (u 3 (by decide)) (v 3 (by decide))
  omega

structure Flat (r : ℕ) (x : Site N) : Prop where
  outer : ∀ y : Site N, y 0 = x 0 ∨ y 0 = x 0 + 1 → r < (box N).r y
  foot : (box N).r (x - e N 0) ≤ r
  side : (box N).r (x - e N 0 + e N 2) ≤ r
  skew : x 0 ≠ x 1

theorem flat_center {r : ℕ} (hr : 24 ≤ r) (room : 2*r+6 ≤ N) (i : Fin r) :
    Flat r (center N r i) := by
  have a (n : ℕ) (h : n ≤ r+2) : radius (n : ZMod N) = n := by
    rw [radius,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega),min_eq_left (by omega)]
  have b : radius (0 : ZMod N) = 0 := by simpa using a 0 (by omega)
  constructor
  · intro y hy
    apply lt_of_lt_of_le _ (component y 0)
    rcases hy with h|h
    · rw [h]
      exact (Nat.lt_succ_self r).trans_eq (a (r+1) (by omega)).symm
    · have e : y 0 = ((r+2 : ℕ) : ZMod N) := by
        rw [h]
        change ((r+1 : ℕ) : ZMod N) + 1 = _
        push_cast
        ring
      rw [e,a _ (by omega)]
      omega
  · change extent (center N r i - e N 0) ≤ r
    unfold extent
    apply Finset.sup_le_iff.mpr
    intro j _
    simp only [Pi.sub_apply]
    fin_cases j
    · change radius (((r+1 : ℕ) : ZMod N)-1) ≤ r
      rw [Nat.cast_succ,add_sub_cancel_right]
      exact (a r (by omega)).le
    · change radius ((0 : ZMod N)-0) ≤ r
      simp [b]
    · change radius (((3+3*(i.val%4) : ℕ) : ZMod N)-0) ≤ r
      rw [sub_zero,a _ (by omega)]
      omega
    · change radius (((3+3*(i.val/4) : ℕ) : ZMod N)-0) ≤ r
      rw [sub_zero,a _ (by omega)]
      omega
  · change extent (center N r i - e N 0 + e N 2) ≤ r
    unfold extent
    apply Finset.sup_le_iff.mpr
    intro j _
    simp only [Pi.add_apply,Pi.sub_apply]
    fin_cases j
    · change radius (((r+1 : ℕ) : ZMod N)-1+0) ≤ r
      rw [Nat.cast_succ,add_sub_cancel_right,add_zero]
      exact (a r (by omega)).le
    · change radius ((0 : ZMod N)-0+0) ≤ r
      simp [b]
    · change radius (((3+3*(i.val%4) : ℕ) : ZMod N)-0+1) ≤ r
      rw [sub_zero,← Nat.cast_succ,a _ (by omega)]
      omega
    · change radius (((3+3*(i.val/4) : ℕ) : ZMod N)-0+0) ≤ r
      rw [sub_zero,add_zero,a _ (by omega)]
      omega
  · change ((r+1 : ℕ) : ZMod N) ≠ 0
    intro bad
    have h := a (r+1) (by omega)
    rw [bad,b] at h
    omega

#print axioms disjoint
#print axioms flat_center
end ObliqueWilson.Overlap
