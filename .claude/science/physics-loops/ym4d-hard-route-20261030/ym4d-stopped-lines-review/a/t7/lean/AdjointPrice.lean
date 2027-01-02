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
def v : Rat := 204/1000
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
def gamma : Rat := 1/64
def t := gamma/3
def a : Rat := 4/5
def cap : Rat := beta/6
def rhs (i : Nat) : Rat := if i == 0 then 1 else (i+1:Nat)*upper*cap^(i-1)
def first := ([4,3,2,1] : List Rat).foldl
  (fun v j => a/(2*(j+1)+a*v)) (a/12)
def second := a/(6+a^2/(8+a^2/10))
def fac (k : Nat) := (List.range k).foldl (fun z i => z*(i+1)) 1
def base (i : Nat) : Rat :=
  if i == 0 then 1 else if i == 2 then 3*first*second
  else 2*first*(a/2)^(i-1)/fac i
def J (f : Nat → Rat) (i : Nat) : Rat :=
  (if i ≥ 2 then f (i-2) else 0)+(if i ≥ 1 then f i else 0)+f (i+2)
def denom := 1-t*base 2
def coeff (i : Nat) := base i+t*J base i+t^2*J (J rhs) i/(2*(1-55*t/3))
theorem shape : 0 < upper ∧ (beta/4)/t0 ≤ upper ∧
    0 < cap ∧ cap < 1 ∧ 3*cap/2 = beta/4 ∧
    (beta/4) ≤ t0*upper ∧ 2*t0/3 ≤ rho ∧ a < beta ∧ 0 < a ∧ 0 < second ∧
    2*first ≤ rhs 1 ∧ 3*first*second ≤ rhs 2 ∧ base 3 ≤ rhs 3 ∧
    a/(2*5*cap) < 1 ∧ 0 < denom ∧ 0 < t ∧ 55*t < 1 := by decide +kernel
#print axioms shape
theorem tails : J rhs 0 ≤ 55*rhs 0 ∧ J rhs 1 ≤ 55*rhs 1 ∧ J rhs 2 ≤ 55*rhs 2 ∧
    1/cap^2+1+2*cap^2 < 55 ∧
    base 4 ≤ rhs 4 ∧ base 4/rhs 4+55*t/(1-55*t) ≤ denom := by decide +kernel
#print axioms tails
theorem adjoint : coeff 1 ≤ denom*rhs 1 ∧ coeff 2 ≤ denom*rhs 2 ∧
    coeff 3 ≤ denom*rhs 3 := by decide +kernel
#print axioms adjoint
def expPoly (a : Rat) (n : Nat) :=
  (List.range n).foldl (fun w i => 1+a*w/(n-i : Nat)) (1:Rat)
theorem gaussian : 4*t0*p < 4/3 ∧ 4*t0*((v+v^2+v^3)*y+v^4) < 4/3 ∧
    (3-4/3:Rat) = 5/3 ∧ ((4/3:Rat)^2)/(5/3) ≥ 1 ∧
    (1:Rat) < 12/5 ∧ (12/5:Rat) < 4 ∧ (3/5:Rat)*4 ≤ 4 ∧
    (9/5:Rat)^2 ≤ expPoly (6/5) 4 := by decide +kernel
#print axioms gaussian
theorem tree : (2:Nat)*4*800 = 6400 ∧ 6400*eta < 1 ∧
    12*(6400*eta)/(1-6400*eta) ≤ 1/10 ∧
    (12*(6/5):Rat)+1/10+4*(17/100)+7/5+1/4 ≤ 17 ∧
    47-1-17 = (29:Nat) := by decide +kernel
#print axioms tree
end R2456.Price
