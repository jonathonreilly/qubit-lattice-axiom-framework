import Endpoint
import Patches

namespace WalkRepair2186.Sector
open E85Price
set_option maxRecDepth 100000
set_option maxHeartbeats 0

def axes := [0,1,2,3]
def colour (v j : Nat) := axes.foldl (fun c k =>
  if v.testBit k then c ^^^ (#[0,2,3,1] : Array Nat)[j ^^^ k]! else c) j
def selected (v j : Nat) : Bool := decide (colour v j < 2)
def other (v j : Nat) := (axes.find? (fun i => i != j && selected v i)).getD 4
def shift (v i : Nat) := v ^^^ (1 <<< i)
def centres (s j : Nat) := axes.filter (fun i =>
  i != j && selected (shift s i) j && selected (shift s i) i)

def geometry (v j : Nat) :=
  if selected v j then
    let i := other v j
    let s := shift v i
    let t := shift s j
    let k := (centres t j).head!
    let b := shift t k
    i < 4 && k < 4 && i != k && !selected s j && !selected t j &&
      centres s j == [i] && centres t j == [k] &&
      selected b j && other b j == k && b != v &&
      shift (shift (shift b k) j) i == v
  else
    !selected (shift v j) j && (centres v j).length == 1

theorem typePairs : (List.range 16).all (fun v =>
    (axes.filter (selected v)).length == 2 && axes.all (geometry v)) = true := by decide
#print axioms typePairs

def z : Rat := 21125/100000
def rho : Rat := 687/1000
def A : Rat := 6021/10000
def B : Rat := 9601/10000
def loss : Rat := 5274/10000
def p (v : Rat) := Repair2182.Patches.biasMax v
def twice (v : Rat) := v^2+(1-v)^2
def sq (v : Rat) := (2*B*(v+v^3)+2*A*v^2+2*v^4)/(1-v^4)
def denom (v : Rat) := 1-sq v*(1+4*v/(1-v))
def green (v : Rat) := let j := 1+2*v/(1-v); j+2*j^2*sq v/denom v

abbrev biasOK (v : Rat) := (1/2 : Rat) ≤ p v ∧ p v < 1 ∧
  (p v)^12 ≤ B^13 ∧ (twice (p v))^12 ≤ B^26

theorem discount : (1/2 : Rat)^12 ≤ loss^13 ∧ loss ≤ A ∧ loss*rho ≤ A^2 ∧
    loss^2*rho ≤ (A*B)^2 ∧ rho^3 ≤ A^2 ∧ rho ≤ B ∧
    (2/3 : Rat)*(1+(17/20 : Rat)^2/24) ≤ rho ∧ rho < 1 ∧
    biasOK z ∧ 0 < denom z ∧ green z < 3200 := by decide +kernel
#print axioms discount

def vertex (j : Nat) : Rat := (E85.pathsO[2*j]! : Rat) + wind j
def L14 := 6*(5:Rat)^13+vertex 14+4*sumI 1 14 (fun k => (5:Rat)^(k-1)*vertex (14-k))
def closed (v : Rat) :=
  8*sumI 2 15 (fun i => finite 0 i*v^(2*i)) + 48*v*v^28*L14*green v
def child : Rat := 1/30000
def dust : Rat := 1/4000000
def plantedZ := z*(1-child)^8
def eta : Rat := 99975/100000

theorem treePrice : 0 < child ∧ child < 1 ∧ 0 < dust ∧ dust < 1 ∧
    0 < plantedZ ∧ closed z*dust < child ∧ 0 < eta ∧ eta < 1 := by decide +kernel
#print axioms treePrice

theorem density : (21/100 : Rat)*(100542/100000) < eta*plantedZ ∧
    (100542/100000 : Rat)^2820 > 1/dust ∧
    (1/eta)^1000 > 127/100 ∧ (127/100 : Rat)^15 > child*1000000 := by decide +kernel
#print axioms density

theorem residualRoom : (43/1000000 : Rat) <
    1/5000 - (3+6*(23/100)+1/1000)/2^15 - 1/1000000 - 1/45000 := by decide +kernel
#print axioms residualRoom

end WalkRepair2186.Sector
