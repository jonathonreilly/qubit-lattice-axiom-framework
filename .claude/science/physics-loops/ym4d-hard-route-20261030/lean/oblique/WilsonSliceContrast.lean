import WilsonSliceFlowGap

/-!
Four states in two pairs. A test of general positive transfer arguments.
This finite ring has no gauge variables. Both within-pair modes have
eigenvalue r and the mark switches the two signs between pairs.
-/
noncomputable section
open Matrix
namespace ObliqueWilson.Time.Contrast

abbrev State := Bool × Bool
abbrev Mat := Matrix State State ℝ

def mark (x : State) : ℝ := if x.1 then -1 else 1

def Q (x y : State) : ℝ :=
  if x.1 = y.1 then if x.2 = y.2 then 1/2 else -(1/2) else 0

def T (r : ℝ) : Mat := Matrix.of fun x y => 1/4 + r * Q x y
def M : Mat := Matrix.diagonal mark

theorem sym (r : ℝ) : (T r)ᵀ = T r := by
  ext x y
  simp only [T,Matrix.of_apply,Matrix.transpose_apply,Q,eq_comm]

theorem rows (r : ℝ) (x : State) : ∑ y, T r x y = 1 := by
  rcases x with ⟨a,b⟩
  cases a <;> cases b <;>
    simp [Fintype.sum_prod_type,T,Q] <;> ring

theorem multiply (r s : ℝ) : T r * T s = T (r*s) := by
  ext ⟨a,b⟩ ⟨c,d⟩
  cases a <;> cases b <;> cases c <;> cases d <;>
    simp [Matrix.mul_apply,Fintype.sum_prod_type,T,Q] <;> ring

theorem power (r : ℝ) {n : ℕ} (p : 0 < n) : T r ^ n = T (r^n) := by
  induction n,p using Nat.le_induction with
  | base => simp
  | succ n h ih => rw [pow_succ,ih,multiply,pow_succ]

theorem gram {r : ℝ} (p : 0 ≤ r) :
    T r = (T (Real.sqrt r))ᵀ * T (Real.sqrt r) := by
  rw [sym,multiply,Real.mul_self_sqrt p]

theorem marked (r s : ℝ) (x y : State) :
    (T r * M * T s) x y = r*s*(Q x y * mark x) := by
  rcases x with ⟨a,b⟩
  rcases y with ⟨c,d⟩
  cases a <;> cases b <;> cases c <;> cases d <;>
    simp [M,Matrix.mul_apply,Fintype.sum_prod_type,T,Q,mark,Matrix.diagonal_apply] <;>
    ring

theorem swap_pair (r : ℝ) (x y : State) :
    T r (!x.1,x.2) (!y.1,y.2) = T r x y ∧ mark (!x.1,x.2) = -mark x := by
  rcases x with ⟨a,b⟩
  rcases y with ⟨c,d⟩
  cases a <;> cases c <;> simp [T,Q,mark]

theorem entry {r : ℝ} (p : 0 ≤ r) (h : r < 1/2) (x y : State) :
    0 < T r x y := by
  simp only [T,Matrix.of_apply,Q]
  split_ifs <;> linarith

#print axioms multiply
#print axioms gram
#print axioms marked
#print axioms entry
end ObliqueWilson.Time.Contrast
