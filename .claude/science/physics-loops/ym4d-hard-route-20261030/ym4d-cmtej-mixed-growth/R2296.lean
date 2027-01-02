import Std

/-!
Finite coefficient checks for the stress component with indices 1 and 2.
The rotation below is five times an orthogonal matrix. Its columns use
the convention in YM/Euclid/Stress.lean, lines 64–66 of the October release.
-/
namespace R2296

abbrev Axis := Fin 4

def difference (i j : Axis) : Int :=
  if i = 1 ∧ j = 1 then 1 else if i = 2 ∧ j = 2 then -1 else 0

def mirrorSign (i : Axis) : Int := if i = 3 then -1 else 1

def exchange (i : Axis) : Axis := if i = 1 then 2 else if i = 2 then 1 else i

theorem signs :
    (∀ i j : Axis, mirrorSign i * mirrorSign j * difference i j = difference i j) ∧
    (∀ i j : Axis, difference (exchange i) (exchange j) = -difference i j) := by
  decide
#print axioms signs

def scaledRotation (i j : Axis) : Int :=
  if i = 1 then (if j = 1 then 3 else if j = 2 then -4 else 0)
  else if i = 2 then (if j = 1 then 4 else if j = 2 then 3 else 0)
  else if i = j then 5 else 0

def dot (v w : Axis → Int) : Int :=
  v 0 * w 0 + v 1 * w 1 + v 2 * w 2 + v 3 * w 3

theorem rotation_orthogonal :
    (∀ i j : Axis, dot (scaledRotation i) (scaledRotation j) = if i = j then 25 else 0) ∧
    (∀ i j : Axis, dot (fun k => scaledRotation k i) (fun k => scaledRotation k j) =
      if i = j then 25 else 0) := by
  decide
#print axioms rotation_orthogonal

def crossTerm (i j : Axis) : Int :=
  if (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) then 24 else 0

theorem rotated_difference :
    (∀ i j : Axis,
      scaledRotation i 1 * scaledRotation j 1 - scaledRotation i 2 * scaledRotation j 2 =
      -7 * difference i j + crossTerm i j) ∧
    (24 + 24 : Int) = 48 ∧ (48 : Int) ≠ 0 := by
  decide
#print axioms rotated_difference

theorem dimension_factors :
    (4 : Nat) < 5 ∧ 2 ^ 2 = (4 : Nat) ∧ 2 * 4 = (8 : Nat) := by
  decide
#print axioms dimension_factors

end R2296
