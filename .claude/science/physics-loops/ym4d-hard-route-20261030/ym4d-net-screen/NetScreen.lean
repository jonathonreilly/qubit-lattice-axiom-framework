import Init

/- Optional finite checks for FINISH row 2064. The report proves the
   continuum limit, the signed trace, and the shell integration by hand. -/
namespace NetScreen

/-- Coefficients of a polynomial at orders zero through two. -/
structure Jet where
  value : Rat
  linear : Rat
  square : Rat
  deriving DecidableEq

def scalarJet (x : Rat) : Jet := ⟨x, 0, 0⟩
def epsilon : Jet := ⟨0, 1, 0⟩

instance : Add Jet where
  add := fun (a b : Jet) => ⟨a.value + b.value, a.linear + b.linear, a.square + b.square⟩

instance : Sub Jet where
  sub := fun (a b : Jet) => ⟨a.value - b.value, a.linear - b.linear, a.square - b.square⟩

instance : Mul Jet where
  mul := fun (a b : Jet) =>
    ⟨a.value * b.value,
     a.value * b.linear + a.linear * b.value,
     a.value * b.square + a.linear * b.linear + a.square * b.value⟩

def logHessian (x : Jet) : Rat :=
  2 * x.square / x.value - (x.linear / x.value)^2

def leftMass : Jet := ⟨2, -1, 1/4⟩
def rightMass : Jet := ⟨2, 1, 1/4⟩

/-- The six-term determinant of a symmetric three-by-three matrix. -/
def symDet (a b c ab ac bc : Jet) : Jet :=
  a*b*c + scalarJet 2*ab*ac*bc - a*bc*bc - b*ac*ac - c*ab*ab

def joinedDet (spin : Jet) : Jet :=
  symDet (leftMass + scalarJet 1) (rightMass + scalarJet 1)
    (scalarJet 4) (scalarJet (-1)) spin spin

def cutDet : Jet := leftMass * rightMass

/-- The Dirichlet coordinate is restored and the normal gauge row is sewn.
    The orbital and spin contributions have opposite signs. -/
theorem signedFiniteStep :
    cutDet = ⟨4, 0, 0⟩ ∧ joinedDet (scalarJet 0) = ⟨32, 0, 2⟩ ∧
    joinedDet epsilon = ⟨32, 0, -6⟩ ∧
    (logHessian cutDet - logHessian (joinedDet epsilon)) / 2 = 3/16 ∧
    (logHessian cutDet - logHessian (joinedDet (scalarJet 0))) / 2 = -1/16 := by
  decide +kernel

/-- A dilation of one integration coordinate carries its density. -/
theorem finiteDensity :
    let j : Jet := scalarJet 1 + epsilon
    let base : Jet := joinedDet epsilon
    logHessian (j*j*base) / 2 - logHessian j = logHessian base / 2 := by
  decide +kernel

/-- Fixed-p coefficient in units c_H/(π |p|²). -/
def sectorFactor (dimension : Nat) : Rat :=
  1 - ((dimension : Rat) - 2) / 24

theorem shellFactors :
    sectorFactor 4 = 11/12 ∧ sectorFactor 5 = 7/8 ∧
    sectorFactor 4 / 2 = 11/24 ∧
    (1 : Rat) - 2/3 = 1/3 ∧ 8 * sectorFactor 4 / 2 = 11/3 := by
  decide +kernel

theorem wallBudget :
    (4 * 21 + 3 * 121 : Nat) < 512 ∧
    (512/4 : Rat) = 128 ∧
    (4^4/7^4 : Rat) < 1/8 ∧
    (1/4 + 7/(8*6) : Rat) < 1/2 ∧
    (3/2/4 : Rat) = 3/8 ∧
    (3 * 24 / (16 * 11 * 2) : Rat) = 9/44 ∧
    (1 : Rat) - 9/44 = 35/44 ∧
    (35/44 : Rat) - 2/3 = 17/132 ∧
    (17/132 : Rat) - 1/132 = 4/33 := by
  decide +kernel

#print axioms signedFiniteStep
#print axioms finiteDensity
#print axioms shellFactors
#print axioms wallBudget

end NetScreen
