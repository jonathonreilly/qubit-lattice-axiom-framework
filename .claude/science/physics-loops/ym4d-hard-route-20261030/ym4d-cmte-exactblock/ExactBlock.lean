import Init

namespace ExactBlock

def Mask : Nat → Type
  | 0 => Unit
  | n + 1 => Bool × Mask n

/-- Evaluate the sum over all submasks of the given mask. -/
def subsetSum {α : Type} (add : α → α → α) :
    (n : Nat) → (Mask n → α) → Mask n → α
  | 0, f, x => f x
  | n + 1, f, (false, x) => subsetSum add n (fun y => f (false, y)) x
  | n + 1, f, (true, x) =>
    add (subsetSum add n (fun y => f (false, y)) x)
        (subsetSum add n (fun y => f (true, y)) x)

/-- Take the alternating finite differences at the active coordinates. -/
def differences {α : Type} (sub : α → α → α) :
    (n : Nat) → (Mask n → α) → Mask n → α
  | 0, f, x => f x
  | n + 1, f, (false, x) => differences sub n (fun y => f (false, y)) x
  | n + 1, f, (true, x) =>
    differences sub n (fun y => sub (f (true, y)) (f (false, y))) x

theorem recoverMaskedValue {α : Type} (add sub : α → α → α)
    (undo : ∀ x y, add x (sub y x) = y) :
    ∀ n (f : Mask n → α) (x : Mask n), subsetSum add n (differences sub n f) x = f x
  | 0, _, _ => rfl
  | n + 1, f, (false, x) =>
    recoverMaskedValue add sub undo n (fun y => f (false, y)) x
  | n + 1, f, (true, x) =>
    let low := fun (y : Mask n) => f (false, y)
    let delta := fun (y : Mask n) => sub (f (true, y)) (low y)
    let hl := recoverMaskedValue add sub undo n low x
    let hd := recoverMaskedValue add sub undo n delta x
    (congrArg (fun t => add t (subsetSum add n (differences sub n delta) x)) hl).trans
      ((congrArg (add (low x)) hd).trans (undo (low x) (f (true, x))))
#print axioms recoverMaskedValue

/-- Sum over the two choices at each time pair, with a specified empty word. -/
def binaryMass {α : Type} (add mul : α → α → α) (one a b : α) : Nat → α
  | 0 => one
  | n + 1 => add (mul a (binaryMass add mul one a b n))
                 (mul b (binaryMass add mul one a b n))

def leftPower {α : Type} (mul : α → α → α) (one x : α) : Nat → α
  | 0 => one
  | n + 1 => mul x (leftPower mul one x n)

/-- This is the enumeration of words after their two one-pair weights are known.
It assumes precisely the distributive law used in the recursion. -/
theorem sumWords {α : Type} (add mul : α → α → α) (one a b : α)
    (dist : ∀ x, add (mul a x) (mul b x) = mul (add a b) x) :
    ∀ n, binaryMass add mul one a b n = leftPower mul one (add a b) n
  | 0 => rfl
  | n + 1 =>
    (dist (binaryMass add mul one a b n)).trans
      (congrArg (mul (add a b)) (sumWords add mul one a b dist n))
#print axioms sumWords

theorem census : 4 * 3 = 12 ∧ 4 * 3 / 2 = 6 ∧ 4 * 2 = 8 ∧ 4 * 4 = 16 := by
  decide
#print axioms census

theorem calibrationMargin : 2 * 11 < 3 * 3 ^ 2 ∧ 3 * 4 ^ 2 < 6 * 11 := by decide
#print axioms calibrationMargin

theorem coexistenceMargin : 71 ^ 2 = 5041 ∧ 71 + 1 < 81 ∧ 4 ≤ 256 := by
  decide
#print axioms coexistenceMargin

end ExactBlock
