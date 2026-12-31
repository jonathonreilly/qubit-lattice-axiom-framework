import WilsonSliceContrast

/-!
Use the trace of the periodic transfer product. Given the endpoints
of the long arc, the mark on it has mean given by division of its
marked weight by its unmarked weight. The short arc cancels out.
-/
noncomputable section
open Matrix
namespace ObliqueWilson.Time.Contrast

def norm (r : ℝ) (H : ℕ) := Matrix.trace (T r ^ (2*H))

def signal (r : ℝ) (H b : ℕ) :=
  Matrix.trace (T r ^ (2*b) * M * T r ^ (2*(H-b)) * M) / norm r H

def moment (r : ℝ) (b l : ℕ) (x y : State) := (T r ^ b * M * T r ^ (l-b)) x y

def weight (r : ℝ) (H s : ℕ) (x y : State) :=
  (T r ^ (H+s)) x y * (T r ^ (H-s)) y x

def predict (r : ℝ) (H b s : ℕ) (x y : State) :=
  moment r b (H+s) x y / (T r ^ (H+s)) x y

def keep (r : ℝ) (H b s : ℕ) :=
  (∑ x, ∑ y, weight r H s x y * predict r H b s x y ^ 2) / norm r H

def loss (r : ℝ) (H b s : ℕ) := signal r H b - keep r H b s

theorem total (r : ℝ) {H s : ℕ} (h : s ≤ H) :
    ∑ x, ∑ y, weight r H s x y = norm r H := by
  rw [norm,show 2*H=H+s+(H-s) by omega,pow_add]
  simp only [Matrix.trace,Matrix.diag_apply,Matrix.mul_apply,weight]

theorem norm_eq (r : ℝ) {H : ℕ} (h : 0 < H) : norm r H = 1 + 2*r^(2*H) := by
  rw [norm,power _ (by omega)]
  simp [Matrix.trace,T,Q]
  ring

theorem signal_eq (r : ℝ) {H b : ℕ} (p : 0 < b) (h : b < H) :
    signal r H b = 2*r^(2*H) / norm r H := by
  rw [signal,power r (by omega : 0 < 2*b),power r (by omega : 0 < 2*(H-b))]
  congr 1
  conv_rhs => rw [show 2*H=2*b+2*(H-b) by omega,pow_add]
  simp only [Matrix.trace,Matrix.diag_apply,show M = Matrix.diagonal mark by rfl,
    Matrix.mul_diagonal]
  simp [Fintype.sum_prod_type,T,Q,mark,Matrix.mul_apply]
  ring

theorem moment_eq (r : ℝ) {b l : ℕ} (p : 0 < b) (h : b < l) (x y : State) :
    moment r b l x y = r^l * (Q x y * mark x) := by
  rw [moment,power r p,power r (by omega : 0 < l-b),marked,← pow_add,Nat.add_sub_of_le h.le]

variable {r : ℝ} (p : 0 < r) (h : r < 1/2)
include p h

theorem small {l : ℕ} (e : 0 < l) : r^l < 1/2 :=
  (pow_le_of_le_one p.le (by linarith) e.ne').trans_lt h

theorem conditional {H b s : ℕ} (a : 0 < H) (x y : State) :
    weight r H s x y * predict r H b s x y =
      moment r b (H+s) x y * (T r ^ (H-s)) y x := by
  have t : 0 < (T r ^ (H+s)) x y := by
    rw [power _ (by omega)]
    exact entry (by positivity) (small p h (by omega)) _ _
  unfold weight predict
  field_simp

#print axioms total
#print axioms norm_eq
#print axioms signal_eq
#print axioms conditional
end ObliqueWilson.Time.Contrast
