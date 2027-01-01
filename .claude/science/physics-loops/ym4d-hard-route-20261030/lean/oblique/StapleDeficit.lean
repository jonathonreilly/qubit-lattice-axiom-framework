import StapleThreeGap
import StapleObstruction

/-! For coefficients outside the small range, the total
refresh loss over all available offsets is at most one half. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
namespace Triple
open Strip
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

omit [NeZero N] in
theorem refresh_sum {s : ℕ} (size : 100 ≤ N) (b : 1/64000 < |β|) (h : s ≤ N) :
    (s:ℝ) * fraction β N ≤ 1/2 := by
  have z : (100:ℝ) ≤ N := by exact_mod_cast size
  have e : (s:ℝ) ≤ N := by exact_mod_cast h
  have c : (100:ℝ)^2 ≤ (N:ℝ)^2 := pow_le_pow_left₀ (by norm_num) z _
  have d := mul_le_mul b.le c (by norm_num) (abs_nonneg _)
  have g : 2*(s:ℝ) ≤ Real.exp (160 * |β| * (N:ℝ)^3) := by
    linarith only [e,z,mul_le_mul_of_nonneg_right d (Nat.cast_nonneg (α:=ℝ) N),
      Real.add_one_le_exp (160 * |β| * (N:ℝ)^3)]
  rw [fraction,Real.exp_neg,← div_eq_mul_inv,div_le_iff₀ (Real.exp_pos _)]
  linarith only [g]

open scoped Classical in
def better (s : ℕ) (I : Finset ℕ) (K : ℕ → ℝ) (c : ℝ) :=
  (range s).filter fun i => c < loss I K i

variable {s d : ℕ} {I : Finset ℕ} {K : ℕ → ℝ} {c : ℝ}

theorem count (p : 0 ≤ c) (u : (s:ℝ)*c ≤ 1/2) (h : ∀ i ∈ I, 1 ≤ K i)
    (b : ((d+1:ℕ):ℝ)*Real.log s ≤ ∑ i ∈ range s, loss I K i) :
    16 * ((d+1:ℕ):ℝ)*Real.log s ≤ ((better s I K c).card:ℝ) + 8 := by
  have z (i : ℕ) : 16*loss I K i ≤ 1 := by
    by_cases e : i ∈ I
    · have t := h i e
      have v : 0 < K i := by linarith only [t]
      rw [loss,if_pos e,← mul_div_assoc,div_le_iff₀ (by positivity)]
      nlinarith only [t]
    simp [loss,e]
  have a := sum_le_sum (s:=range s) (fun i _ =>
    show 16*loss I K i ≤ (if c < loss I K i then (1:ℝ) else 0) + 16*c by
      split
      · linarith only [p,z i]
      next a => linarith only [a])
  rw [← mul_sum,sum_add_distrib,← sum_filter,sum_const,sum_const,card_range,nsmul_eq_mul,
    nsmul_eq_mul,mul_one] at a
  unfold better
  linarith only [a,u,b]

#print axioms refresh_sum
#print axioms count

end Triple
end ObliqueWilson.Time.Staple
