import Std
/-! Row 2546, check 0.  One exact periodic Gaussian row system with a collective force.
Ring of 12 rows, N = 64 coordinates per row.  The collective coordinate has stiffness 64 and one-step
factor z = 4/5.  The 63 relative coordinates are independent from row to row.  Mark = collective
coordinate at row 1; X_j = row -j; R = row 6; mesh times rho = c = 1.  All numbers are rational. -/
namespace CheckC
def z : Rat := 4/5
def g : Rat := 64
def V (d : Nat) : Rat := (z^d + z^(12-d)) / ((1-z^2)*(1-z^12)*g)
def ring (i : Nat) : Rat := g*(1+z^2)*V i - g*z*(V (if i = 0 then 11 else i-1) + V (i+1))
/-- V is the covariance column: precision matrix times column = unit column -/
theorem column : ring 0 = 1 ∧ ring 1 = 0 ∧ ring 2 = 0 ∧ ring 3 = 0 ∧ ring 4 = 0 ∧ ring 5 = 0 ∧ ring 6 = 0 ∧
    ring 7 = 0 ∧ ring 8 = 0 ∧ ring 9 = 0 ∧ ring 10 = 0 ∧ ring 11 = 0 := by decide +kernel
#print axioms column

-- regression on (X_j, R)
def s2 (j : Nat) : Rat := V 0 - V (6-j) * V (6-j) / V 0
def al (j : Nat) : Rat := (V (1+j) - V (6-j) * V 5 / V 0) / s2 j
def be (j : Nat) : Rat := (V 5 - V (6-j) * al j) / V 0
def S (j : Nat) : Rat := al j * V (1+j) + be j * V 5
/-- normal equations: mark minus (al X_j + be R) is uncorrelated with X_j and with R -/
theorem normal : V 1 - al 0 * V 0 - be 0 * V 6 = 0 ∧ V 5 - al 0 * V 6 - be 0 * V 0 = 0 ∧
    V 2 - al 1 * V 0 - be 1 * V 5 = 0 ∧ V 5 - al 1 * V 5 - be 1 * V 0 = 0 ∧
    V 3 - al 2 * V 0 - be 2 * V 4 = 0 ∧ V 5 - al 2 * V 4 - be 2 * V 0 = 0 := by decide +kernel
#print axioms normal
/-- variance of f_j - f_{j+1} straight from the covariance of X_j, X_{j+1}, R -/
def loss (j : Nat) : Rat :=
  let p := al j; let q := - al (j+1); let r := be j - be (j+1)
  (p*p+q*q+r*r)*V 0 + 2*p*q*V 1 + 2*p*r*V (6-j) + 2*q*r*V (5-j)
theorem telescoping : loss 0 = S 0 - S 1 ∧ loss 1 = S 1 - S 2 ∧ S 2 < S 1 ∧ S 1 < S 0 := by decide +kernel
#print axioms telescoping

-- conditional covariance of the two-neighbour force given (X_j,R), collective direction
def Fc (j : Nat) : Rat :=
  let a := 2*V 1; let b := V (7-j) + V (5-j); let d := V 0 * V 0 - V (6-j) * V (6-j)
  (g*z)^2 * (2*V 0 + 2*V 2 - (a*a*V 0 - 2*a*b*V (6-j) + b*b*V 0)/d)
/-- the same with the inner neighbour only -/
def Fi (j : Nat) : Rat :=
  let a := V 1; let b := V (7-j); let d := V 0 * V 0 - V (6-j) * V (6-j)
  (g*z)^2 * (V 0 - (a*a*V 0 - 2*a*b*V (6-j) + b*b*V 0)/d)
/-- (10): force covariance = conditional precision minus marginal precision; the inner part is smaller -/
theorem hessian : Fc 0 = g*(1+z^2) - 1/s2 0 ∧ Fc 1 = g*(1+z^2) - 1/s2 1 ∧ 0 < Fi 1 ∧ Fi 1 < Fc 1 := by decide +kernel
#print axioms hessian

def c : Rat := 1
def D (j : Nat) : Rat := 1 + Fc j / 64
def lam (j : Nat) : Rat := 1/(D j * s2 j)
def mu (j : Nat) : Rat := al j/(lam j + c)
def r (j : Nat) : Rat := al j * lam j * mu j * s2 j
def hh (j : Nat) : Rat := (lam j * mu j)^2 * s2 j
def vv (j : Nat) : Rat := (mu j / D j)^2
def k (j : Nat) : Rat := vv j * (Fc j - Fc j/64)
/-- (14) exactly, 0 ≤ r ≤ S, and the one-row price with the full force covariance -/
theorem price : r 0 = hh 0 + c*(vv 0 * D 0) ∧ r 1 = hh 1 + c*(vv 1 * D 1) ∧ 0 < r 0 ∧ r 0 < S 0 ∧ 0 < r 1 ∧ r 1 < S 1 ∧
    r 0 * r 0 ≤ loss 0 * (hh 0 + vv 0 * Fc 0) ∧ r 1 * r 1 ≤ loss 1 * (hh 1 + vv 1 * Fc 1) ∧
    r 1 * r 1 ≤ loss 0 * (vv 1 * Fi 1) := by decide +kernel
#print axioms price
def B : Rat := (r 0 + r 1)/(2*S 0)
def K : Rat := c*(k 0 + k 1)/(2*S 0)
/-- (5) with n=2 holds; with the different-link term K dropped it is false for this system,
although each diagonal inequality 1 + M_ii ≤ D_i holds with equality -/
theorem collective : 2*c*(B*B) ≤ (1 - S 2/S 0)*((c+1)*B + K) ∧ (1 - S 2/S 0)*((c+1)*B) < 2*c*(B*B) ∧ 0 < K := by decide +kernel
#print axioms collective
end CheckC
