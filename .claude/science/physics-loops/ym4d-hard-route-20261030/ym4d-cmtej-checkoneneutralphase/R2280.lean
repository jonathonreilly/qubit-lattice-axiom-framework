import Std

/-! Finite Fourier coefficients for the three spatial centre flips.
    A flip and a character label are masks in Fin 8. -/

namespace R2280

abbrev Mask := Fin 8

def bitSign (e z : Mask) (i : Nat) : Int :=
  if e.val.testBit i && z.val.testBit i then -1 else 1

def chi (e z : Mask) : Int :=
  bitSign e z 0 * bitSign e z 1 * bitSign e z 2

def flipAdd (z w : Mask) : Mask :=
  ⟨(z.val ^^^ w.val) % 8, Nat.mod_lt _ (by decide)⟩

def sumMasks (f : Mask → Int) : Int :=
  ((List.finRange 8).map f).sum

set_option maxRecDepth 8000
set_option maxHeartbeats 1500000

theorem characterLaw : ∀ e z w : Mask, chi e (flipAdd z w) = chi e z * chi e w := by
  decide
#print axioms characterLaw

theorem characterOrthogonality : ∀ e f : Mask,
    sumMasks (fun z => chi e z * chi f z) = (if e = f then 8 else 0) := by
  decide
#print axioms characterOrthogonality

theorem resolutionOfIdentity : ∀ z : Mask,
    sumMasks (fun e => chi e z) = (if z = 0 then 8 else 0) := by
  decide
#print axioms resolutionOfIdentity

theorem neutralSigns : ∀ e z : Mask, chi 0 z = 1 ∧ chi e z ≤ chi 0 z := by
  decide
#print axioms neutralSigns

theorem strictWitness : ∀ e : Mask, e ≠ 0 → ∃ z : Mask, chi e z = -1 := by
  decide
#print axioms strictWitness

end R2280
