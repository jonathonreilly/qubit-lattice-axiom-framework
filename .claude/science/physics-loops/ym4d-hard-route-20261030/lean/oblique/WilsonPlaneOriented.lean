import WilsonPlanePropagation

/-! Orient the loop with the spatial link first, also for direction
three. The Wilson energy is unchanged by reversing a face. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

open Split
variable {N : ℕ} [NeZero N] (L : Slab N) (x : Site N) {i : Fin 4} (hi : i ≠ 2)
  (hx : L.a ≤ (x 2).val) (fit : (x 2).val+1 < L.b)

def pla (hi : i ≠ 2) : Face N := if k : i < 2 then ⟨(x,i,2),k⟩ else ⟨(x,2,i),lt_of_le_of_ne (le_of_not_gt k) (Ne.symm hi)⟩

def hol (i : Fin 4) (U : Field G N) : SU :=
  U x i * U (x+Pi.single i 1) 2 * (U (x+Pi.single 2 1) i)⁻¹ * (U x 2)⁻¹

omit [NeZero N] in
theorem energy_hol (U : Field G N) :
    YangMills.Wilson.energy G U (pla x hi) = 1 - τ (hol x i U) := by
  unfold pla
  split
  · rfl
  have t : SymmTrace G := su_symm 2 (by decide)
  change 1 - G.normalizedRealTrace (U x 2 * U (x+Pi.single 2 1) i *
    (U (x+Pi.single i 1) 2)⁻¹ * (U x i)⁻¹) = 1 - G.normalizedRealTrace _
  rw [← t (hol x i U)]
  congr 2
  change _ = (U x i * U (x+Pi.single i 1) 2 * (U (x+Pi.single 2 1) i)⁻¹ * (U x 2)⁻¹)⁻¹
  group

omit [NeZero N] in
include hi in
theorem rotate_hol (hn : 2 ≤ N) (r : SU) (U : Field G N) :
    hol x i (changeLinks (leg i r) x U) = r * hol x i U := by
  let a : G.Carrier := r
  let V := changeLinks (Temporal.leg i r) x U
  change V x i * V (x+Pi.single i 1) 2 * (V (x+Pi.single 2 1) i)⁻¹ * (V x 2)⁻¹ =
    a * (U x i * U (x+Pi.single i 1) 2 * (U (x+Pi.single 2 1) i)⁻¹ * (U x 2)⁻¹)
  have v : Temporal.leg i r i = a := if_pos rfl
  have w : Temporal.leg i r 2 = 1 := if_neg (Ne.symm hi)
  simp [V,changeLinks,next_ne hn x i,next_ne hn x 2,v,w,mul_assoc]

include hx fit in
theorem face_weight : fraction L.depth true (pla x hi) = 1 := by
  have := L.right
  have u := time_add x i (by omega)
  have v := time_add x 2 (by omega)
  rw [if_neg hi] at u
  rw [if_pos rfl] at v
  have a : whole L.depth true (pla x hi) := by
    unfold pla
    split <;> simp only [whole,Information.upper] <;> omega
  have b : ¬whole L.depth false (pla x hi) := by
    unfold pla
    split <;> simp only [whole,Information.lower] <;> omega
  simp [fraction,a,b]

include fit in
theorem other_face {p : Face N} (ne : p ≠ pla x hi) (a : hit x i p)
    (b : whole L.depth true p) :
    let (y,c,d) := p.val
    (y 2).val ≤ (x 2).val ∧ ((y+Pi.single c 1 : Site N) 2).val ≤ (x 2).val ∧
      ((y+Pi.single d 1 : Site N) 2).val ≤ (x 2).val := by
  obtain ⟨⟨y,c,d⟩,e⟩ := p
  change c < d at e
  simp only [whole,Information.upper] at b
  simp only [Temporal.hit] at a
  have := L.right
  have z := time_add y c (by omega)
  have t := time_add y d (by omega)
  dsimp only
  rcases a with ⟨rfl,f⟩|⟨rfl,f⟩|⟨rfl,f⟩
  · have m : ¬(c=i ∧ d=2) := by
      rintro ⟨rfl,rfl⟩
      exact ne (by rw [pla,dif_pos e])
    have k : ¬(c=2 ∧ d=i) := by
      rintro ⟨rfl,rfl⟩
      exact ne (by rw [pla,dif_neg (not_lt.mpr e.le)])
    split_ifs at z t <;> omega
  · rw [if_neg (f.trans_ne hi)] at t
    split_ifs at z <;> omega
  · rw [if_neg (f.trans_ne hi)] at z
    split_ifs at t <;> omega

#print axioms energy_hol
#print axioms rotate_hol
#print axioms face_weight
#print axioms other_face
end ObliqueWilson.Time.Cylinder
