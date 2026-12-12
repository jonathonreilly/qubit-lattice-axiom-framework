import Counts
import Coarse
import Prices
import ShortMarks
namespace E85Price
open E85
set_option maxRecDepth 100000
set_option maxHeartbeats 0

def cyclicLower (kind j : Nat) :=
  (if j % (if kind==1 then 4 else 2) == 0 then 4 else 0) +
  (if j%3 == 0 then (if kind==0 || j%6==0 then 168 else 24) else 0)

def discarded (kind i : Nat) := 4*(List.range (i-2)).foldl (fun s k =>
  let j := k+2
  s+5^(i-j-1)*cyclicLower kind j) 0

def ray (kind i : Nat) : Rat :=
  let raw := pathsO[2*i]! - discarded 0 i
  let o := if i ≤ 11 then min raw (Walk45.ordinary i) else raw
  let m := min o (pathsM[2*i]! - discarded 1 i)
  (if kind == 0 then o else if kind == 1 then
    (if i ≤ 10 then min m (Walk45.zeroCount i) else m)
    else min o (pathsC[2*i]! - discarded 2 i) : Nat)

def sumI (lo hi : Nat) (f : Nat → Rat) : Rat :=
  (List.range (hi-lo)).foldl (fun acc k => acc+f (lo+k)) 0

def wind (i : Nat) : Rat := if 2*i < 26 then 0 else
  240*(8:Rat)^(2*i)*(4/25:Rat)^26

def paired (kind r : Nat) := 6*(5:Rat)^r+5*wind r+
  16*sumI 2 r (fun i => (r-i:Nat)*(5:Rat)^(r-i-1)*ray kind i)

def finite (kind i : Nat) := min (ray kind i + wind i) (paired kind i)

def trial : Rat := 199876962/1000000000
def beta : Rat := 808825368/1000000000
def charge : Rat := 4700771602/1000000000000
def rho : Rat := 687/1000
def q : Rat := 137/100
def t : Rat := 1-(21/1000:Rat)/(q+1/(1-rho))
def w : Rat := 25*trial^2
def T := sumI 0 5 (fun i => w^i) + w^5/(1-w*t^2)
def mon (i : Nat) := trial^(2*i)
def tail (kind r : Nat) := paired kind r * mon r * T
def atDepth (kind r : Nat) :=
  2*(sumI 2 r (fun i => finite kind i * mon i)+tail kind r)

def U := atDepth 0 29 - 48*mon 3
def Z := atDepth 1 24
def C := min U (atDepth 2 24 - 48*mon 3)
def H := 4*(sumI 4 11 (fun i => (Walk45.peakCount i : Rat)*mon i) +
  sumI 11 24 (fun i => paired 1 i*mon i)+tail 1 24)
def J := min U (2*(sumI 2 24 (fun i =>
    min (finite 0 i - (if i==3 then 24 else 0)) (paired 2 i) * mon i) + tail 2 24))
def P := Z + U*(H+32*mon 3)/(1-2*U) +
  (4*mon 2-32*mon 3)*(C+2*U*J/(1-2*U))

def besselUpper (b : Rat) := ([4,3,2,1] : List Rat).foldl
  (fun v j => b/(2*(j+1)+b*v)) (b/12)
def kappa : Rat := 2+7*(1+rho)/10
def expLower (y : Rat) := 1-y+y^2/2-y^3/6

theorem countRanges :
  (coverO.cells,coverO.phases,coverO.last) = (1024,1,56) ∧
  (coverM.cells,coverM.phases,coverM.last) = (256,2,46) ∧
  (coverC.cells,coverC.phases,coverC.last) = (128,1,46) ∧
  coverM.labels.size = 64 ∧ coverC.labels.size = 32 ∧
  coverM.labels.all (· < 256) = true ∧ coverC.labels.all (· < 16) = true ∧
  pathsO.size = 57 ∧ pathsM.size = 47 ∧ pathsC.size = 47 ∧
  [pathsO,pathsM,pathsC].all (fun a => a.all (· < bias)) = true ∧
  6*5^55 < bias := by decide +kernel
#print axioms countRanges

theorem tailSubtractions :
  (List.range 27).all (fun j => discarded 0 (j+2) ≤ pathsO[2*(j+2)]!) = true ∧
  (List.range 22).all (fun j => discarded 1 (j+2) ≤ pathsM[2*(j+2)]! &&
    discarded 2 (j+2) ≤ pathsC[2*(j+2)]!) = true := by decide +kernel
#print axioms tailSubtractions

theorem tilt :
    (25/4:Rat)+4/25+2 < 8+5/8 ∧
    (2:Rat)+2*(5/2+2/5)/(9/10) < 8+5/8 ∧
    (6:Rat)+(5/2+2/5)*(9/10) < 8+5/8 ∧
    (2/5:Rat) < 2*(1-(25/4)/8) ∧ (2/5:Rat) < (9/10)*(1-1/8) ∧
    (2/5:Rat) < 1-2/8 ∧ (2/5:Rat) < 9/10-(5/2)/8 ∧
    (2/5:Rat) < 1-(9/10)*(5/2)/8 := by decide +kernel
#print axioms tilt

theorem admissible :
    800053/1000000 < beta ∧ beta ≤ 17/20 ∧
    (2/3:Rat)*(1+(17/20:Rat)^2/24) ≤ rho ∧ rho < 1 ∧
    0 < t ∧ t < 1 ∧ 0 < trial ∧ 8*trial^2 < 1 ∧
    w*t^2 < 1 ∧ 0 < 1-2*U ∧ 0 < trial^14 ∧ trial^14 < charge := by
  decide +kernel
#print axioms admissible

theorem planted : P+trial^14 < charge := by decide +kernel
#print axioms planted
theorem bareFugacity : 0 < kappa*charge ∧ kappa*charge < 1 ∧
    besselUpper beta < trial*expLower (kappa*charge) := by decide +kernel
#print axioms bareFugacity

theorem strictMargins :
    0 < C ∧ 0 < J ∧ 0 < H ∧ 0 < Z ∧ 0 < U ∧ 2*U < 295/1000 ∧
    P+trial^14+1/10^12 < charge ∧
    besselUpper beta+3/10^11 < trial*expLower (kappa*charge) := by decide +kernel
#print axioms strictMargins

def enlargedX : Rat := 99/500
def eta : Rat := 999/1000
def h : Rat := (21/100)/(enlargedX*eta)
def rawOrdinary := 2*(sumI 2 12 (fun i => (Walk45.ordinary i : Rat)*enlargedX^(2*i)) +
  (Walk45.collision 12 Walk45.ordinary : Rat)*enlargedX^24/(1-25*enlargedX^2))

theorem blockEnlargement : 25*enlargedX^2 < 1 ∧ rawOrdinary < 1/7 ∧
    1 < h ∧ h^18 < 3 ∧ h^6*(25/36) < 1 ∧
    h^25*((2/3:Rat)*(1+(17/20:Rat)^2/24))^4 < 1 := by decide +kernel
#print axioms blockEnlargement

theorem cycleWeight : (23/24:Rat)^13 < (5/6:Rat)^3 ∧
    4*(21/100:Rat)^18 < ((23/100:Rat)*eta)^18 ∧
    (2:Rat) < 1+1000/999 ∧ ((3:Rat)+6*(23/100))/2^15 < 1/5000 := by
  decide +kernel
#print axioms cycleWeight

def pieceX : Rat := 228/1000
def child : Rat := 1/1000
def pieceFactor : Rat := 1/2000
def walkRoot : Rat := 10801/10000
def defectRoot : Rat := 10041/10000

theorem defectBudget :
    pieceX ≤ (23/100:Rat)*(1-child)^4 ∧
    pieceFactor*(6*(23/100:Rat)+6*(23/100:Rat)^2) < child ∧
    1 < walkRoot ∧ 4 < walkRoot^18 ∧ 1 < defectRoot ∧
    4*(25/24:Rat) < pieceFactor^2*defectRoot^4096 ∧
    (21/100:Rat)*walkRoot*defectRoot < eta*pieceX ∧
    ((3:Rat)+6*(23/100)+child)/2^15 < 1/5000 := by decide +kernel
#print axioms defectBudget

theorem middleAtTarget : 5*t*(2040/9889:Rat) > 1 ∧
    (17/20:Rat)/(4*(1+(17/20:Rat)^2/24)) = 2040/9889 := by decide +kernel
#print axioms middleAtTarget

end E85Price
