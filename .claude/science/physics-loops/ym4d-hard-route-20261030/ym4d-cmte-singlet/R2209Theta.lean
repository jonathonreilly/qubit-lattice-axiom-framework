/-
Row 2209. Exact rational inequalities used by the hand proof of
  theta_inf(s) = lambda_1/lambda_0 <= e^s * sum_{n>=1} a_n(s)^4 < 1/100  on 0 <= s <= 4/5,
with a_n(s) <= (s/2)^n e^{s^2/4} / (n+1)!  (spin n/2), evaluated at s = 4/5 (all bounds increase in s).
Rationals are pairs (numerator, denominator) of naturals with positive denominators.
Core Lean only; plain `decide`.
-/

def qa (a b : Nat × Nat) : Nat × Nat := (a.1 * b.2 + b.1 * a.2, a.2 * b.2)
def qm (a b : Nat × Nat) : Nat × Nat := (a.1 * b.1, a.2 * b.2)
def qpow (a : Nat × Nat) : Nat → Nat × Nat
  | 0 => (1, 1)
  | n + 1 => qm (qpow a n) a
def qle (a b : Nat × Nat) : Bool := Nat.ble (a.1 * b.2) (b.1 * a.2)
def qlt (a b : Nat × Nat) : Bool := Nat.blt (a.1 * b.2) (b.1 * a.2)
def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- x = s^2/4 at s = 4/5 -/
def x : Nat × Nat := (4, 25)

/-- sum_{k=0}^{m-1} x^k/k! -/
def taylor : Nat → Nat × Nat
  | 0 => (0, 1)
  | m + 1 => qa (taylor m) (qm (qpow x m) (1, fact m))

/-- Taylor upper bound: e^x <= sum_{k<6} x^k/k! + 2 x^6/6!  (Lagrange remainder, e^x <= 2) -/
def expUp : Nat × Nat := qa (taylor 6) (qm (2, 1) (qm (qpow x 6) (1, fact 6)))

def E1 : Nat × Nat := (11736, 10000)

theorem expUp_le_E1 : qle expUp E1 = true := by decide

/-- e^{4/5} = (e^{4/25})^5 <= E1^5 -/
def E2 : Nat × Nat := qpow E1 5

/-- upper bound for a_n(4/5)^4 : ((2/5)^n * E1 / (n+1)!)^4 -/
def term (n : Nat) : Nat × Nat := qpow (qm (qm (qpow (2, 5) n) E1) (1, fact (n + 1))) 4

/-- terms n = 1,2,3, and 2 * term 4 for the tail n >= 4 (ratio of successive terms <= 1/2) -/
def S : Nat × Nat := qa (qa (term 1) (term 2)) (qa (term 3) (qm (2, 1) (term 4)))

theorem theta_bound : qlt (qm E2 S) (1, 100) = true := by decide

/-- tail ratio: ((2/5)/(n+2))^4 <= 1/2 already at n = 3, and it decreases in n -/
theorem tail_ratio : qle (qpow (qm (2, 5) (1, 5)) 4) (1, 2) = true := by decide

#print axioms expUp_le_E1
#print axioms theta_bound
#print axioms tail_ratio
