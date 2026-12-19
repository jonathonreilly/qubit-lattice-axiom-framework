import Init

set_option autoImplicit false

namespace UVFix

/-- One level in every expanded pressure interval gives one choice for a whole radius. -/
theorem levelAlternative (α : Type) (le : α → α → Prop)
    (transitive : ∀ (x y z : α), le x y → le y z → le x z)
    (total : ∀ (x y : α), le x y ∨ le y x)
    (eligible : Nat → Prop) (lower upper : Nat → α) (pressureLevel threshold : α)
    (contains : ∀ (j : Nat), eligible j → le (lower j) pressureLevel ∧ le pressureLevel (upper j)) :
    (∀ (j : Nat), eligible j → le threshold (upper j)) ∨
    (∀ (j : Nat), eligible j → le (lower j) threshold) := by
  cases total threshold pressureLevel with
  | inl h =>
    exact Or.inl (fun (j : Nat) (hj : eligible j) =>
      transitive threshold pressureLevel (upper j) h (contains j hj).2)
  | inr h =>
    exact Or.inr (fun (j : Nat) (hj : eligible j) =>
      transitive (lower j) pressureLevel threshold (contains j hj).1 h)

/-- Multiples of an eighth of the interval tolerance in the two sign tests. -/
theorem splitMargins (e c x y xHat yHat : Int)
    (hx : c ≤ x + 8 * e) (hy : y ≤ c + 8 * e)
    (hxHat : x ≤ xHat + e) (hyHat : yHat ≤ y + e) :
    (50 * e ≤ c → 41 * e ≤ xHat) ∧ (c ≤ 50 * e → yHat ≤ 59 * e) := by
  constructor <;> intro h <;> omega

/-- The below-threshold exit decides the sign for this radius at every later witness. -/
theorem frozenSide (eligible innerTest outerTest passes : Nat → Nat → Prop)
    (outerSide : Nat → Nat)
    (choiceAtRadius : ∀ (u : Nat),
      (∀ (j : Nat), eligible j u → innerTest j u) ∨
      (∀ (j : Nat), eligible j u → outerTest j u))
    (consume : ∀ (j u : Nat), outerTest j u → passes j (outerSide u))
    (base u : Nat) (tail : ∀ (j : Nat), base ≤ j → eligible j u)
    (exitBelow : ¬ innerTest base u) :
    ∀ (j : Nat), base ≤ j → passes j (outerSide u) := by
  cases choiceAtRadius u with
  | inl high =>
    exact False.elim (exitBelow (high base (tail base (Nat.le_refl base))))
  | inr low =>
    exact fun (j : Nat) (hj : base ≤ j) => consume j u (low j (tail j hj))

/-- A tail at the frozen side meets every requested lower bound on the witness index. -/
theorem frequentAtSide (passes : Nat → Nat → Prop) (base side : Nat)
    (tail : ∀ (j : Nat), base ≤ j → passes j side) :
    ∀ (startIndex : Nat), ∃ (j : Nat), startIndex ≤ j ∧ passes j side := by
  intro startIndex
  exact ⟨base + startIndex, by omega, tail (base + startIndex) (by omega)⟩

#print axioms levelAlternative
#print axioms splitMargins
#print axioms frozenSide
#print axioms frequentAtSide

end UVFix
