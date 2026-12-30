import WilsonSurvival

/-!
Control the fourth-power sum by nonnegative products over dyadic
windows, with the square of the initial source inside the integral.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit

theorem window_sum (c y : ℕ → ℝ) (pos : ∀ i, 0 ≤ c i) (anti : Antitone c)
    (le : ∀ i, c (2*(i+i)) ≤ y i + c (2*i)/32) (m : ℕ) :
    (∑ j ∈ range (4^m), count 4 j * c j) ≤
      496*c 0 + 7680 * ∑ k ∈ range (2*m), ((2:ℝ)^k)^4 * y (2^k) := by
  let S := fun r => ∑ j ∈ range r, count 4 j * c j
  have a (n : ℕ) (j : ℕ) :
      S (n+j) ≤ S n + (((n:ℝ)+j)^4 - (n:ℝ)^4) * c n := by
    induction j with
    | zero => simp
    | succ j ih =>
      have l := mul_le_mul_of_nonneg_left (anti (Nat.le_add_right n j)) (count_nn 4 (n+j))
      unfold S at ih ⊢
      rw [← add_assoc,sum_range_succ,Nat.cast_succ]
      have e : count 4 (n+j) = ((n:ℝ)+j+1)^4 - ((n:ℝ)+j)^4 := by
        rw [count,Nat.cast_add]
      rw [e] at l ⊢
      linarith only [ih,l]
  have b (p : ℕ) : S (2*2^p) + 480*((2:ℝ)^p)^4 * c (2*2^p) ≤
      496*c 0 + 7680 * ∑ k ∈ range p, ((2:ℝ)^k)^4 * y (2^k) := by
    induction p with
    | zero =>
      have r := a 0 2
      simp only [zero_add] at r
      have e : S 0 = 0 := by simp [S]
      norm_num at r ⊢
      linarith only [r,e,anti (show 0 ≤ 2 by decide)]
    | succ p ih =>
      let i : ℕ := 2^p
      have l := a (2*i) (2*i)
      push_cast at l
      have h := mul_le_mul_of_nonneg_left (le i) (by positivity : 0 ≤ ((i:ℝ))^4)
      have e : 2*2^(p+1) = 2*i+2*i := by unfold i; ring
      rw [sum_range_succ,e,pow_succ (2:ℝ)]
      rw [show 2*(i+i) = 2*i+2*i by omega] at h
      have t : (i:ℝ) = 2^p := by simp [i]
      rw [t] at l h
      unfold i at l h ⊢
      linarith only [l,h,ih]
  have s : S (4^m) ≤ S (2*2^(2*m)) := by
    unfold S
    have eq : (4:ℕ)^m = 2^(2*m) := by rw [pow_mul]; norm_num
    exact sum_le_sum_of_subset_of_nonneg (range_mono (by omega))
      (fun j _ _ => mul_nonneg (count_nn _ _) (pos _))
  exact s.trans ((le_add_of_nonneg_right (mul_nonneg (by positivity) (pos _))).trans (b (2*m)))

variable [IsProbabilityMeasure (law G N β)] (symm : SymmTrace G)

def blockCost (K : ℕ → Bool) (b m : ℕ) :=
  496 * corr d ct β b 0 + 7680 * ∑ k ∈ range (2*m), ((2:ℝ)^k)^4 *
    unmarked d ct β symm K b (2^k) (2^k)

theorem doubling {K : ℕ → Bool} {b : ℕ} (h : Grid K b) (m : ℕ) :
    (∑ j ∈ range (4^m), count 4 j * corr d ct β b j) ≤ blockCost d ct β symm K b m :=
  window_sum _ (fun i => unmarked d ct β symm K b i i)
    (corr_nn d ct β b h.pos) (corr_anti d ct β b h.pos)
    (fun i => block_bound d ct β symm h i i) m

#print axioms window_sum
#print axioms doubling
end Orbit
end ObliqueWilson.Wave
