import WilsonPair
import WilsonGauge

/-!
Reflection in the second transverse coordinate (index 2). The
positive link in direction 2 changes both origin and orientation.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time
open Fold

variable {N : ℕ} {G : GaugeModel} (r : ZMod N)

def rev (x : Site N) : Site N := fun i => if i = 2 then r+r-x 2 else x i

@[simp] theorem twice (x : Site N) : rev r (rev r x) = x := by
  funext i
  by_cases h : i = 2 <;> simp [rev,h]

theorem fixed {x : Site N} (h : x 2 + x 2 = r+r) : rev r x = x := by
  funext i
  by_cases hi : i = 2 <;> simp [rev,hi,← h]

theorem along (x : Site N) : rev r (x+Pi.single 2 1) = rev r x - Pi.single 2 1 := by
  funext i
  by_cases h : i = 2 <;> simp [rev,h,sub_sub]

theorem back (x : Site N) : rev r (x-Pi.single 2 1) = rev r x + Pi.single 2 1 := by
  have h := along r (x-Pi.single 2 1)
  rw [show x - Pi.single 2 1 + Pi.single 2 1 = x by abel] at h
  rw [h,sub_add_cancel]

theorem across (x : Site N) {i : Fin 4} (h : i ≠ 2) :
    rev r (x+Pi.single i 1) = rev r x + Pi.single i 1 := by
  funext j
  by_cases e : j = 2 <;> simp [rev,e,Ne.symm h]

theorem across_sub (x : Site N) {i : Fin 4} (h : i ≠ 2) :
    rev r (x-Pi.single i 1) = rev r x - Pi.single i 1 := by
  have e := across r (x-Pi.single i 1) h
  rw [show x - Pi.single i 1 + Pi.single i 1 = x by abel] at e
  rw [e,add_sub_cancel_right]

def perm (U : Field G N) : Field G N :=
  fun x a => U (if a = 2 then rev r x - Pi.single 2 1 else rev r x) a

def invert (U : Field G N) : Field G N :=
  fun x a => if a = 2 then (U x a)⁻¹ else U x a

def reflect (U : Field G N) := invert (perm r U)

@[simp] theorem perm_perm (U : Field G N) : perm r (perm r U) = U := by
  funext x i
  by_cases e : i = 2 <;> simp [perm,e,back]

@[simp] theorem invol (U : Field G N) : reflect r (reflect r U) = U := by
  funext x i
  by_cases e : i = 2 <;> simp [reflect,invert,perm,e,back]

def face (p : Face N) : Face N :=
  ⟨(if p.val.2.1 = 2 ∨ p.val.2.2 = 2 then rev r p.val.1 - Pi.single 2 1
    else rev r p.val.1,p.val.2),p.property⟩

@[simp] theorem face_twice (p : Face N) : face r (face r p) = p := by
  obtain ⟨⟨x,a,b⟩,h⟩ := p
  apply Subtype.ext
  by_cases e : a = 2 ∨ b = 2 <;> simp [face,e,back]

variable (s : SymmTrace G) (cy : Cyclic G)
include s cy

theorem energy_rev (U : Field G N) (p : Face N) :
    energy G (reflect r U) p = energy G U (face r p) := by
  obtain ⟨⟨x,a,b⟩,h⟩ := p
  change a < b at h
  by_cases ha : a = 2
  · subst a
    have hb : b ≠ 2 := h.ne'
    simp only [face,energy,reflect,invert,perm,hb,or_false,↓reduceIte,along,across r _ hb,
      sub_add_cancel,add_sub_right_comm,inv_inv]
    rw [← s]
    simp only [mul_inv_rev,inv_inv]
    rw [cy]
    simp only [mul_assoc]
    rw [cy,mul_assoc,cy]
    simp only [mul_assoc]
  by_cases hb : b = 2
  · subst b
    simp only [face,energy,reflect,invert,perm,ha,or_true,↓reduceIte,along,across r _ ha,
      sub_add_cancel,add_sub_right_comm,inv_inv]
    rw [← s]
    simp only [mul_inv_rev,inv_inv]
    rw [cy]
    simp only [mul_assoc]
  simp [face,energy,reflect,invert,perm,ha,hb,across r _ ha,across r _ hb]

theorem action_rev [NeZero N] (U : Field G N) : action G (reflect r U) = action G U := by
  let e : Equiv.Perm (Face N) := ⟨face r,face r,face_twice r,face_twice r⟩
  unfold action
  simp_rw [energy_rev r s cy]
  exact Equiv.sum_comp e (energy G U)

theorem mark_rev (U : Field G N) (x : Site N) : mark G x (reflect r U) = mark G (rev r x) U := by
  have c (i : Fin 4) (h : i < 2) :
      atCorner G x i 2 h (reflect r U) = atCorner G (rev r x) i 2 h U := by
    simp only [atCorner,energy_rev r s cy,face,h.ne,or_true,↓reduceIte,back,across_sub r _ h.ne,
      add_sub_cancel_right]
    ring
  have d (i : Fin 4) (h : i < 3) (e : i ≠ 2) :
      atCorner G x i 3 h (reflect r U) = atCorner G (rev r x) i 3 h U := by
    simp [atCorner,energy_rev r s cy,face,e,across_sub r _ e,across_sub r _ (show (3:Fin 4) ≠ 2 by decide)]
  simp only [mark,sides,Bool.false_eq_true,↓reduceIte,c,d 0 _ (by decide),d 1 _ (by decide)]

#print axioms energy_rev
#print axioms action_rev
#print axioms mark_rev
end ObliqueWilson.Time
