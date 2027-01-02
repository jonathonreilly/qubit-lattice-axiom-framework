import Endpoint
import Patches
import Pending
namespace Repair2182.Endpoint

set_option maxRecDepth 100000
set_option maxHeartbeats 0

def x : Rat := 200071898/1000000000
def beta : Rat := 812812054/1000000000
def c : Rat := 4783242978/1000000000000
def rho : Rat := 68502/100000
def t : Rat := 1-(22417/1000000 : Rat)/(1023/1000+1/(1-rho))
def w := 25*x^2
def q := w*t^2
def base := E85Price.sumI 0 5 (fun j => w^j)
def timeSum := base+w^5/(1-q)
def truncTime (n : Nat) := base+w^5*(1-q^(n-5))/(1-q)
def mon (i : Nat) := x^(2*i)
def fullTail (k r : Nat) := E85Price.paired k r * mon r * timeSum
def atDepth (k r : Nat) := 2*(E85Price.sumI 2 r (fun i =>
  E85Price.finite k i * mon i) + fullTail k r)

def z : Rat := 2101/10000
def markTail :=
  E85Price.paired 1 24 * mon 24 * truncTime 171 +
    6*z*489*(x/z)^(2*(24+171))
def U := atDepth 0 29-48*mon 3
def C := min U (atDepth 2 24-48*mon 3)
def J := min U (2*(E85Price.sumI 2 24 (fun i =>
  min (E85Price.finite 0 i-(if i==3 then 24 else 0)) (E85Price.paired 2 i)*mon i)
  +fullTail 2 24))
def H := 4*(E85Price.sumI 4 11 (fun i => (Walk45.peakCount i : Rat)*mon i) +
  E85Price.sumI 11 24 (fun i => E85Price.paired 1 i * mon i) + markTail)
def Z := 2*(E85Price.sumI 2 24 (fun i => E85Price.finite 1 i * mon i)+markTail)
def price := Z+U*(H+32*mon 3)/(1-2*U)+(4*mon 2-32*mon 3)*(C+2*U*J/(1-2*U))

def R := (beta/4)/(1+beta^2/24)
def h := 4*R^6
def ws := h+rho*4*x^6
def wu := h+4*x^6
def exponent := (2+7*(1+rho)/10)*c-49*ws/10-77*wu/20

theorem secondaryGreen :
    (1/2 : Rat) ≤ Patches.biasMax z ∧ Patches.biasMax z < 1 ∧
    (Patches.biasMax z)^144 ≤ Patches.adjacent^169 ∧
    (Patches.two (Patches.biasMax z))^144 ≤ Patches.adjacent^338 ∧
    Patches.squareMass z * Patches.between z < 1 ∧ Patches.rowSum z < 489 := by decide +kernel
#print axioms secondaryGreen

theorem domain :
    808825368/1000000000 < beta ∧ beta < 17/20 ∧
    beta-808825368/1000000000 = 3986686/1000000000 ∧
    (2/3 : Rat)*(1+beta^2/24) ≤ rho ∧ rho ≤ Patches.rho ∧
    0 < x ∧ x < z ∧ 8*x^2 < 1 ∧ 0 < t ∧ t < 1 ∧
    q < 1 ∧ 0 < U ∧ 2*U < 313/1000 := by decide +kernel
#print axioms domain

theorem cubeCases :
    (List.range 6).all (fun j =>
      3*(([3,5,6,8,9,9] : List Nat)[j]!-1) ≥ 4*(j+1) &&
      ([0,1,3,6,8,10] : List Nat)[j]! ≤ 2*j) = true ∧
    (List.range 5).all (fun j =>
      let d := j+2
      let pairs := d*(d-1)/2 - (d-3)
      4*pairs ≤ 4+11*j) = true := by decide
#print axioms cubeCases

theorem incidence :
    0 < h ∧ 12*h+x^14 < c ∧ wu/2 < ws ∧ ws ≤ wu ∧
    0 < (1+rho)*c-7*ws-wu/2 ∧ 0 < 2*c-15*wu/2 ∧
    0 < exponent ∧ exponent < 1 := by decide +kernel
#print axioms incidence

theorem planted : price+x^14 < c := by decide +kernel
#print axioms planted

theorem coupling :
    E85Price.besselUpper beta < x*E85Price.expLower exponent := by decide +kernel
#print axioms coupling

theorem poleAtTarget :
    (1/100 : Rat) < 5*t*(2040/9889)-1 := by decide +kernel
#print axioms poleAtTarget

end Repair2182.Endpoint
