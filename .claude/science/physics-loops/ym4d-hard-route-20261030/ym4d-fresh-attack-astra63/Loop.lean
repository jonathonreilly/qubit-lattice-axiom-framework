import Std
/- FINISH 2453. Pairs of natural numbers represent nonnegative fractions.
   Positive denominators, without reduction. All comparisons are of products. -/
structure Fr where
  n : Nat
  d : Nat

def q (n d : Nat) : Fr := ⟨n,d⟩
instance (n : Nat) : OfNat Fr n := ⟨q n 1⟩
instance : Add Fr := ⟨fun a b => ⟨a.n*b.d+b.n*a.d, a.d*b.d⟩⟩
instance : Mul Fr := ⟨fun a b => ⟨a.n*b.n, a.d*b.d⟩⟩
instance : Div Fr := ⟨fun a b => ⟨a.n*b.d, a.d*b.n⟩⟩
instance : Pow Fr Nat := ⟨fun a k => ⟨a.n^k,a.d^k⟩⟩
def ltf (a b : Fr) : Bool := (0 < a.d) && (0 < b.d) && (a.n*b.d < b.n*a.d)

-- Neighbors of the four moving edges in a four-dimensional lattice.
def n : Fr := 4 * (2 * 3 / 1)   -- total incidences
def others : Fr := 4 * 5
theorem loopLower : ltf ((q 7 10)^2) (q 1 2) := by decide
#print axioms loopLower
theorem loopUpper : ltf (q 1 2) ((q 3 4)^2) := by decide
#print axioms loopUpper
theorem loopDent : ltf (others * q 3 4) ((4 : Fr)^2) := by decide
#print axioms loopDent
theorem loopCost : ltf (2 + others * q 3 10) 9 := by decide
#print axioms loopCost
theorem loopCopies : ltf (9 * 11 * 8 / (24 * (3 : Fr)^2)) 4 := by decide
#print axioms loopCopies
