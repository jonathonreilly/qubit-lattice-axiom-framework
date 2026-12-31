import WilsonPlaneParameter

/-! Strictly positive transition probabilities at every time. -/
noncomputable section
open Matrix
namespace ObliqueWilson.Time.Rare

theorem dominates {x u v : ℝ} (xp : 0 < x) (up : 0 < u)
    (us : 2*x ≤ 1-u) (vp : 0 < v) (vl : v ≤ 1-x^2) (i j : Bool) :
    0 < B x v i j ∧ B x v i j < A x u i j := by
  have h : v / (1+x^4) < 1 / (1+x^2) := by
    rw [div_lt_div_iff₀ (by positivity) (by positivity)]
    linarith only [mul_le_mul_of_nonneg_right vl (by positivity : 0 ≤ 1+x^2),
      show 0 < x^4 by positivity]
  have a : x < 1-u := by linarith
  have b : x^4 < x^2 := by nlinarith [mul_pos (sq_pos_of_pos xp) (show 0 < 1-x^2 by nlinarith)]
  constructor
  · unfold B
    split_ifs <;> positivity
  cases i <;> cases j <;> simp only [B,A,Bool.false_eq_true,↓reduceIte]
  · rw [one_mul]
    exact h.trans (by gcongr; linarith [show 0 < x^2*u by positivity])
  · rw [mul_div_assoc]
    refine (mul_lt_mul_of_pos_left h (by positivity : 0 < x^3)).trans ?_
    rw [← mul_div_assoc,mul_one,pow_succ]
    gcongr
  · rw [mul_div_assoc]
    refine (mul_lt_mul_of_pos_left h xp).trans ?_
    rw [← mul_div_assoc,mul_one]
    gcongr
  · rw [mul_div_assoc]
    refine (mul_lt_mul_of_pos_left h (by positivity : 0 < x^4)).trans ?_
    rw [← mul_div_assoc,mul_one]
    gcongr
    linarith

def T (k : ℕ) := K (r k) (fast k) (slow k)
def Z (k n : ℕ) := Matrix.trace (T k ^ n)

variable {k n : ℕ} (h : 0 < k) (p : 0 < n)
include h p

theorem positive (x y : State) : 0 < (T k ^ n) x y := by
  obtain ⟨a,b⟩ := r_range h
  obtain ⟨l,u⟩ := fast_range h
  obtain ⟨m,v⟩ := slow_range h
  have f := pow_le_of_le_one l.le u p.ne'
  have s := pow_le_of_le_one m.le v p.ne'
  have j := separation h
  obtain ⟨w,e⟩ := dominates a (pow_pos l n) (by linarith) (pow_pos m n) s x.1 y.1
  rw [T,power _ _ _ p,K,Matrix.of_apply]
  unfold sign
  split_ifs <;> linarith

theorem partition : 1 ≤ Z k n ∧ Z k n ≤ 3 := by
  obtain ⟨l,u⟩ := fast_range h
  obtain ⟨m,v⟩ := slow_range h
  rw [Z,T,power _ _ _ p,trace]
  constructor
  · linarith [pow_pos l n,pow_pos m n]
  linarith [pow_le_one₀ l.le u (n:=n),pow_le_one₀ m.le v (n:=n)]

#print axioms dominates
#print axioms positive
#print axioms partition
end ObliqueWilson.Time.Rare
