import Std

/-!
Row 2304 check of row 2296. Finite integer facts only; no analytic statement.
Source time axis is index 3. Rotation in the (1,2) plane, scaled by 5:
U 1 1 = 3, U 2 1 = 4, U 1 2 = -4, U 2 2 = 3, U k k = 5 otherwise.
-/
namespace R2304

abbrev Ax := Fin 4

def U (i j : Ax) : Int :=
  if i = 1 ∧ j = 1 then 3 else if i = 2 ∧ j = 1 then 4
  else if i = 1 ∧ j = 2 then -4 else if i = 2 ∧ j = 2 then 3
  else if i = j ∧ i ≠ 1 ∧ i ≠ 2 then 5 else 0

/-- 25 times the coefficient of J_ab in the rotated label U.X, X = J_11 - J_22. -/
def coef (a b : Ax) : Int := U a 1 * U b 1 - U a 2 * U b 2

def absI (z : Int) : Int := if z < 0 then -z else z

/-- U is 5 times an orthogonal matrix (U^T U = 25 I). -/
theorem orth : ∀ i j : Ax,
    U 0 i * U 0 j + U 1 i * U 1 j + U 2 i * U 2 j + U 3 i * U 3 j = if i = j then 25 else 0 := by
  decide
#print axioms orth

/-- The four nonzero coefficients: J_11 -> -7, J_22 -> 7, J_12 = J_21 -> 24 (all times 1/25). -/
theorem coefs : coef 1 1 = -7 ∧ coef 2 2 = 7 ∧ coef 1 2 = 24 ∧ coef 2 1 = 24 ∧
    (∀ a b : Ax, (a = 0 ∨ a = 3 ∨ b = 0 ∨ b = 3) → coef a b = 0) := by
  decide
#print axioms coefs

/-- Sum of absolute coefficients is 62/25, below the note's general cap 8 = 200/25. -/
theorem abs_sum :
    (List.finRange 4).foldl (fun s a => (List.finRange 4).foldl (fun t b => t + absI (coef a b)) s) 0 = 62
    ∧ (62 : Int) ≤ 8 * 25 := by
  decide
#print axioms abs_sum

/-- Max-norm operator bound of U (max row l1 norm) is 7/5 for this U, below 2. -/
theorem row_l1 : ∀ i : Ax, absI (U i 0) + absI (U i 1) + absI (U i 2) + absI (U i 3) ≤ 2 * 5 := by
  decide
#print axioms row_l1

/-- Section 6 path: in the truncated chain 0..K the k-fold application of
A = shift + adjoint shift to e_0 has coefficient exactly 1 on e_k (k ≤ 6). -/
def stepA (v : List Nat) : List Nat :=
  (List.range v.length).map fun j =>
    (if j = 0 then 0 else v.getD (j-1) 0) + v.getD (j+1) 0

def e0 (K : Nat) : List Nat := (List.range (K+1)).map fun j => if j = 0 then 1 else 0

def iter (f : List Nat → List Nat) : Nat → List Nat → List Nat
  | 0, v => v
  | n+1, v => iter f n (f v)

theorem top_coefficient :
    ∀ k : Fin 7, (iter stepA k.val (e0 8)).getD k.val 0 = 1 := by
  decide
#print axioms top_coefficient

/-- Exponent bookkeeping of (6): with l = (A+h) n and L = (5+A+h) n, L = l + 5 n;
and l + L = (A+h+(5+A+h)) n. Checked for all A,h,n < 8. -/
theorem exponents : ∀ A h n : Fin 8,
    (5 + A.val + h.val) * n.val = (A.val + h.val) * n.val + 5 * n.val ∧
    (A.val + h.val) * n.val + (5 + A.val + h.val) * n.val
      = (A.val + h.val + (5 + A.val + h.val)) * n.val := by
  decide
#print axioms exponents

/-- Dimension: weight exponent 5 exceeds dim R^4 = 4, so W is finite. -/
theorem weight_exponent : (4 : Nat) < 5 := by decide
#print axioms weight_exponent

end R2304
