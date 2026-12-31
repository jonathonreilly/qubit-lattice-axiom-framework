import WilsonPlaneCondition

/-! Use lag N at the origin to keep the end of the interval open. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.SlabEnergy
open Fold Wave Information

variable {N : ℕ} [NeZero N] {a L : ℕ}

def lag (x : Site N) := N - (x 2).val
def slab (N : ℕ) [NeZero N] (a L : ℕ) := univ.filter fun x : Site N => a ≤ lag x ∧ lag x < a+L

theorem mem {x : Site N} : x ∈ slab N a L ↔ a ≤ lag x ∧ lag x < a+L := by simp [slab]

theorem forward (x : Site N) (i : Fin 4) (p : 1 < N) :
    lag (x+Pi.single i 1) = lag x ∨ lag (x+Pi.single i 1)+1 = lag x ∨
      (lag x = 1 ∧ lag (x+Pi.single i 1) = N) := by
  have := (x 2).val_lt
  unfold lag
  by_cases e : i = 2
  · subst i
    rw [add_comm,show (Pi.single 2 1 : Site N) = Time.point 1 by simp [Time.point],shifted x p]
    split <;> omega
  left
  simp [Pi.single_eq_of_ne (Ne.symm e)]

def frame (l : 2 ≤ a) (h : a+L < N) : Frame N where
  S := slab N a L
  I := slab N a (L+1)
  E := slab N a 1 ∪ slab N (a+L) 1
  R := times N fun t => ¬(a ≤ N-t ∧ N-t < a+L)
  fixed := by intro x; rw [at_time,mem]; rfl
  outer := by
    intro x hx
    simp only [mem] at hx ⊢
    constructor
    · omega
    intro i
    have := forward x i (by omega)
    omega
  inner := by
    intro x hx he
    simp only [mem_union,mem] at hx he ⊢
    constructor
    · omega
    intro i
    have := forward x i (by omega)
    omega

abbrev Spatial (N : ℕ) := {y : Site N // y 2 = 0}
def loc (a : ℕ) (z : Spatial N) := z.val - Time.point a

omit [NeZero N] in
theorem lag_loc (z : Spatial N) (lo : 0 < a) (hi : a < N) : lag (loc a z) = a := by
  rw [lag,loc,Pi.sub_apply,z.property,zero_sub,Time.point,Pi.single_eq_same,
    show -(a:ZMod N) = ↑(N-a) by simp [Nat.cast_sub hi.le],ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
  omega

theorem locate (x : Site N) : ∃ z : Spatial N, loc (lag x) z = x := by
  have e : (x+Time.point (lag x) : Site N) 2 = 0 := by
    rw [Pi.add_apply,Time.point,Pi.single_eq_same,lag,Nat.cast_sub (x 2).val_lt.le]
    simp
  exact ⟨⟨_,e⟩,add_sub_cancel_right _ _⟩

theorem amount (l : 0 < a) (h : a+L ≤ N) :
    (slab N a L).card = L * Fintype.card (Spatial N) := by
  let f : Fin L × Spatial N → Site N := fun z => loc (a+z.1.val) z.2
  have k (z : Fin L × Spatial N) : lag (f z) = a+z.1.val := lag_loc _ (by omega) (by omega)
  have u : univ.image f = slab N a L := by
    ext x
    rw [mem,mem_image]
    constructor
    · rintro ⟨z,_,rfl⟩
      rw [k]
      omega
    intro hx
    obtain ⟨z,e⟩ := locate x
    refine ⟨(⟨lag x-a,by omega⟩,z),mem_univ _,?_⟩
    simp only [f,Nat.add_sub_of_le hx.1,e]
  have j : Function.Injective f := by
    rintro ⟨i,z⟩ ⟨t,w⟩ e
    have b := congrArg lag e
    rw [k,k] at b
    have c : i = t := Fin.ext (Nat.add_left_cancel b)
    subst t
    exact Prod.ext rfl (Subtype.ext (sub_left_inj.mp e))
  rw [← u,card_image_of_injective _ j,card_univ,Fintype.card_prod,Fintype.card_fin]

#print axioms frame
#print axioms lag_loc
#print axioms amount
end ObliqueWilson.Time.SlabEnergy
