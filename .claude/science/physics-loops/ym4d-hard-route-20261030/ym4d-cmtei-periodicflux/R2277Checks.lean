/- Finite algebra and budget checks for FINISH row 2277. -/
namespace R2277

structure Quaternion where
  re : Int
  i : Int
  j : Int
  k : Int
  deriving DecidableEq

def mul (a b : Quaternion) : Quaternion :=
  ⟨a.re * b.re - a.i * b.i - a.j * b.j - a.k * b.k,
   a.re * b.i + a.i * b.re + a.j * b.k - a.k * b.j,
   a.re * b.j - a.i * b.k + a.j * b.re + a.k * b.i,
   a.re * b.k + a.i * b.j - a.j * b.i + a.k * b.re⟩

def conj (a : Quaternion) : Quaternion := ⟨a.re, -a.i, -a.j, -a.k⟩
def qi : Quaternion := ⟨0, 1, 0, 0⟩
def qj : Quaternion := ⟨0, 0, 1, 0⟩

theorem twistCommutator :
    mul (mul (mul qi qj) (conj qi)) (conj qj) = ⟨-1, 0, 0, 0⟩ := by decide
#print axioms twistCommutator

-- Integer bounds after using sin(pi/16) >= 1/8, pi < 4, and log 2 < 1.
theorem namedPinWitness :
    8 ^ 4 * 8 * 4 ^ 8 * 4 ^ 8 = 2 ^ 47 ∧
    32 * ((6 * 4 - 3) * 4 ^ 3) < 2 ^ 16 ∧
    8 * ((4 * 4 - 3) * 4 ^ 3) * 194 * 2 ^ 47 < 2 ^ 68 ∧
    648 * 4 ^ 3 * 4 ^ 6 < 2 ^ 28 ∧
    12 * 4 ^ 4 * 28 < 5 * 2 ^ 68 := by decide
#print axioms namedPinWitness

def hit (b : Bool) : Nat := if b then 1 else 0

theorem chargeUnion :
    ∀ x y z : Bool, hit (x || y || z) ≤ hit x + hit y + hit z := by decide
#print axioms chargeUnion

-- Cross-multiplied strict bound on (1 + 1/7688)(1 + 1/6000) - 1.
theorem splitBudget :
    (7689 * 6001 - 7688 * 6000) * 10000 < 3 * 7688 * 6000 := by decide
#print axioms splitBudget

-- The four-shape small-coupling bound at the smallest stated D, namely 3.
theorem activationBudget : 6001 * (12 * 9) < 2 * 8 ^ 9 := by decide
#print axioms activationBudget

end R2277
