import Mathlib

open Filter MeasureTheory
open scoped Topology

namespace Phase
noncomputable section

/-- Moment of x^a (1-x)^b in the scalar comparison. -/
def betaMoment (a b : ℕ) : ℝ :=
  (a.factorial : ℝ) * b.factorial / (a+b+1).factorial

theorem beta_positive (a b : ℕ) : 0 < betaMoment a b := by
  unfold betaMoment
  positivity

theorem beta_right (a b : ℕ) :
    betaMoment a (b+1) = ((b:ℝ)+1)/((a:ℝ)+b+2) * betaMoment a b := by
  unfold betaMoment
  rw [show a+(b+1)+1 = (a+b+1)+1 by omega,Nat.factorial_succ (a+b+1),
    Nat.factorial_succ b]
  push_cast
  ring_nf
  field_simp
  ring

theorem beta_left (a b : ℕ) :
    betaMoment (a+1) b = ((a:ℝ)+1)/((a:ℝ)+b+2) * betaMoment a b := by
  unfold betaMoment
  rw [show a+1+b+1 = (a+b+1)+1 by omega,Nat.factorial_succ (a+b+1),
    Nat.factorial_succ a]
  push_cast
  ring_nf
  field_simp
  ring

theorem beta_difference (a b : ℕ) :
    betaMoment a b - betaMoment (a+1) b = betaMoment a (b+1) := by
  rw [beta_left,beta_right]
  field_simp
  ring

theorem beta_start (a : ℕ) : betaMoment a 1 = 1 / (((a:ℝ)+1)*(a+2)) := by
  rw [betaMoment,Nat.factorial_succ (a+1),Nat.factorial_succ a,Nat.factorial_one]
  push_cast
  ring_nf
  field_simp

def indexA (B : ℝ) (n : ℕ) := ⌊(B+1)*(n+1)⌋₊

theorem index_ratio {B : ℝ} (hb : 0 < B) :
    Tendsto (fun n : ℕ => (indexA B n : ℝ) * (1/((n:ℝ)+1))) atTop (𝓝 (B+1)) := by
  have ht : Tendsto (fun n : ℕ => 1/((n:ℝ)+1)) atTop (𝓝 0) :=
    tendsto_one_div_add_atTop_nhds_zero_nat
  have hl : Tendsto (fun n : ℕ => B+1 - 1/((n:ℝ)+1)) atTop (𝓝 (B+1)) := by
    simpa only [sub_zero] using (tendsto_const_nhds (x := B+1)).sub ht
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le hl tendsto_const_nhds ?_ ?_
  · intro n
    have h := Nat.lt_floor_add_one ((B+1)*((n:ℝ)+1))
    dsimp only [indexA]
    field_simp
    linarith
  intro n
  have h := Nat.floor_le (show 0 ≤ (B+1)*((n:ℝ)+1) by positivity)
  dsimp only [indexA]
  field_simp
  linarith

#print axioms beta_positive
#print axioms beta_right
#print axioms beta_left
#print axioms beta_difference
#print axioms beta_start
#print axioms index_ratio
end
end Phase
