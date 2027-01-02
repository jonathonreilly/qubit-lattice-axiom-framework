import Init

/-!
Row 2191. The group calculation uses a permutation and its two inverse
laws. Left multiplication gives this action for any group. No analytic
estimate, Wilson integral, or pressure bound is an assumption here.
-/

namespace WeakDirect

universe u

structure Motion (T : Type u) where
  act : T → T
  undo : T → T
  act_undo : ∀ t, act (undo t) = t
  undo_act : ∀ t, undo (act t) = t

namespace Motion

variable {T : Type u}

def compose (a b : Motion T) : Motion T where
  act t := a.act (b.act t)
  undo t := b.undo (a.undo t)
  act_undo t := by simp only [b.act_undo, a.act_undo]
  undo_act t := by simp only [a.undo_act, b.undo_act]

def reverse (a : Motion T) : Motion T where
  act := a.undo
  undo := a.act
  act_undo := a.undo_act
  undo_act := a.act_undo

def conjugate (a b : Motion T) : Motion T :=
  compose (compose a b) (reverse a)

def commutator (a b : Motion T) : Motion T :=
  compose (conjugate a b) (reverse b)

def pairDifference (x y h : Motion T) : Motion T :=
  compose (commutator (compose x h) y) (reverse (commutator x y))

/-- The four perturbed loop words leave the conjugated fresh commutator. -/
theorem fourCorners (x y h b : Motion T) (t : T) :
    (compose (reverse (pairDifference x y h))
      (pairDifference x (compose y b) h)).act t =
    (conjugate (compose x y) (commutator h b)).act t := by
  simp only [pairDifference, commutator, conjugate, compose, reverse,
    Motion.act_undo, Motion.undo_act]
#print axioms fourCorners

end Motion

/-- The ring, minus one bottom square, with its four tube walls. -/
def patchFaces : Nat := 2 * (3 * 3 - 1) + 4 * 3 + 4 - 1 + 4

theorem patchSize : patchFaces = 35 := by decide
#print axioms patchSize

/-- After multiplying by 16B, these are exactly the strict 7/8 tests
    from the one-face and circle bounds (1) and (2), at B = 1024.
    We cancel the common factor 2 to test 12a < B. -/
theorem rimTests : 12 < 1024 ∧ 12 * patchFaces < 1024 := by decide
#print axioms rimTests

/-- Coefficients in the all-representation comparison: dividing
    (16/9) by 32 gives 1/18. -/
theorem contractionConstants : 16 * 18 = 32 * 9 := by decide
#print axioms contractionConstants

/-- The integer comparisons in the pressure-insertion bound at B = 1024
    and side at least 2^39. The sine and exponential estimates are analytic. -/
theorem namedCutoffConstants :
    2 + 12 * 1024 = 12290 ∧ 12290 < 2 ^ 14 ∧
    18 * 3 < 2 ^ 6 ∧ 1 + 6 * 1024 < 2 ^ 13 ∧
    3 * 4 ^ 3 * 2 < 8 * 2 ^ 6 ∧ 2 * 6 + 3 * 13 < 2 * 26 ∧
    2 * (39 - 2) = 74 ∧ 73 = 66 + 7 ∧ 1 + 4 * 26 + 1 < 2 ^ 7 := by decide
#print axioms namedCutoffConstants

/-- After using pi < 4 and log 2 < 1, these bounds give cap mass
    above 2^(-16) and mean plaquette trace above 3/4 at B = 1024. -/
theorem seamCapConstants :
    8 * 2 ^ 16 > 3 * 4 ^ 3 * 8 ^ 3 ∧ 32 * 8 < 3 * 1024 := by decide
#print axioms seamCapConstants

end WeakDirect
