import WilsonSliceContrast

/-!
A four-state control. Split the transfer into its two sign sectors.
The odd mode puts little weight on the rare states where the mark lives.
-/
noncomputable section
open Matrix
namespace ObliqueWilson.Time.Rare

abbrev State := Bool × Bool
abbrev Mat := Matrix State State ℝ

def sign (s : Bool) : ℝ := if s then -1 else 1
def mark (x : State) : ℝ := if x.1 then sign x.2 else 0
def M : Mat := diagonal mark

def A (r u : ℝ) (i j : Bool) : ℝ :=
  (if i then if j then r^2+u else 1-u
   else if j then r^2*(1-u) else 1+r^2*u) / (1+r^2)

def B (r v : ℝ) (i j : Bool) : ℝ :=
  (if i then if j then r^4 else r
   else if j then r^3 else 1) * v / (1+r^4)

def K (r u v : ℝ) : Mat :=
  Matrix.of fun x y => (A r u x.1 y.1 + sign x.2 * sign y.2 * B r v x.1 y.1)/2

def weight (r : ℝ) (x : State) : ℝ := if x.1 then r^2 else 1

theorem reversible (r u v : ℝ) (x y : State) :
    weight r x * K r u v x y = weight r y * K r u v y x := by
  rcases x with ⟨a,b⟩
  rcases y with ⟨c,d⟩
  cases a <;> cases c <;> simp only [K,Matrix.of_apply,A,B,weight,Bool.false_eq_true,↓reduceIte] <;> ring

theorem rows (r u v : ℝ) (x : State) : ∑ y, K r u v x y = 1 := by
  rcases x with ⟨a,b⟩
  cases a <;> simp [Fintype.sum_prod_type,K,sign,A,B] <;> field_simp <;> ring

theorem even (r u s : ℝ) (i j : Bool) :
    A r u i false * A r s false j + A r u i true * A r s true j = A r (u*s) i j := by
  cases i <;> cases j <;> simp [A] <;> field_simp <;> ring

theorem odd (r v t : ℝ) (i j : Bool) :
    B r v i false * B r t false j + B r v i true * B r t true j = B r (v*t) i j := by
  cases i <;> cases j <;> simp [B] <;> field_simp

theorem product (r u v s t : ℝ) : K r u v * K r s t = K r (u*s) (v*t) := by
  ext ⟨i,a⟩ ⟨j,b⟩
  simp [Matrix.mul_apply,Fintype.sum_prod_type,K,show sign true = -1 by rfl,
    show sign false = 1 by rfl,← even,← odd]
  ring

theorem power (r u v : ℝ) {k : ℕ} (hk : 0 < k) :
    K r u v ^ k = K r (u^k) (v^k) := by
  induction k,hk using Nat.le_induction with
  | base => simp
  | succ k h ih => rw [pow_succ,ih,product,pow_succ,pow_succ]

theorem gram (r : ℝ) {u v : ℝ} (p : 0 ≤ u) (q : 0 ≤ v) :
    let D := diagonal (weight r)
    let S := K r (Real.sqrt u) (Real.sqrt v)
    D * K r u v = Sᵀ * D * S := by
  dsimp only
  have e : (K r (Real.sqrt u) (Real.sqrt v))ᵀ * diagonal (weight r) =
      diagonal (weight r) * K r (Real.sqrt u) (Real.sqrt v) := by
    ext x y
    rw [mul_diagonal,diagonal_mul,transpose_apply,mul_comm,reversible]
  rw [e,Matrix.mul_assoc,product,Real.mul_self_sqrt p,Real.mul_self_sqrt q]

theorem trace (r u v : ℝ) : Matrix.trace (K r u v) = 1+u+v := by
  simp [Matrix.trace,Fintype.sum_prod_type,K,sign,A,B]
  field_simp
  ring

#print axioms reversible
#print axioms rows
#print axioms product
#print axioms power
#print axioms gram
#print axioms trace
end ObliqueWilson.Time.Rare
