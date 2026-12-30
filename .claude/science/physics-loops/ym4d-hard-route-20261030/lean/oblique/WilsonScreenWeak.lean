import WilsonScreenPower

/-!
Measure the size of the set of weak layers on a logarithmic scale.
A weak layer defeats every one of the jump and score tests.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable (d : Depth N)

def sized (t : ℕ) := (t:ℝ)^10 * powerAt d β G t
def weak (t : ℕ) := sized β d t < sized β d (t+1)

def width (t : ℕ) := Real.log ((t:ℝ)+1) - Real.log t

def missed (t : ℕ) : ℝ := by
  classical
  exact if weak β d t then width t else 0

def lengthAt (r z : ℕ) := ∑ t ∈ Ico r z, missed β d t

theorem width_nn (t : ℕ) : 0 ≤ width t := by
  cases t with
  | zero => simp [width]
  | succ n =>
    unfold width
    exact sub_nonneg.mpr (Real.log_le_log (by positivity) (by linarith))

theorem missed_nn (t : ℕ) : 0 ≤ missed β d t := by
  unfold missed
  split
  · exact width_nn t
  exact le_rfl

theorem insufficient (hn : 2 ≤ N) {t : ℕ} (bad : weak β d t)
    {D : Finset (Face N)} (h : onLayer d t D) (I : Face N → Move) :
    ((t:ℝ)+1)^10 * max (gain β d t D) (saving β d t D I) <
      (((t:ℝ)+1)^10 - (t:ℝ)^10) * powerAt d β G t := by
  have a := layer β d hn (Nat.lt_succ_self t) h
  have b := jump_loss β d (Nat.lt_succ_self t) h I
  have v := mul_le_mul_of_nonneg_left
    (max_le (le_sub_iff_add_le'.mpr a) (le_sub_iff_add_le'.mpr b))
    (show 0 ≤ ((t:ℝ)+1)^10 by positivity)
  simp only [weak,sized,Nat.cast_succ] at bad
  linarith only [v,bad]

theorem iterate_step {t : ℕ} (ht : 0 < t) :
    sized β d (t+1) ≤ Real.exp (10 * missed β d t) * sized β d t := by
  classical
  by_cases h : weak β d t
  · have a : powerAt d β G (t+1) ≤ powerAt d β G t := by
      apply sub_nonneg.mp
      rw [← drop_norm β d (Nat.le_succ t)]
      exact (Wave.square _).pos _
    have z : Real.exp (10 * missed β d t) = (((t:ℝ)+1)/(t:ℝ))^10 := by
      rw [missed,if_pos h,width,← Real.log_div (by positivity) (by positivity),
        show (10:ℝ) = ↑(10:ℕ) by norm_num,Real.exp_nat_mul,Real.exp_log (by positivity)]
    rw [z,sized,sized,Nat.cast_succ,div_pow,← mul_assoc,div_mul_cancel₀ _ (by positivity)]
    exact mul_le_mul_of_nonneg_left a (by positivity)
  rw [missed,if_neg h,mul_zero,Real.exp_zero,one_mul]
  exact not_lt.mp h

theorem iterate {r z : ℕ} (hr : 0 < r) (le : r ≤ z) :
    sized β d z ≤ Real.exp (10 * lengthAt β d r z) * sized β d r := by
  induction z, le using Nat.le_induction with
  | base => simp [lengthAt]
  | succ z le ih =>
    apply ((iterate_step β d (hr.trans_le le)).trans
      (mul_le_mul_of_nonneg_left ih (Real.exp_pos _).le)).trans_eq
    rw [← mul_assoc,← Real.exp_add,lengthAt,lengthAt,sum_Ico_succ_top le,mul_add,add_comm]

#print axioms insufficient
#print axioms iterate_step
#print axioms iterate
end ObliqueWilson.Response.Screen
