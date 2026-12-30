import WilsonFourth

/-!
A harmonic weight suffices to remove the iterates from the
upper bound. Only one factor linear in the number of scales
is spent after squaring.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Wave.Orbit

theorem harmonic_four (m : ℕ) :
    (∑ j ∈ range (4^m), 1 / ((j:ℝ)+4)) ≤ 1+3*(m:ℝ) := by
  induction m with
  | zero => norm_num
  | succ m ih =>
    let n := 4^m
    have step : (∑ j ∈ range (3*n), 1 / (((n+j:ℕ):ℝ)+4)) ≤ 3 := by
      calc
        _ ≤ ∑ _j ∈ range (3*n), 1 / ((n:ℝ)+4) := by
          apply sum_le_sum
          intro j _
          apply one_div_le_one_div_of_le (by positivity)
          push_cast
          linarith only [Nat.cast_nonneg (α := ℝ) j]
        _ ≤ 3 := by
          rw [sum_const,card_range,nsmul_eq_mul]
          push_cast
          field_simp
          linarith
    rw [show 4^(m+1) = n + 3*n by dsimp [n]; ring,sum_range_add,Nat.cast_succ]
    linarith only [ih,step]

theorem weight_cs (x : ℕ → ℝ) (n : ℕ) :
    (∑ j ∈ range n, ((j:ℝ)+4)^2 * x j)^2 ≤
      (∑ j ∈ range n, 1/((j:ℝ)+4)) * ∑ j ∈ range n, ((j:ℝ)+4)^5 * (x j)^2 := by
  apply quad (sum_nonneg fun _ _ => by positivity)
  intro t
  rw [sum_mul,mul_sum,sum_mul,← sum_sub_distrib,← sum_add_distrib]
  apply sum_nonneg
  intro j _
  let k := (j:ℝ)+4
  have kp : 0 < k := by dsimp [k]; positivity
  have a := sq_nonneg (t - k^3 * x j)
  change 0 ≤ 1/k*t^2 - 2*(k^2*x j)*t + k^5*(x j)^2
  field_simp
  linarith only [a]

theorem static_sum (c r e : ℕ → ℝ) (m : ℕ) (mp : 0 < m) {F : ℝ} (fp : 0 ≤ F)
    (cp : ∀ i, 0 ≤ c i) (anti : Antitone c) (init : (c 0)^2 ≤ F)
    (pay : ∀ j : ℕ, ((j:ℝ)+4)^2*c (2*(j+1)) ≤ (j:ℝ)^2*c (2*j) + 4*r j)
    (ep : ∀ j, 0 ≤ e j) (sq : ∀ j, (r j)^2 ≤ F * e j) :
    (∑ j ∈ range (4^m), count 4 j * c j)^2 ≤
      4096^2 * m * F * (1 + ∑ j ∈ range (4^m), ((j:ℝ)+4)^5 * e j) := by
  let n := 4^m
  let b := ∑ j ∈ range n, ((j:ℝ)+4)^2 * r j
  let s := ∑ j ∈ range n, ((j:ℝ)+4)^5 * e j
  have sp : 0 ≤ s := sum_nonneg fun j _ => mul_nonneg (by positivity) (ep j)
  have hn : (1:ℝ) ≤ m := by exact_mod_cast mp
  have a : b^2 ≤ 4*m*(F*s) := by
    apply (weight_cs r n).trans
    apply mul_le_mul (by linarith only [harmonic_four m,hn] : (∑ j ∈ range n, 1/((j:ℝ)+4)) ≤ 4*m)
      _ (sum_nonneg fun _ _ => by positivity) (by positivity)
    unfold s
    rw [mul_sum]
    apply sum_le_sum
    intro j _
    rw [mul_left_comm F]
    exact mul_le_mul_of_nonneg_left (sq j) (by positivity)
  have w := fourth_sum c r cp anti n (fun j _ => pay j)
  have v := pow_le_pow_left₀ (sum_nonneg (fun j _ => mul_nonneg (count_nn 4 j) (cp j))) w 2
  change _ ≤ 4096^2 * m * F * (1 + s)
  linarith only [v,a,init,sq_nonneg (81*c 0-4*b),mul_le_mul_of_nonneg_right hn fp,
    fp,mul_nonneg (mul_nonneg (Nat.cast_nonneg (α := ℝ) m) fp) sp]

#print axioms harmonic_four
#print axioms weight_cs
#print axioms static_sum
end ObliqueWilson.Wave.Orbit
