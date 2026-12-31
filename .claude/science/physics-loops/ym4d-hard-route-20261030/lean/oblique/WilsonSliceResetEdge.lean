import WilsonSliceResetScale

/-!
A uniform endpoint bound. Convexity controls the discrete first
derivative by the signal at half the distance.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Reset

variable (K : ℕ)

theorem convex (i : ℕ) :
    signal K (i+1) - signal K (i+2) ≤ signal K i - signal K (i+1) := by
  have a : 0 ≤ ip (trial K (i+1)) (trial K (i+1)) := by
    apply sum_nonneg
    intro x _
    rw [mul_assoc]
    exact mul_nonneg (pi_pos x).le (mul_self_nonneg _)
  rw [cost K (by omega : 1 ≤ i+1),Curvature.diff,Nat.add_sub_cancel] at a
  linarith only [a]

theorem drop (n k : ℕ) :
    k * (signal K (n+k) - signal K (n+k+1)) ≤ signal K n - signal K (n+k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.cast_succ,← Nat.add_assoc]
    linarith only [ih,convex K (n+k),
      mul_le_mul_of_nonneg_left (convex K (n+k)) (Nat.cast_nonneg k)]

theorem weights {n : ℕ} (hn : 4 ≤ 2*n) :
    Curvature.U (2*n) ≤ 4*(n:ℝ) * (4*n:ℝ)^8 ∧
    Curvature.U (2*n+1)-Curvature.U (2*n) ≤ 9*(4*n:ℝ)^8 := by
  have nn : (4:ℝ) ≤ ↑(2*n:ℕ) := by exact_mod_cast hn
  have a : (0:ℝ) ≤ ↑(2*n:ℕ)-3 := by linarith
  have b : (0:ℝ) ≤ ↑(2*n:ℕ)-2 := by linarith
  have c : (0:ℝ) ≤ ↑(2*n:ℕ)-1 := by linarith
  have v : Curvature.H (2*n) * (↑(2*n:ℕ)+4:ℝ) ≤ (4*n:ℝ)^8 := by
    unfold Curvature.H
    simp only [pow_succ,pow_zero,one_mul]
    gcongr <;> push_cast at * <;> linarith
  constructor
  · rw [Curvature.U,mul_assoc]
    exact mul_le_mul (by push_cast; linarith) v (by unfold Curvature.H; positivity) (by positivity)
  · rw [show Curvature.U (2*n+1)-Curvature.U (2*n) =
        9 * (Curvature.H (2*n)*(↑(2*n:ℕ)+4:ℝ)) by
          simp only [Curvature.U,Curvature.H,Nat.cast_succ]; ring]
    exact mul_le_mul_of_nonneg_left v (by norm_num)

theorem edge_le {m : ℕ} (h : 2 ≤ m) (l : m ≤ K) :
    Curvature.edge (signal K) (2^m) ≤ 13 * 4^8 * 4 := by
  obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show m ≠ 0 by omega)
  let n := (2:ℕ)^j
  have hn : 4 ≤ 2*n := by
    rw [show 2*n=2^(j+1) from (pow_succ' 2 j).symm]
    exact pow_le_pow_right₀ (by decide : (1:ℕ) ≤ 2) h
  have p := (weights hn).1
  have b := (weights hn).2
  have d := drop K n n
  rw [← two_mul] at d
  have a := mul_le_mul_of_nonneg_right p
    (sub_nonneg.mpr (decreases K (Nat.le_succ (2*n))))
  have u := mul_le_mul_of_nonneg_right b (nonneg K (2*n))
  have y := (band K j (by omega)).2
  have t : (4*n:ℝ)^8 * signal K n ≤ 4^8 * 4 := by
    unfold n
    rw [mul_pow,Nat.cast_pow,Nat.cast_ofNat,← pow_mul,mul_comm j,pow_mul,
      show (2:ℝ)^8 = 256 by norm_num,mul_assoc]
    exact mul_le_mul_of_nonneg_left y (by positivity)
  rw [pow_succ',Curvature.edge]
  change Curvature.U (2*n+1)*signal K (2*n) - Curvature.U (2*n)*signal K (2*n+1) ≤ _
  linarith only [a,u,t,mul_le_mul_of_nonneg_left d (by positivity : 0 ≤ (4*n:ℝ)^8),
    mul_le_mul_of_nonneg_left (decreases K (by omega : n ≤ 2*n)) (by positivity : 0 ≤ (4*n:ℝ)^8)]

#print axioms convex
#print axioms drop
#print axioms edge_le
end ObliqueWilson.Time.Reset
