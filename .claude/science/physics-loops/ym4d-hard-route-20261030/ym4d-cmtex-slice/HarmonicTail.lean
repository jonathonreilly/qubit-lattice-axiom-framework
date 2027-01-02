import Init
/- Row 2446. Finite terms for the complete bipartite spin moment.
   Entries are b_{m,k}, k descending inside 'row' and ascending for 'terms'.
   No floating point or compiled evaluator enters the inequalities. -/
set_option maxRecDepth 50000
set_option maxHeartbeats 10000000

def conv (k : Nat) : List Nat → Nat → Nat → Nat
  | [], _, _ => 0
  | z::zs, i, a =>
    a*z + conv k zs (i+1) (a*(k-i)*(k+1-i)/((i+1)*(i+2)))

def row : List Nat → List Nat
  | [] => []
  | z::zs => conv zs.length (z::zs) 0 1 :: row zs

def moments (j : Nat) : Nat → List Nat
  | 0 => List.replicate j 1
  | m+1 => row (moments j m)

def scale : Nat := 10^12
def terms (p q : Nat) : List Nat → Nat → Nat → Nat → Nat
  | [], _, _, _ => 0
  | b::bs, i, u, v =>
    (scale * b^2 * u / v + 1) +
    terms p q bs (i+1) (u*p^2) (v*q^2*(i+1)*(i+2))

def finite (m p q j : Nat) : Nat :=
  terms p q (moments j (m-1)).reverse 0 1 1
def fac : Nat → Nat
  | 0 => 1
  | i+1 => (i+1)*fac i
def tailOK (m p q j : Nat) : Prop :=
    2*m^4*p^2 ≤ (j+1)*(j+2)*q^2 ∧
    2*scale*(m^2*p)^(2*j) < q^(2*j)*fac j*fac (j+1)
instance (m p q j : Nat) : Decidable (tailOK m p q j) := by
  unfold tailOK
  infer_instance

theorem spin6 :
    tailOK 6 17 40 55 ∧ finite 6 17 40 55 + 1 < 1653*scale/10 := by decide +kernel
#print axioms spin6
theorem spin4 :
    tailOK 4 17 20 55 ∧ finite 4 17 20 55 + 1 < 2774*scale := by decide +kernel
#print axioms spin4
theorem spin1 :
    tailOK 1 17 20 20 ∧ finite 1 17 20 20 + 1 < 14075*scale/10000 ∧
    109307*scale/100000 + 20 < finite 1 17 40 20 := by decide +kernel
#print axioms spin1

def expSum (x : Rat) : Nat → Rat
 | 0 => 1
 | k+1 => expSum x k + x^(k+1)/(fac (k+1): Rat)

theorem expBounds :
    1653/10 < expSum (511/100) 20 ∧
    2774 < expSum (793/100) 26 ∧
    14075/10000 < expSum (342/1000) 6 ∧
    expSum (889/10000) 5 + 2*(889/10000 : Rat)^6 / 720 < 109307/100000 ∧
    expSum (693/1000) 8 + 2*(693/1000 : Rat)^9 / 362880 < 2 ∧
    (8/3 : Rat)^12 > 100000 := by decide +kernel
#print axioms expBounds

def b : Rat := 17/20
def u : Rat := b/(4+b^2/(6+b^2/8))
def x : Rat := 171/1000
def D4 : Nat := 5^4 + 4*(2*5*24+264)
def walks : Rat := 1536*x^4 + 11264*x^6 +
      512*6*D4*x^8/(16*(1-25*x^2))
theorem haarPrices :
    4*u^2 < x ∧ 4*walks < 12 ∧
    4*(17/40 : Rat)^2/(2*3) < x ∧
    256*51*b^4/384 < 18 ∧
    (256/6 : Rat)*(511/100) - 1536*(889/10000) < 82 ∧
    ((64 : Rat)*(793/100) + 512*(342/1000) + 1/1000)/2 -
       (1536*(889/10000)-1536*(7/2000)/6) < 206 ∧
    (206/2 + 82/2 + 12/4 : Rat) - 256*(693/1000) < -30 := by decide +kernel
#print axioms haarPrices

