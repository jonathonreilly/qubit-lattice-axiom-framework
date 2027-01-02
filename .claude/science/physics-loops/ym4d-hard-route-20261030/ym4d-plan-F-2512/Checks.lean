-- All parameters in the algebraic identities are symbolic.
namespace F2512

theorem traceSandwich (x y : Int) (h : 0 ≤ y) (h' : y ≤ x) :
    x ≤ 2*x-y ∧ 2*x-y ≤ 2*x := by omega
#print axioms traceSandwich

theorem units : (2:Nat)^3 = 8 ∧ 2 * 512 = 1024 ∧ 3 * 8 = 24 := by decide
#print axioms units

theorem pairedLag (a b w : Int) :
    w*a^2 + w*b^2 - 2*w*a*b = w*(a-b)^2 := by grind
#print axioms pairedLag

theorem tensorTail (a b : Int) :
    2*(a+b)*b - ((a+b)^2-a^2) = b^2 := by grind
#print axioms tensorTail

theorem affinityExponent :
    (4:Nat)*3=2*6 ∧ (4:Nat)=2*2 ∧ 2*1+2*2=6 := by decide
#print axioms affinityExponent

theorem heatDegree (l : Nat) (h : 1 ≤ l) : 3*l ≤ l*(l+2) := by
  have h' : 3 ≤ l+2 := by omega
  rw [Nat.mul_comm 3 l]
  exact Nat.mul_le_mul_left l h'
#print axioms heatDegree

theorem chebyshevStep (x : Nat) : 2*(3*x)+x ≤ 3*(3*x) := by omega
#print axioms chebyshevStep

-- Unit-quaternion defining matrix (z,w;-conj w,conj z).
-- A Gaussian quaternion has four independent variance-one coordinates.
abbrev Four := Int × Int × Int × Int
def dot (x y : Four) : Int :=
  x.1*y.1 + x.2.1*y.2.1 + x.2.2.1*y.2.2.1 + x.2.2.2*y.2.2.2
def re : Bool → Bool → Four
  | false, false => (1,0,0,0)
  | false, true  => (0,0,1,0)
  | true, false  => (0,0,-1,0)
  | true, true   => (1,0,0,0)
def im : Bool → Bool → Four
  | false, false => (0,1,0,0)
  | false, true  => (0,0,0,1)
  | true, false  => (0,0,0,1)
  | true, true   => (0,-1,0,0)
def eps : Bool → Bool → Int
  | false, true  => 1
  | true, false  => -1
  | _, _         => 0

theorem gaussianEntries : ∀ a b c d : Bool,
    dot (re a b) (re c d) - dot (im a b) (im c d) = 2*eps a c*eps b d ∧
    dot (re a b) (im c d) + dot (im a b) (re c d) = 0 := by decide +kernel
#print axioms gaussianEntries

theorem pairStep (m : Nat) : 2*m+1 ≤ 2*(m+1) := by omega
#print axioms pairStep

def pairs : Nat → Nat
  | 0 => 1
  | m+1 => (2*m+1)*pairs m
def fact : Nat → Nat
  | 0 => 1
  | m+1 => (m+1)*fact m
theorem pairingFactor (m : Nat) : pairs m ≤ 2^m*fact m := by
  induction m with
  | zero => decide
  | succ m ih =>
    rw [pairs, fact, Nat.pow_succ]
    calc
      _ ≤ (2*(m+1))*(2^m*fact m) := Nat.mul_le_mul (pairStep m) ih
      _ = _ := by ac_rfl
#print axioms pairingFactor

theorem matAdj (a b c d : Int) :
    (d*a + (-b)*c, d*b + (-b)*d, (-c)*a+a*c, (-c)*b+a*d) =
    (a*d-b*c,0,0,a*d-b*c) := by
  apply Prod.ext
  · change d*a + (-b)*c = a*d-b*c
    grind
  · apply Prod.ext
    · change d*b + (-b)*d = 0
      grind
    · apply Prod.ext
      · change (-c)*a+a*c = 0
        grind
      · change (-c)*b+a*d = a*d-b*c
        grind
#print axioms matAdj

-- i*j=k, j*i=-k, k*k=-1 in the noncommuting example.
def qmul (x y : Four) : Four :=
  let (a,b,c,d) := x
  let (e,f,g,h) := y
  (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
def qi : Four := (0,1,0,0)
def qj : Four := (0,0,1,0)
def qk : Four := (0,0,0,1)
theorem variation :
    (qmul (qmul qi qj) qk).1 - (qmul (qmul qj qi) qk).1 = -2 := by decide +kernel
#print axioms variation

theorem walkMargins : 6 < (100:Nat) ∧ 6 < (200:Nat) ∧
    4*2 = (8:Nat) ∧ (2:Nat)^3 = 8 := by decide
#print axioms walkMargins

theorem pairSquare (x y : Int) :
    (x-y)*(x+y) = x^2-y^2 := by grind
#print axioms pairSquare

theorem timeAverage (b : Nat) : b*b = b^2 := (Nat.pow_two b).symm
#print axioms timeAverage

-- These are the identities on multiplying the exponents in (18)-(21) by 4.
theorem limits (c v : Int) :
    4*16*(c+v) - 2*48*(c+v) = -32*(c+v) ∧
    6*c-2*16*(c+v) = -26*c -32*v ∧
    8*c+3*c-16*(c+v) = -5*c-16*v := by omega
#print axioms limits

theorem periodBudget (b d q : Nat) (h : 4*q*d ≤ b) : q*d ≤ b/4 := by
  rw [Nat.mul_assoc] at h
  omega
#print axioms periodBudget

theorem oscillator (r : Int) :
    (r^2+1)^2-(r^2-1)^2 = 4*r^2 ∧
    (r^2+1) - 2*r = (r-1)^2 := by grind
#print axioms oscillator

end F2512
