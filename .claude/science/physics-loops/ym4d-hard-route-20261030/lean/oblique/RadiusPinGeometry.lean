import RadiusConsecutiveBounds

/-! A direction-2 link one step above the transverse origin and a direction-0 link one step below it can occur together only at one base site. The separation condition excludes a second site on a period-four lattice. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

omit [NeZero N]
open Tube

theorem no_wrap (hn : 5 ≤ N) {k : ℕ} (lo : 1 ≤ k) (hi : k ≤ 4) :
    (k : ZMod N) ≠ 0 := by
  intro e
  have v := ZMod.val_natCast_of_lt (n:=N) (show k < N by omega)
  rw [e,ZMod.val_zero] at v
  omega

theorem extremes (hn : 5 ≤ N) {r w : ZMod N}
    (a : r = 0 ∨ r = 1 ∨ r = -1) (b : w = 0 ∨ w = 1 ∨ w = -1)
    (c : r - w = 2) : r = 1 ∧ w = -1 := by
  have z : (1:ZMod N) ≠ 0 := z1 (by omega)
  have t : (2:ZMod N) ≠ 0 := by simpa using no_wrap hn (k:=2) (by decide) (by decide)
  have u : (3:ZMod N) ≠ 0 := by simpa using no_wrap hn (k:=3) (by decide) (by decide)
  have v : (4:ZMod N) ≠ 0 := by simpa using no_wrap hn (k:=4) (by decide) (by decide)
  rcases a with rfl|rfl|rfl <;> rcases b with rfl|rfl|rfl
  · exfalso; apply t; linear_combination -c
  · exfalso; apply u; linear_combination -c
  · exfalso; apply z; linear_combination -c
  · exfalso; apply z; linear_combination -c
  · exfalso; apply t; linear_combination -c
  · exact ⟨rfl,rfl⟩
  · exfalso; apply u; linear_combination -c
  · exfalso; apply v; linear_combination -c
  · exfalso; apply t; linear_combination -c

def lead (N : ℕ) (a : Fin 4) (s : Bool) : Site N :=
  if s then 0 else -axisAt N a

def reaches (y x : Site N) (a b : Fin 4) (s t : Bool) :=
  x + lead N a s = y ∨ x + offset b t + lead N a s = y

theorem component (b : Fin 4) (t : Bool) :
    (offset b t : Site N) 1 = 0 ∨ (offset b t : Site N) 1 = 1 ∨
      (offset b t : Site N) 1 = -1 := by
  by_cases e : b = 1
  · subst b; cases t <;> simp [offset]
  simp [offset,Ne.symm e]

theorem end_eq (hn : 5 ≤ N) {b : Fin 4} {t : Bool} {r : Site N} {s : Bool}
    (w : r = 0 ∨ r = offset b t) (a : r 1 = (if s then 1 else -1)) :
    b = 1 ∧ t = s ∧ r = offset 1 s := by
  have z := z1 (N:=N) (by omega)
  have v := z2 (N:=N) (by omega)
  rcases w with rfl|rfl
  · cases s <;> simp [Ne.symm z,z] at a
  by_cases e : b = 1
  · subst b
    cases t <;> cases s <;> simp [offset,v,Ne.symm v] at a ⊢
  cases s <;> simp [offset,Ne.symm e,Ne.symm z,z] at a

#print axioms no_wrap
#print axioms extremes
#print axioms component
#print axioms end_eq
end Pin
end ObliqueWilson.Time.Staple.Radius
