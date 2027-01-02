import Endpoint
import Patches

namespace WalkRepair2186
open E85Price
set_option maxRecDepth 100000
set_option maxHeartbeats 0

def beta : Rat := 813210/1000000
def x : Rat := 200118/1000000
def rho : Rat := (2/3)*(1+beta^2/24)
def b := x^14
def rLo := (beta/4)/(1+beta^2/24)
def h := 4*rLo^6
def ws := h+rho*4*x^6
def wu := h+4*x^6
def t := 1-(22417/1000000 : Rat)/(1023/1000+1/(1-rho))
def w := 25*x^2
def q := w*t^2
def front := sumI 0 5 (fun j => w^j)
def allTime := front+w^5/(1-q)
def beforeTime (k : Nat) := front+w^5*(1-q^(k-5))/(1-q)

def vertex (j : Nat) : Rat := (E85.pathsO[2*j]! : Rat)+wind j
def prefixCap (d : Nat) : Rat :=
  6*(5:Rat)^(d-1)+vertex d+
  4*sumI 1 d (fun k => (5:Rat)^(k-1)*vertex (d-k))

def z : Rat := 2101/10000
def markHigh := 6*z*z^28*prefixCap 14*489
def markedTail := paired 1 24*x^48*beforeTime 106+markHigh*(x/z)^260
def atom (k i : Nat) := finite k i*x^(2*i)
def tail (k n : Nat) := paired k n*x^(2*n)*allTime
def raw (k n : Nat) := 2*(sumI 2 n (atom k)+tail k n)
def U := raw 0 29-48*x^6
def C := min U (raw 2 24-48*x^6)
def J := min U (2*(sumI 2 24 (fun i =>
  min (finite 0 i-(if i==3 then 24 else 0)) (paired 2 i)*x^(2*i))+tail 2 24))
def H := 4*(sumI 4 11 (fun i => (Walk45.peakCount i : Rat)*x^(2*i))+
  sumI 11 24 (fun i => paired 1 i*x^(2*i))+markedTail)
def Z := 2*(sumI 2 24 (atom 1)+markedTail)
def pairSaving := 32*(1-rho^4)*x^8+1152*(1-rho^6)*x^12
def P := Z+U*(H+32*x^6)/(1-2*U)+(4*x^4-32*x^6)*(C+2*U*J/(1-2*U))-pairSaving
def c : Rat := 47074/10000000
def Y := (2+7*(1+rho)/10)*c-49*ws/10-77*wu/20

theorem physicalFlat : 0 < rho ∧ rho < 1 ∧
    32*rho^4*x^8 < 32*x^8 ∧ 0 < pairSaving := by decide +kernel
#print axioms physicalFlat

theorem smoothed : (1:Rat)/2 ≤ Repair2182.Patches.biasMax z ∧
    Repair2182.Patches.biasMax z < 1 ∧
    (Repair2182.Patches.biasMax z)^144 ≤ Repair2182.Patches.adjacent^169 ∧
    (Repair2182.Patches.two (Repair2182.Patches.biasMax z))^144 ≤ Repair2182.Patches.adjacent^338 ∧
    Repair2182.Patches.squareMass z * Repair2182.Patches.between z < 1 ∧
    Repair2182.Patches.rowSum z < 489 ∧
    0 < markHigh ∧ markHigh < 211/100 ∧ 48+2*106=260 := by decide +kernel
#print axioms smoothed

theorem interval : 812812054/1000000000 < beta ∧ beta < 17/20 ∧
    0 < x ∧ x < z ∧ 8*x^2 < 1 ∧ rho ≤ Repair2182.Patches.rho ∧
    0 < t ∧ t < 1 ∧ 0 < q ∧ q < 1 ∧ 0 < U ∧ 2*U < 1 := by decide +kernel
#print axioms interval

theorem footprint : 0 < h ∧ 12*h+b < c ∧ wu/2 < ws ∧ ws ≤ wu ∧
    0 < (1+rho)*c-7*ws-wu/2 ∧ 0 < 2*c-15*wu/2 ∧ 0 < Y ∧ Y < 1 := by decide +kernel
#print axioms footprint

theorem planted : P+b < c := by decide +kernel
#print axioms planted

theorem bessel : besselUpper beta < x*expLower Y := by decide +kernel
#print axioms bessel

end WalkRepair2186
