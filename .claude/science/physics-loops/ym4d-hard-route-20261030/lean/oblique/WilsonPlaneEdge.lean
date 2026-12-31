import WilsonPlaneVolume
import WilsonPlaneApproximation

/-!
Move the spatial link of a temporal plaquette based at the near
wall. Exactly one non-spatial face on the forward side can see
this change.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Temporal
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (L : Slab N) (x : Site N) {i : Fin 4} (hi : i < 2)
  (r : SU) (l : L.a = 5) (h : (x 2).val = 5)

def face : Face N := ⟨(x,i,2),hi⟩
def leg (i : Fin 4) (r : SU) : Fin 4 → G.Carrier := fun j => if j=i then r else 1

def hit (x : Site N) (i : Fin 4) (p : Face N) :=
  let (y,a,b) := p.val
  y = x ∧ (a = i ∨ b = i) ∨
    y+Pi.single a 1 = x ∧ b = i ∨ y+Pi.single b 1 = x ∧ a = i

omit [NeZero N] in
theorem unchanged {p : Face N} (miss : ¬hit x i p) (U : Field G N) :
    energy G (changeLinks (leg i r) x U) p = energy G U p := by
  obtain ⟨⟨y,a,b⟩,e⟩ := p
  have k (z : Site N) (j : Fin 4) (hn : ¬(z=x ∧ j=i)) :
      changeLinks (leg i r) x U z j = U z j := by
    by_cases u : z=x
    · simp [changeLinks,u,leg,show j ≠ i from fun v => hn ⟨u,v⟩]
    simp [changeLinks,u]
  simp only [hit] at miss
  unfold YangMills.Wilson.energy
  simp only [k y a (by tauto),k y b (by tauto),
    k (y+Pi.single a 1) b (by tauto),k (y+Pi.single b 1) a (by tauto)]

theorem time_add (y : Site N) (a : Fin 4) (hy : (y 2).val+1 < N) :
    ((y+Pi.single a 1 : Site N) 2).val = (y 2).val + if a=2 then 1 else 0 := by
  by_cases e : a = 2
  · subst a
    rw [Pi.add_apply,Pi.single_eq_same,
      show y 2 + 1 = (((y 2).val+1:ℕ):ZMod N) by simp,ZMod.val_natCast,Nat.mod_eq_of_lt hy]
    simp
  simp [e]

include l h in
theorem primary : Split.fraction L.depth true (face x hi) = 1 := by
  have := L.span
  have := L.right
  have a := time_add x i (by omega)
  have b := time_add x 2 (by omega)
  rw [if_neg hi.ne] at a
  rw [if_pos rfl] at b
  have u : Split.whole L.depth true (face x hi) := by
    simp only [face,Split.whole,Information.upper]
    omega
  have v : ¬Split.whole L.depth false (face x hi) := by
    simp only [face,Split.whole,Information.lower]
    omega
  simp [Split.fraction,u,v]

include l h in
theorem spatial {p : Face N} (miss : p ≠ face x hi) (a : hit x i p)
    (b : Split.whole L.depth true p) :
    let (y,c,d) := p.val
    (y 2).val = 5 ∧ ((y+Pi.single c 1 : Site N) 2).val = 5 ∧
      ((y+Pi.single d 1 : Site N) 2).val = 5 := by
  obtain ⟨⟨y,c,d⟩,e⟩ := p
  change c < d at e
  simp only [Split.whole,Information.upper] at b
  simp only [hit] at a
  simp only [ne_eq,face,Subtype.mk.injEq,Prod.mk.injEq] at miss
  have := L.right
  have z := time_add y c (by omega)
  have t := time_add y d (by omega)
  dsimp only
  rcases a with ⟨rfl,f⟩|⟨rfl,f⟩|⟨rfl,f⟩
  · have k : ¬(c=i ∧ d=2) := fun w => miss ⟨rfl,w⟩
    split_ifs at z t <;> omega
  · split_ifs at z t <;> omega
  · split_ifs at z t <;> omega

include h in
theorem read (U : Field G N) :
    Response.loop (face x hi) (changeLinks (leg i r) x U) = r * Response.loop (face x hi) U := by
  have k : 2 ≤ N := by have := (x 2).val_lt; omega
  simp [Response.loop,face,changeLinks,next_ne k x i,next_ne k x 2,leg,Ne.symm hi.ne,
    mul_assoc]
  let W : FieldN N := U
  change (r * W x i * W (x + Pi.single i 1) 2) *
    ((W (x + Pi.single 2 1) i)⁻¹ * (W x 2)⁻¹) =
      r * ((W x i * W (x + Pi.single i 1) 2) * ((W (x + Pi.single 2 1) i)⁻¹ * (W x 2)⁻¹))
  simp only [mul_assoc]

#print axioms primary
#print axioms spatial
#print axioms read
end ObliqueWilson.Time.Temporal
