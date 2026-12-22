namespace Repair2182.Patches

def rho : Rat := 687/1000
def gammaNum : Nat := 144
def gammaDen : Nat := 169
def opposite : Rat := 617/1000
def adjacent : Rat := 964/1000
def rankLoss : Rat := 554/1000
def z : Rat := 421/2000
def biasMax (w : Rat) := (1+w^6)/((1+w^2)*(1+w^4))
def two (p : Rat) := p^2+(1-p)^2

theorem retention :
    (1/2 : Rat)^gammaNum ≤ rankLoss^gammaDen ∧
    (12 : Nat)^2 = gammaNum ∧ 13^2 = gammaDen := by decide +kernel
#print axioms retention

theorem adjacentRuns :
    (1/2 : Rat) ≤ biasMax z ∧ biasMax z < 1 ∧
    (biasMax z)^gammaNum ≤ adjacent^gammaDen ∧
    (two (biasMax z))^gammaNum ≤ adjacent^(2*gammaDen) := by decide +kernel
#print axioms adjacentRuns

theorem repeatedRuns :
    rankLoss ≤ opposite ∧ rankLoss*rho ≤ opposite^2 ∧
    rankLoss^2*rho ≤ (opposite*adjacent)^2 ∧
    rho^3 ≤ opposite^2 ∧ rho ≤ adjacent ∧
    (2/3 : Rat)*(1+(17/20 : Rat)^2/24) ≤ rho ∧ rho < 1 := by decide +kernel
#print axioms repeatedRuns

def squareMass (w : Rat) :=
  (2*(w+w^3)*adjacent + 2*w^2*opposite + 2*w^4)/(1-w^4)

def parallelPrefix (w : Rat) := 1+2*w/(1-w)
def between (w : Rat) := 1+4*w/(1-w)
def rowSum (w : Rat) :=
  parallelPrefix w + 2*(parallelPrefix w)^2*squareMass w /
    (1-squareMass w * between w)

theorem green :
    0 < z ∧ z < 1 ∧ 0 < squareMass z ∧
    squareMass z * between z < 999/1000 ∧ rowSum z < 2100 := by decide +kernel
#print axioms green

def x : Rat := 21/100
def child : Rat := 1/10000
def dust : Rat := 1/250000000
def packedZ : Rat := z*(1-child)^8

theorem connectedTrees :
    0 < dust ∧ dust < 1 ∧ 0 < child ∧ child < 1 ∧
    48*z*2100*dust < child ∧ x < packedZ := by decide +kernel
#print axioms connectedTrees

def eta : Rat := 9999/10000

theorem sparseSectors :
    (x*(10013/10000 : Rat) < eta*packedZ) ∧
    ((209/1000 : Rat)*(10059/10000 : Rat) < eta*packedZ) ∧
    (10013 : Nat)^1024*2 > 7*10000^1024 ∧
    (10059 : Nat)^256 > 4*10000^256 ∧
    (7/2 : Rat)^16 > 1/dust ∧ (4 : Rat)^16 > 1/dust ∧
    (1/eta)^1000 > 11/10 ∧ (11/10 : Rat)^15 > 4 := by decide +kernel
#print axioms sparseSectors

end Repair2182.Patches
