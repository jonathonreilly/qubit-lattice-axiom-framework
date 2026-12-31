import WilsonPlanePositive

/-!
In a ring of n steps, pin the state x at time zero. The diagonal
of the marked product gives the unnormalized first moment at that pin.
-/
noncomputable section
open Matrix
namespace ObliqueWilson.Time.Rare

def joint (k n i : ℕ) (x : State) := (T k ^ i * M * T k ^ (n-i)) x x
def pair (k n i : ℕ) := Matrix.trace (T k ^ i * M * T k ^ (n-i) * M) / Z k n
def pin (k n : ℕ) (x : State) := (T k ^ n) x x

def amp (k : ℕ) := r k ^ 4 / ((1+r k ^ 2)*(1+r k ^ 4))
def scale (k n : ℕ) := amp k / Z k n

def response (k n i : ℕ) :=
  (r k ^ 2 + fast k ^ i) * slow k ^ (n-i) + slow k ^ i * (r k ^ 2 + fast k ^ (n-i))

theorem diag_mark (x u v s t : ℝ) (i a : Bool) :
    (K x u v * M * K x s t) (i,a) (i,a) =
    sign a * (A x u i true * B x t true i + B x v i true * A x s true i)/2 := by
  cases a <;> simp [Matrix.mul_apply,Fintype.sum_prod_type,K,M,mark,sign,Matrix.diagonal_apply] <;>
    ring

variable {k n i : ℕ} (l : 0 < i) (b : i < n)
include l b

theorem joint_rare (k : ℕ) (a : Bool) :
    joint k n i (true,a) = sign a * amp k * response k n i / 2 := by
  rw [joint,T,power _ _ _ l,power _ _ _ (by omega : 0 < n-i),diag_mark]
  simp only [A,B,div_eq_mul_inv,_root_.mul_inv_rev,amp,response,↓reduceIte]
  ring

theorem joint_common (k : ℕ) (a : Bool) :
    joint k n i (false,a) = sign a * r k ^ 3 / ((1+r k ^ 2)*(1+r k ^ 4)) *
      ((1-fast k ^ i)*slow k ^ (n-i) + slow k ^ i*(1-fast k ^ (n-i))) / 2 := by
  rw [joint,T,power _ _ _ l,power _ _ _ (by omega : 0 < n-i),diag_mark]
  simp only [A,B,div_eq_mul_inv,_root_.mul_inv_rev,Bool.false_eq_true,↓reduceIte]
  ring

theorem correlation (k : ℕ) : pair k n i = scale k n * response k n i := by
  simp only [pair,M,Matrix.trace,Matrix.diag_apply,Matrix.mul_diagonal,Fintype.sum_prod_type,
    Fintype.sum_bool]
  unfold scale
  have q (x : State) : (T k ^ i * diagonal mark * T k ^ (n-i)) x x = joint k n i x := rfl
  simp only [q,joint_rare l b,mark,sign,Bool.false_eq_true,↓reduceIte]
  ring

omit l b in
theorem pin_eq (k : ℕ) (h : 0 < n) (i a : Bool) :
    pin k n (i,a) = (A (r k) (fast k ^ n) i i + B (r k) (slow k ^ n) i i)/2 := by
  rw [pin,T,power _ _ _ h]
  cases a <;> simp [K,sign]

#print axioms joint_rare
#print axioms joint_common
#print axioms correlation
#print axioms pin_eq
end ObliqueWilson.Time.Rare
