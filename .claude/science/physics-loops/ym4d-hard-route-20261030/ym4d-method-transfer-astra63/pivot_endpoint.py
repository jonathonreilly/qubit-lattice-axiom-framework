from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pivot_kernel import *
def loadtables():
 return '\n'.join(l for l in (S/'PivotLookup.lean').read_text().splitlines() if l.startswith(('def table','def co :=','def cp :=')))+'\n'
mass='''def Us : Rat := 9878/100000
def Cs : Rat := 1674/100000
def Js : Rat := 3343/100000
def Ul : Rat := 304/10000
def Cl : Rat := 542/1000000
def Z : Rat := 389/100000
def Dp : Rat := 401/100000
def Mp : Rat := 859/100000
def D : Rat := 544/100000
def M : Rat := 1224/100000
def sig := 2*s-1
def G := (M-D)/sig
def Gp := Mp-Dp
def B := (D+2*(Js+Cl)*G)/(sig-2*(Us+Ul))
def Bp := (Dp+2*Js*Gp+2*Ul*B+2*Cl*G)/(1-2*Us)
def P := Z+Us*Bp+Cs*Gp+Ul*B+Cl*G
def c : Rat := 564/100000
def b := x^14
'''
back='''def sumI (lo hi : Nat) (f : Nat → Rat) :=
  (List.range (hi-lo)).foldl (fun acc i => acc + f (i+lo)) (0:Rat)
def total (a : Array Nat) := sumI 2 39 (fun j => a[j]! * x^(2*j))
def q24 : Rat := 2*cp*x^48
def zz := 2*sumI 2 24 (fun j => tableZ[j]! * x^(2*j)) + q24*(17256/1000)
def term (d : Nat) (zero : Bool) :=
  let v := sumI 4 24 (fun j => 4*min (2^d*tableF[j]!) tableJ[j]! * x^(2*j))
  let l := if zero then 4*(min (d+1) 4)*x^4 else 32*(min (2^d) 2 : Nat)*x^6
  (v + l)/(2*s)^d
def worse :=
  (sumI 4 24 (fun j => 4*tableJ[j]! * x^(2*j)) + 16*x^4)/(2*s)^10
def lastShort := 2*q24*(17256/1000)
def lastLong := 2*q24*(28405/1000)
theorem shortrange : tableO[3]! = 168 ∧ tableC[3]! = 24 ∧
    tableJ[2]! = 4 ∧ 32*x^6 < 8*x^4 ∧ 64*x^6 < 16*x^4 ∧
    2*total tableO-48*x^6 ≤ Us ∧
    2*total tableC-48*x^6 ≤ Cs ∧
    2*(total tableJ-tableJ[3]! * x^6) ≤ Js ∧ zz ≤ Z := by decide +kernel
#print axioms shortrange
theorem longrange :
    2*co*x^78*(45064/1000) ≤ Ul ∧
    2*cp*25^15*x^78*(45064/1000) ≤ Cl ∧
    term 0 false+lastShort ≤ Dp ∧ term 0 true+lastShort ≤ Mp ∧
    worse+lastLong ≤ D ∧ D ≤ M := by decide +kernel
#print axioms longrange
theorem terminals : (List.range 10).all (fun d =>
    term d false+lastLong ≤ D && term d true+lastLong ≤ M) = true := by decide +kernel
#print axioms terminals
'''
endpt='''def t0 := 1+beta^2/24
def h := 4*((beta/4)/t0)^6
def ws := h+rho*4*x^6
def wu := h+4*x^6
def Y := (2+7*(1+rho)/10)*c-49*ws/10-77*wu/20
def upper := ([4,3,2,1] : List Rat).foldl
  (fun v j => beta/(2*(j+1)+beta*v)) (beta/12)
def low := 1-Y+Y^2/2-Y^3/6
theorem interval :
    (816009490/1000000000:Rat) < beta ∧ beta < 17/20 ∧
    beta = 1649/2000 ∧ 0 < x ∧ x < 1 ∧
    0 < 2*t0/3 ∧ 2*t0/3 ≤ rho ∧ rho < 1 ∧
    1/2 < s ∧ s < 1 ∧ 2*(Us+Ul) < sig ∧
    0 < D ∧ D ≤ M ∧ 0 < Dp ∧ Dp ≤ Mp ∧
    0 < G ∧ 0 < B ∧ 0 < Gp ∧ 0 < Bp := by decide +kernel
#print axioms interval
theorem prices :
    0 < P ∧ P+b+1/50000 < c ∧
    B < 29/1000 ∧ Bp < 77/10000 := by decide +kernel
#print axioms prices
theorem forest :
    0 < h ∧ 12*h+b+2/1000 < c ∧ wu/2 < ws ∧ ws ≤ wu ∧
    0 < (1+rho)*c-7*ws-wu/2 ∧ 0 < 2*c-15*wu/2 ∧
    0 < Y ∧ Y < 1 ∧ upper+1/100000 < x*low := by decide +kernel
#print axioms forest
'''
end='end R2456.Price\n'
if __name__=='__main__':
 save('PivotMass',pre+loadtables()+mass+back+end)
 save('PivotEndpoint',pre+mass+endpt+end)
