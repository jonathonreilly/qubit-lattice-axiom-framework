import WilsonScreenDensity

/-!
A necessary density of simultaneous failures, with the normalization
cost at the initial shell kept explicit. The count can use the two
finite tests alone.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
open StressCharge Filter Wave.Band Wave.Band.Transverse
variable (c : Cutoff) (j m : ℕ)

def stalled (t : ℕ) : Prop :=
  let d := Fold.box (periodN c)
  ∀ D : Finset (Face (periodN c)), onLayer d t D → ∀ I : Face (periodN c) → Move,
    ((t:ℝ)+1)^10 * max (gain c.beta d t D) (saving c.beta d t D I) <
      (((t:ℝ)+1)^10 - (t:ℝ)^10) * powerAt d c.beta G t

def failures : ℝ := by
  classical
  exact ∑ t ∈ Ico (shell c j) (shell c (j+m)), if stalled c t then width t else 0

theorem dominates : weakLength c j m ≤ failures c j m := by
  classical
  have hn : 2 ≤ periodN c := by
    change 2 ≤ 2*c.L^(c.m+c.K)
    have : 0 < c.L^(c.m+c.K) := pow_pos (NeZero.pos _) _
    omega
  unfold weakLength lengthAt failures
  apply sum_le_sum
  intro t _
  rw [missed]
  by_cases h : weak c.beta (Fold.box (periodN c)) t
  · have k : stalled c t := fun _ a I => insufficient _ _ hn h a I
    rw [if_pos h,if_pos k]
  rw [if_neg h]
  split
  · exact width_nn _
  exact le_rfl

theorem full_length :
    ∑ t ∈ Ico (shell c j) (shell c (j+m)), width t = m * Real.log 2 := by
  have h (r z : ℕ) (le : r ≤ z) :
      ∑ t ∈ Ico r z, width t = Real.log z - Real.log r := by
    induction z, le using Nat.le_induction with
    | base => simp
    | succ z le ih =>
      rw [sum_Ico_succ_top le,ih,width,Nat.cast_succ]
      ring
  have r : 0 < shell c j := lt_trans (by decide : 0 < 2)
    ((start c).trans_le ((growing c).monotone (Nat.zero_le j)))
  have e : shell c (j+m) = shell c j * 2^m := by
    rw [shell,shell,index,index,show j+m+7 = j+7+m by omega,pow_add,mul_assoc]
  rw [h _ _ ((growing c).monotone (Nat.le_add_right _ _)),e,Nat.cast_mul,Nat.cast_pow,
    Nat.cast_ofNat,Real.log_mul (by positivity) (by positivity),Real.log_pow]
  ring

theorem fifth {x y : ℝ} (px : 0 < x) (py : 0 < y)
    (h : 4^m*x < Real.exp (10*weakLength c j m)*y) :
    (m:ℝ)*Real.log 2/5 + Real.log (x/y)/10 < weakLength c j m := by
  have b := Real.log_lt_log (by positivity) h
  rw [Real.log_mul (by positivity) px.ne',Real.log_mul (Real.exp_pos _).ne' py.ne',
    Real.log_exp,Real.log_pow,show (4:ℝ) = 2^2 by norm_num,Real.log_pow,Nat.cast_ofNat] at b
  rw [Real.log_div px.ne' py.ne']
  linarith

#print axioms dominates
#print axioms full_length
#print axioms fifth
end ObliqueWilson.Response.Screen
