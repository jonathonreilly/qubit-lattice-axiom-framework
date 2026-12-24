namespace R2456.Price
set_option maxRecDepth 100000
set_option maxHeartbeats 0
set_option exponentiation.threshold 10000
def beta : Rat := 8245/10000
def x : Rat := 2033/10000
def s : Rat := 74/100
def rho : Rat := 687/1000
def depth := 39
def Us : Rat := 9878/100000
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
def t0 := 1+beta^2/24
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
end R2456.Price
