import Ordinary
import Sector
import Windows

namespace WalkRepair2186.Strong
open E85Price WalkRepair2186.Ordinary

set_option maxRecDepth 100000
set_option maxHeartbeats 0

def beta : Rat := 816009490/1000000000
def x : Rat := 20065024/100000000
def c : Rat := 45458565/10000000000
def z : Rat := 2104/10000
def rho : Rat := (2/3)*(1+beta^2/24)
def b := x^14
def rLo := (beta/4)/(1+beta^2/24)
def h := 4*rLo^6
def ws := h+rho*4*x^6
def wu := h+4*x^6
def Y := (2+7*(1+rho)/10)*c-49*ws/10-77*wu/20

def t (bound : Rat) (i : Nat) := 1-Pending.prob i/(bound+1/(1-rho))
def w (v : Rat) := 25*v^2
def narrow : Rat := 1023/1000
def wide : Rat := 1607/1000
def q (v : Rat) := w v*(t wide 5)^2
def ramp (bound : Rat) (last j : Nat) :=
  (List.range (last+1)).foldl (fun acc i =>
    let m := 2*j-(4+2*i)
    acc*(t bound i)^(if i == last then m else min 2 m)) (1:Rat)
def front (v : Rat) := sumI 0 20 (fun j => (w v)^j*ramp narrow 3 j)
def tailStart (v : Rat) := (w v)^20*ramp wide 5 20
def middle := front x+tailStart x/(1-q x)

-- The finite sum at z is valid also above the infinite-middle pole.
def cut (v : Rat) := paired 1 24*v^48*(front v+tailStart v*(1-(q v)^73)/(1-q v))
def markHigh := 6*z^39*prefixCap 19*Sector.green z
def markedTail := cut x+(x/z)^234*(markHigh-cut z)
def U := ordinaryMass x middle-48*x^6
def tailC := paired 2 24*x^48*middle
def C := min U (2*(sumI 2 24 (fun i => min (finite 2 i) (coefficient i)*x^(2*i))+tailC)-48*x^6)
def J := min U (2*(sumI 2 24 (fun i =>
    min (coefficient i-(if i==3 then 24 else 0)) (paired 2 i)*x^(2*i))+tailC))
def H := 4*(sumI 4 11 (fun i => (Walk45.peakCount i : Rat)*x^(2*i))+
  sumI 11 24 (fun i => paired 1 i*x^(2*i))+markedTail)
def Z := 2*(sumI 2 24 (fun i => min (finite 1 i) (coefficient i)*x^(2*i))+markedTail)
def pairSaving := 32*(1-rho^4)*x^8+1152*(1-rho^6)*x^12
def knownSaving := 8*(1-rho^4)*x^8+(2240+336*(1-rho^6))*x^12
def P := Z+U*(H+32*x^6)/(1-2*U)+(4*x^4-32*x^6)*(C+2*U*J/(1-2*U))-pairSaving-knownSaving

theorem patch : Sector.biasOK z ∧ 0 < Sector.denom z ∧
    0 < markHigh ∧ markHigh < 944/1000 ∧ 39 ≤ 48 ∧ 48+2*(20+73)=234 ∧
    1 < q z ∧ 0 < markedTail := by decide +kernel
#print axioms patch

theorem interval : 812812054/1000000000 < beta ∧ beta < 17/20 ∧
    0 < x ∧ x < z ∧ 8*x^2 < 1 ∧ 0 < rho ∧ rho ≤ Sector.rho ∧
    0 < t wide 5 ∧ t wide 5 < 1 ∧ 0 < q x ∧ q x < 1 ∧ 0 < U ∧ 2*U < 1 := by decide +kernel
#print axioms interval

theorem footprint : 0 < h ∧ 12*h+b < c ∧ wu/2 < ws ∧ ws ≤ wu ∧
    0 < (1+rho)*c-7*ws-wu/2 ∧ 0 < 2*c-15*wu/2 ∧ 0 < Y ∧ Y < 1 := by decide +kernel
#print axioms footprint

theorem planted : 0 < pairSaving ∧ 0 < P ∧ P+b < c := by decide +kernel
#print axioms planted

theorem bessel : besselUpper beta < x*expLower Y := by decide +kernel
#print axioms bessel

theorem margins : P+b+1/1000000000 < c ∧ c-b-12*h > 16/10000 ∧
    besselUpper beta+1/2000000000 < x*expLower Y := by decide +kernel
#print axioms margins

theorem widePoleAtTarget :
    let rho85 : Rat := (2/3)*(1+(17/20 : Rat)^2/24)
    let t14 := 1-Pending.prob 5/(wide+1/(1-rho85))
    (102/100 : Rat) < 5*t14*(2040/9889) := by decide +kernel
#print axioms widePoleAtTarget

end WalkRepair2186.Strong
