import PlanarProfile

/- Closed rational comparisons for the sharper leaf price in sections 2.2–2.3. -/
namespace LeafBounds
open PlanarEdge PlanarProfile
set_option autoImplicit false
set_option Elab.async false
set_option maxHeartbeats 0
set_option maxRecDepth 32768

def topB := q 21 40
def bottomB := q 519 1000
def smallS := q 515 1000
def D := q 1051 100000
def shortD := q 467 100000
def target (n : Nat) := q ([9975,10011,10047][n-1]?.getD 0) 10000
def extra (n : Nat) : Q :=
  let e := sq topB*q n 1*D/(4*(1-q n 1*D))
  q ((e.n*100000+e.d-1)/e.d) 100000

def elementary : Bool :=
  le (defect topB) D && le (small topB) shortD &&
  le (topB+q 3 4+topB/4) (q 141 100) && lt (25*sq topB) 8 &&
  le (q 14 1000*q 27 100) (q 7 1000*sq (q 3 4)) &&
  le (q 94 100) (1/(1+(1+sq topB)/24))

def unscaled (n : Nat) : Bool :=
  let A := price (q n 1) D 0
  let v := A*price 1 shortD (extra n)
  let cap := target n
  le (q 986 1000*A*price 1 D (extra n)) cap && le (q 986 1000*v) cap &&
  le (sq (smallS/bottomB)*v) cap

def quadratic (n : Nat) (hiK : Bool) (l u : Q) : Bool :=
  let k := if hiK then q 141 100 else q 1 2
  let pen := if hiK then q 658 100000 else 0
  let y := q (if hiK then 16322 else 14737) 100000
  let rr := q (if hiK then 24136 else 21022) 100000
  let T := q n 1*D+sq u*sq topB/96
  let cy := y/(1-T)
  let cr := rr/(1-T)
  let gamma := (q 7 90+q 1 4)/(1-T/4)
  let inv := 1/(24+q 3 2*(sq u+sq topB))
  let lin := 16*cy*topB/(48+6*(sq l+sq smallS))
  let loss := gamma*sq topB/96+cr*topB*(u+topB)/24
  let curve := inv-loss
  let point := hi l (lo u (lin/(2*curve)))
  le T (q 1 16) &&
  le (2+q 3 5*sq k) (sq y*96*(1+sq k/8)) &&
  le (q 1 8+3*sq k/64) (sq rr*3*(1+sq k/8)) && lt loss inv &&
  le (1+gamma*q n 1*D+lin*point) (target n+inv*sq smallS+pen+curve*sq point)

def checks (n : Nat) : Bool :=
  unscaled n && [false,true].all fun h =>
    quadratic n h 0 (q 45 100) && quadratic n h (q 45 100) (q 75 100) &&
    quadratic n h (q 75 100) 1

theorem curvatureAndScales : elementary = true := by decide +kernel
theorem twoLeaves : checks 1 = true := by decide +kernel
theorem threeLeaves : checks 2 = true := by decide +kernel
theorem fourLeaves : checks 3 = true := by decide +kernel
#print axioms curvatureAndScales
#print axioms twoLeaves
#print axioms threeLeaves
#print axioms fourLeaves
end LeafBounds
