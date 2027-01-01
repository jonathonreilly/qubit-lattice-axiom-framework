import RadiusFrameCoefficient

/-! Five independent left rotations in the 01 square and the neighboring time slice. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

abbrev axisAt (N : ℕ) (i : Fin 4) : Site N := Pi.single i 1

def turns (N : ℕ) (i j k u t : G.Carrier) : Field G N := fun x a =>
  if a = 0 then if x = 0 then i else if x = axisAt N 1 then k else 1
  else if a = 1 then
    if x = 0 then u else if x = axisAt N 0 then j
    else if x = axisAt N 2 + axisAt N 0 then t else 1
  else 1

def twist (U : Field G N) (i j k u t : G.Carrier) : Field G N :=
  fun x a => turns N i j k u t x a * U x a

variable (U : Field G N) (i j k u t : G.Carrier) (hn : 4 ≤ N)
omit [NeZero N] in
theorem fixed_link (x : Site N) (a : Fin 4) (h : a ≠ 0) (l : a ≠ 1) :
    twist U i j k u t x a = U x a := by simp [twist,turns,h,l]

include hn
omit [NeZero N]

theorem z1 : (1:ZMod N) ≠ 0 :=
  fun e => by have h := ZMod.val_natCast_of_lt (n:=N) (show 1 < N by omega)
              simp only [Nat.cast_one,e,ZMod.val_zero] at h
              omega

theorem z2 : (-1:ZMod N) ≠ 1 := by
  intro e
  have h : ((2:ℕ):ZMod N) = 0 := by rw [show (2:ℕ) = 1+1 by rfl,Nat.cast_add,Nat.cast_one,add_eq_zero_iff_eq_neg'.mpr (show (1:ZMod N) = -1 from e.symm)]
  have a := ZMod.val_natCast_of_lt (n:=N) (show 2 < N by omega)
  rw [h,ZMod.val_zero] at a
  omega

theorem unit_ne (a : Fin 4) : axisAt N a ≠ 0 := by
  intro e
  apply z1 hn
  simpa [axisAt] using congrFun e a

theorem bottom :
    twist U i j k u t 0 0 = i * U 0 0 ∧
    twist U i j k u t (axisAt N 0) 1 = j * U (axisAt N 0) 1 ∧
    twist U i j k u t (axisAt N 1) 0 = k * U (axisAt N 1) 0 ∧
    twist U i j k u t 0 1 = u * U 0 1 := by
  simp [twist,turns,unit_ne hn]

theorem raised {x : Site N} (h : x 2 = 1) (a : Fin 4) :
    twist U i j k u t x a =
      if a = 1 ∧ x = axisAt N 2 + axisAt N 0 then t * U x a else U x a := by
  have e : x ≠ 0 := fun r => z1 hn (by rw [← h,r]; rfl)
  have m : x ≠ axisAt N 0 := by intro r; apply z1 hn; rw [← h,r]; simp [axisAt]
  have n : x ≠ axisAt N 1 := by intro r; apply z1 hn; rw [← h,r]; simp [axisAt]
  by_cases y : a = 1
  · subst a
    simp [twist,turns,e,m,ite_mul]
  simp [twist,turns,y,e,n]

#print axioms fixed_link
#print axioms z1
#print axioms z2
#print axioms unit_ne
#print axioms bottom
#print axioms raised
end Tube
end ObliqueWilson.Time.Staple.Radius
