from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pivot_endpoint import *
new='''def v : Rat := 204/1000
def delta : Rat := 87025276/100000000
def oa : Rat := 75734/100000
def aj : Rat := 98523/100000
def q := (v^2+v^4)/((1+v^2)*(1+v^4))
def l := aj*(v+v^3)/(1-v^4)
def o := 2*oa*v^2/(1-v^4)
def r := 2*v^4/(1-v^4)
def u := 2*l+o+r
def p : Rat := 3/10
def j : Rat := 585/1000
def y := 2*p+j
def f := 2*v/(1-v)
def boot := 2*p+2*(2*(v+v^2+v^3)*y+2*v^4)
def g := 6*Y+144*wu+c
def top : Rat := 1/100000
def eta : Rat := 1/1000000
def steps := (2*(Us+Ul)+eta)/sig
def gain : Rat := 1/20000
def budget : Rat := 1/10^11
theorem discounts : x < v ∧ v < 1 ∧
    rho < delta ∧ delta < 1 ∧ delta^26 ≥ s^12 ∧
    delta^2 ≤ oa ∧ oa < 1 ∧ oa^2 ≥ delta^2*rho ∧ oa^2 ≥ rho^3 ∧
    0 < aj ∧ aj ≤ 1 ∧ aj ≥ 1-q*(1+delta-2*delta^2) := by decide +kernel
#print axioms discounts
theorem hit : 1 < y ∧ 1 < p+2*j ∧ v*(p+2*j) ≤ p ∧
    v+v^3 ≤ l*y ∧ u*y ≤ j ∧ (2*l+r)*y+2*v^2 ≤ j ∧
    2*t0*boot < 15/4 := by decide +kernel
#print axioms hit
theorem branch : v*(1+30+2*58) ≤ 30 ∧
    f+u*(2*30+58) ≤ 58 ∧
    4*t0*(2*30+2*f*(1+2*30+58)) ≤ 800 := by decide +kernel
#print axioms branch
theorem totalPrice : 0 < steps ∧ steps < 1 ∧ eta/(1-steps)^2 ≤ top ∧
    P+top+top < c ∧ rho*P+top ≤ rho*c ∧
    0 < g ∧ g ≤ 17/100 ∧ upper < x*(low-gain) ∧ 0 < Y ∧ Y+gain < 1 := by decide +kernel
#print axioms totalPrice
-- exp(h) >= 1+h, and the stated Taylor polynomials are lower bounds
def expPoly (a : Rat) (n : Nat) :=
  (List.range n).foldl (fun z i => 1+a*z/(n-i : Nat)) (1:Rat)
theorem tree : expPoly (7/5) 5 > 4 ∧
    2*(15/4:Rat)+7/5+4*(17/100)+2*800*eta+1/4 ≤ 10 ∧
    16+16*x/(v-x) ≤ 4700 ∧ 16*4700*budget ≤ eta := by decide +kernel
#print axioms tree
def z := (1:Rat)/(expPoly 1 7)^29
theorem cells : 0 < z ∧ 16384*z < 1 ∧
    3*10*z/(1-16384*z) < budget ∧ 3*10*32*z/(1-16384*z)^2 < eta ∧
    (32*10:Nat)*3 = 960 ∧ 128^2 = (16384:Nat) ∧
    gain/2 = 1/40000 ∧ gain ≤ 1 := by decide +kernel
#print axioms cells
'''
if __name__=='__main__':
 save('AbsorbPrice',pre+mass+endpt.split('theorem interval')[0]+new+end)
 p=.30;j=.585; v=.204;y=2*p+j
 l=.98523*(v+v**3)/(1-v**4);o=2*.75734*v**2/(1-v**4);r=2*v**4/(1-v**4)
 u=2*l+o+r
 print('l',v+v**3,l*y,'j',u*y,(2*l+r)*y+2*v*v,'p',v*(p+2*j))
 print('boot',2*(1+.8245**2/24)*(2*p+4*((v+v**2+v**3)*y+v**4)))
 print('g',6*.0136321+144*4*((.8245/(4+.8245**2/6))**6+.2033**6)+.00564)
 print(sum(1.4**j/math.factorial(j) for j in range(6)))
