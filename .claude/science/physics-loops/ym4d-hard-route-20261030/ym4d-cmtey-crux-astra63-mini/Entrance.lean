import Init

namespace Entrance
set_option maxRecDepth 10000
set_option maxHeartbeats 2000000

-- Inputs of the two existing certificates. Counts are not regenerated here.
def b0 : Rat := 816009490/1000000000
def x : Rat := 20065024/100000000
def c0 : Rat := 45458565/10000000000
def t0 : Rat := 1+b0^2/24
def rho : Rat := 2*t0/3
def h : Rat := 4*((b0/4)/t0)^6
def f : Rat := 4*x^6
def p : Rat := 26315/1000000
def Q : Rat := 1607/1000
def t : Rat := 1-p/(Q+1/(1-rho))
def w : Rat := x*(1001/1000)
def hit : Rat := 4*t0*6*w*(1+Q*(1-rho))
def unmarked : Rat := hit/(rho*(1-5*w*t))

theorem stopped : 0 < rho ∧ rho < 1 ∧ 0 < t ∧ t < 1 ∧
    0 < x ∧ x < w ∧ 5*w*t < 1 ∧ hit < 15/2 ∧ unmarked < 10000 := by decide +kernel
#print axioms stopped

def C : Rat := 458/100000
def b : Rat := 1/100000
def g : Rat := 1/40000
def beta : Rat := 8165/10000
def r : Rat := 198682/1000000
def ws : Rat := h+rho*f
def wu : Rat := h+f
def s : Rat := (1+rho)*C-7*ws-wu/2
def u : Rat := 2*C-15*wu/2
def Y : Rat := (1/2+2/50)*s+u+4*wu
def hi (z : Rat) := z/(4+z^2/(6+z^2/8))
def lowExp (z : Rat) := 1-z+z^2/2-z^3/6

theorem caps : b0 < beta ∧ 0 < r ∧ hi beta < r ∧ beta/4 < r*t0 ∧
    h < 4*r^6 ∧ 0 < Y ∧ Y+g < 1 ∧ r < x*lowExp (Y+g) := by decide +kernel
#print axioms caps

def a : Rat := beta^2/4
def upper2 := beta^2/16*(1+(a/4)/(1-a/10))/(1+a/2+a^2/12)
theorem adjoint : 0 < a ∧ a < 1 ∧ upper2+1/2000 < r^2*t0 := by decide +kernel
#print axioms adjoint

theorem geometry : (2*50+1 : Nat)^4 + 2 < 1000000000/8 ∧
    (1/8 : Rat) + 50/1000000000 < 1/4 ∧ (50 : Nat) > 4 ∧
    (4 : Nat)*3 = 12 ∧ (2 : Nat)^4 = 16 := by decide +kernel
#print axioms geometry

theorem cells : (1 : Rat)/2 ≤ 1 ∧ (6 : Nat) ≤ 2*(4-1) ∧
    (12 : Nat)-4 ≤ 2*(5-1) ∧ (12 : Nat)-2 ≤ 2*(6-1) ∧
    ([(2,1),(3,3),(4,5),(5,8),(6,12)] : List (Nat × Nat)).all
      (fun z => 4*z.2 ≤ 4+11*(z.1-2)) = true := by decide +kernel
#print axioms cells

theorem footprint : 0 < h ∧ 12*h+b < C ∧ wu/2 < ws ∧ ws ≤ wu ∧
    0 < s ∧ s < 1 ∧ 0 < u ∧ (1+2/50)*s+u+15*wu/2+C < 1/40 := by decide +kernel
#print axioms footprint

theorem ordinary : 0 < 4*x^4-32*x^6 ∧ 1/500 < 32*x^6 ∧
    c0+40*x^8+3728*x^12 < 1/100 ∧ 1/(1+2*5 : Rat) = 1/11 ∧
    c0 < 4546/1000000 := by decide +kernel
#print axioms ordinary

def zeta : Rat := 1/10^14
def eta : Rat := 1/10^8
def mix : Rat := 2/10^6
theorem components : (1001/1000 : Rat) ≥ 1/(1-1/2000) ∧
    (15/4 : Rat)+1/40+1/10+10000*zeta < 4 ∧
    (16 : Rat)*4*8000*zeta < eta ∧ (1/11 : Rat) > eta ∧
    eta/(1/11-eta)^2 < mix := by decide +kernel
#print axioms components

theorem rooted : 0 < b ∧ 0 < g ∧ rho*c0+mix < rho*C ∧
    c0+mix < C ∧ (c0+mix)/(1-s) < C-b := by decide +kernel
#print axioms rooted

theorem cellClass : (8 : Nat)+24 = 32 ∧ (4 : Nat)*32 = 128 ∧
    (128 : Nat)^2 = 16384 ∧ (52 : Nat)-16 = 36 ∧
    (1+1+1/2+1/6 : Rat) = 8/3 ∧ (16384 : Rat) < (8/3 : Rat)^36 ∧
    7/((8/3 : Rat)^36-16384) < zeta ∧ (6 : Nat)+1 = 7 := by decide +kernel
#print axioms cellClass

theorem fold : (4 : Nat)*40000 = 160000 ∧
    (16*4+4*2^4 : Nat) = 128 ∧
    (10^9 : Nat) / 160000 = 6250 ∧ (4 : Nat)*160000 < 10^9 ∧
    (128 : Rat)*C*(10^9)^4*1000 < (2:Rat)^6250 ∧
    (1/1000 : Rat) + 1/200 + 17/10000 < 1/100 := by decide +kernel
#print axioms fold

end Entrance
