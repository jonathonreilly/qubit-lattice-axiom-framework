import Std

/- Finite algebra for row 2530.  No analytic hypotheses are decided here. -/
namespace Ward

inductive Field | A | c | K | src deriving DecidableEq, Repr
open Field

def wt : Field → Int
  | A | c => 1
  | K | src => 2

def gh : Field → Int
  | A => 0
  | c => 1
  | K => -1
  | src => -2

def odd : Field → Bool
  | c | K => true
  | A | src => false

def Qtarget : Field → Option (Field × Nat)
  | A => some (c,1)
  | c => none
  | K => some (A,2)
  | src => some (K,1)

def Qok (f : Field) : Bool :=
  match Qtarget f with
  | none => true
  | some (g,k) =>
    (wt g + (k : Int) == wt f + 1) && (gh g == gh f + 1) && (odd g != odd f)

theorem charge_degree (f : Field) : Qok f = true := by
  cases f <;> decide
#print axioms charge_degree

def Jpair : Field → Field → Bool
  | A,A | K,c | c,K => true
  | _,_ => false

def Dpair : Field → Field → Bool
  | A,K | K,A | c,src | src,c => true
  | _,_ => false

theorem pair_degree (f g : Field) :
    (Jpair f g = true → gh f + gh g = 0 ∧ odd f = odd g) ∧
    (Dpair f g = true → gh f + gh g = -1 ∧ wt f + wt g = 3 ∧ odd f ≠ odd g) := by
  cases f <;> cases g <;> decide
#print axioms pair_degree

-- Support of the two changed pairs, computed before collecting coefficients.
def couldHit (T : Field → Field → Bool) (f g : Field) : Bool :=
  ((Qtarget f).any fun p => T p.1 g) || ((Qtarget g).any fun p => T f p.1)

theorem changed_support (f g : Field) :
    couldHit Jpair f g = Dpair f g ∧
    couldHit Dpair f g = (match f,g with
      | A,src | src,A | K,K => true
      | _,_ => false) := by
  cases f <;> cases g <;> decide
#print axioms changed_support

-- Record coefficients after M² = P M. Columns P² δ, P q_i q_j, P² (scalar).
-- Positive factor b stripped off. First summand corresponds to Q on the first field.
abbrev Coef := Int × Int × Int
def add (x y : Coef) : Coef :=
  (x.1+y.1,x.2.1+y.2.1,x.2.2+y.2.2)
def leftJ : Field → Field → Coef
  | A,K => (0,-1,0)
  | K,A => (-1,1,0)
  | src,c => (0,0,1)
  | _,_ => (0,0,0)
def rightJ : Field → Field → Coef
  | A,K => (-1,1,0)
  | K,A => (0,-1,0)
  | c,src => (0,0,1)
  | _,_ => (0,0,0)
def dotD : Field → Field → Coef
  | A,K | K,A => (-1,0,0)
  | src,c | c,src => (0,0,1)
  | _,_ => (0,0,0)

theorem changed_coeff (f g : Field) :
    add (leftJ f g) (rightJ f g) = dotD f g := by
  cases f <;> cases g <;> decide +kernel
#print axioms changed_coeff

-- On the support of ΔQ, strip i q_i l on the mixed pair, M_ij l on KK.
def leftD : Field → Field → Int
  | A,src | K,K => -1
  | src,A => -1
  | _,_ => 0
def rightD : Field → Field → Int
  | A,src | K,K | src,A => 1
  | _,_ => 0
theorem lap_charge (f g : Field) : leftD f g + rightD f g = 0 := by
  cases f <;> cases g <;> decide
#print axioms lap_charge

theorem low_pairs (f g : Field) (h : gh f + gh g = 0) (l : wt f + wt g ≤ 3) :
    (f = A ∧ g = A) ∨ (f = K ∧ g = c) ∨ (f = c ∧ g = K) := by
  cases f <;> cases g <;> simp [gh,wt] at *
#print axioms low_pairs

theorem low_triples (f g k : Field) (h : gh f + gh g + gh k = 0)
    (l : wt f + wt g + wt k ≤ 3) : f = A ∧ g = A ∧ k = A := by
  cases f <;> cases g <;> cases k <;> simp [gh,wt] at *
#print axioms low_triples

-- s exponents at D=4. h denotes the saving, a and b the external subdimensions.
theorem scale_table (a b i j h k : Int) :
    ((a+i+j-h)+(4-i-j)-4 = a-h) ∧
    ((a+i-4)+(b+j-h)+(4-i-j) = a+b-h) ∧
    ((a+i-h)+(b+j-k)+(4-i-j)-4 = a+b-h-k) ∧
    ((a+3-h)-4 = a-(h+1)) ∧
    ((a+i-4)+(b+(3-i)-h) = a+b-(h+1)) := by
  omega
#print axioms scale_table

theorem two_slots (i j : Int) :
    ((2+i+j-3)+(4-i-j)-4 = -1) ∧
    (2+3-3-4 = (-2 : Int)) ∧
    ((2+3-4)-4 = (-3 : Int)) ∧
    (2-3 = (-1 : Int)) ∧ (2-4 = (-2 : Int)) := by
  omega
#print axioms two_slots

theorem earlier_at_three (n k : Nat) (h : 0 < k) (e : k+n = 3) :
    (k,n) = (1,2) ∨ (k,n) = (2,1) ∨ (k,n) = (3,0) := by
  simp only [Prod.mk.injEq]
  omega
#print axioms earlier_at_three

theorem control : ((1 : Int) + 1) = 2 ∧ (1 : Int) ≠ 0 := by decide
#print axioms control
end Ward

