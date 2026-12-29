import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Sinc
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
A band filter for a charge commutator. Time is measured in units
where the upper branch starts at π. A shift is 8192 such units.
We keep the signed frequency on the other branch.
-/
noncomputable section
open Real
namespace LocalCharge

def d : ℝ := 1/262144
def b : ℝ := d/16
def seed (w : ℝ) := π/2 * sinc (w+d-π/2)

/-- The degree 2^j Chebyshev polynomial, evaluated by doubling. -/
def amp : ℕ → ℝ → ℝ
  | 0, x => x
  | j+1, x => 2 * amp j x ^ 2 - 1

theorem stop {w : ℝ} (h : w ≤ -d ∨ π ≤ w) : |seed w| ≤ 1 := by
  have a : π / 2 ≤ |w+d-π/2| := by
    rcases h with h | h
    · linarith [neg_le_abs (w+d-π/2)]
    · linarith [le_abs_self (w+d-π/2),show 0 < d by unfold d; norm_num]
  have p : 0 < π/2 := by positivity
  have hn := abs_pos.mp (p.trans_le a)
  rw [seed, sinc_of_ne_zero hn, abs_mul, abs_of_pos p, abs_div, ← mul_div_assoc]
  exact (div_le_one (p.trans_le a)).mpr
    ((mul_le_of_le_one_right p.le (abs_sin_le_one _)).trans a)

theorem pass {w : ℝ} (h : -d ≤ w) (h' : w ≤ b) :
    1 ≤ seed w ∧ seed w ≤ 1 + 3*d/4 := by
  have s : 3/2 < π/2 := by linarith [pi_gt_three]
  have t : π/2 < 8/5 := by linarith [pi_lt_d2]
  have r : w+d ≤ 17*d/16 := by unfold b at h'; linarith
  have p : 0 < π/2 - (w+d) := by unfold d at *; linarith
  rw [seed, sinc_of_ne_zero (show w+d-π/2 ≠ 0 by linarith), sin_sub_pi_div_two,
    ← neg_sub (π/2) (w+d), neg_div_neg_eq, ← mul_div_assoc]
  constructor
  · rw [le_div_iff₀ p]
    have q : (w+d)^2 ≤ w+d := by
      have : w+d ≤ 1 := by unfold d at r ⊢; linarith
      nlinarith
    nlinarith [one_sub_sq_div_two_le_cos (x := w+d)]
  · rw [div_le_iff₀ p]
    have c := mul_le_mul_of_nonneg_left (cos_le_one (w+d)) (show 0 ≤ π/2 by positivity)
    unfold d at *
    linarith only [s,r,c]

theorem peak : 1 + 3*d/5 ≤ seed 0 := by
  have p : 0 < π/2-d := by unfold d; linarith [pi_gt_three]
  rw [seed, zero_add, sinc_of_ne_zero (show d-π/2 ≠ 0 by linarith),
    sin_sub_pi_div_two, ← neg_sub (π/2) d, neg_div_neg_eq, ← mul_div_assoc,
    le_div_iff₀ p]
  have c := mul_le_mul_of_nonneg_left (one_sub_sq_div_two_le_cos (x := d))
    (show 0 ≤ π/2 by positivity)
  unfold d at *
  linarith only [pi_lt_d2,c]

theorem flat {x : ℝ} (h : |x| ≤ 1) (j : ℕ) : |amp j x| ≤ 1 := by
  induction j with
  | zero => exact h
  | succ j ih =>
    rw [amp, abs_le]
    obtain ⟨l,u⟩ := abs_le.mp ih
    constructor <;> nlinarith

theorem gain {x : ℝ} (j : ℕ) :
    4^j * (x-1) ≤ amp j x - 1 := by
  induction j with
  | zero => simp [amp]
  | succ j ih =>
    rw [amp,pow_succ]
    nlinarith [sq_nonneg (amp j x - 1)]

theorem up {x : ℝ} (h : 1 ≤ x) (j : ℕ) : 1 ≤ amp j x :=
  sub_nonneg.mp ((mul_nonneg (by positivity) (sub_nonneg.mpr h)).trans (gain j))

/-- The ratio suppresses the quadratic error in the gain near 1. -/
def ratio (x : ℝ) := (x-1)/(x+5)

theorem ratio_gain {x : ℝ} (h : 1 ≤ x) (j : ℕ) :
    ratio (amp j x) ≤ 4^j * ratio x := by
  induction j with
  | zero => simp [amp]
  | succ j ih =>
    rw [amp,pow_succ' (4:ℝ) j,mul_assoc]
    refine le_trans ?_ (mul_le_mul_of_nonneg_left ih (by norm_num : (0:ℝ) ≤ 4))
    have t := up h j
    unfold ratio
    rw [← mul_div_assoc,div_le_div_iff₀ (by linarith [sq_nonneg (amp j x)]) (by linarith)]
    nlinarith only [mul_nonneg (sq_nonneg (amp j x - 1)) (sub_nonneg.mpr t)]

theorem mono_step {x y : ℝ} (p : 1 ≤ x) (h : x ≤ y) (j : ℕ) : amp j x ≤ amp j y := by
  induction j with
  | zero => exact h
  | succ j ih =>
    rw [amp,amp]
    gcongr
    linarith [up p j]

theorem high : 32 ≤ amp 11 (seed 0) := by
  have s := peak
  have t : 1 ≤ seed 0 := by unfold d at s; linarith
  have l : 23/20 ≤ amp 8 (seed 0) := by
    unfold d at s
    linarith [gain (x := seed 0) 8]
  have h : amp 3 (23/20) ≤ amp 3 (amp 8 (seed 0)) := mono_step (by norm_num) l 3
  exact le_trans (show (32:ℝ) ≤ amp 3 (23/20) by norm_num [amp]) h

theorem low {w : ℝ} (a : -d ≤ w) (c : w ≤ b) : |amp 11 (seed w)| ≤ 80 := by
  obtain ⟨t,s⟩ := pass a c
  rw [abs_of_nonneg (by linarith [up t 11] : 0 ≤ amp 11 (seed w))]
  have l : ratio (seed w) ≤ d / 8 := by
    rw [ratio, div_le_iff₀ (by linarith)]
    unfold d at *
    linarith
  have r := (ratio_gain t 8).trans (mul_le_mul_of_nonneg_left l (by positivity))
  rw [ratio, div_le_iff₀ (by linarith [up t 8])] at r
  have u : amp 8 (seed w) ≤ 6/5 := by unfold d at r; linarith only [r]
  exact le_trans (mono_step (up t 8) u 3) (show amp 3 (6/5) ≤ 80 by norm_num [amp])

def W (w : ℝ) := amp 11 (seed w) / amp 11 (seed 0)
def Z (k : ℝ) := Complex.exp (Complex.I * ((8192*k : ℝ) : ℂ))

theorem unit : W 0 = 1 := div_self (by linarith [high])
theorem phase (k : ℝ) : ‖Z k‖ = 1 := Complex.norm_exp_I_mul_ofReal _

/-- Uniform contraction of a single time window followed by a spatial
difference. No restriction on k for the upper frequency branch. -/
theorem shrink {w k : ℝ} (h : π ≤ w ∨ w ≤ b - |k|) :
    ‖(1-Z k) * (W w : ℂ)‖ ≤ 1/8 := by
  have p : 0 < amp 11 (seed 0) := by linarith [high]
  rw [norm_mul,Complex.norm_real,Real.norm_eq_abs,W,abs_div,abs_of_pos p,
    ← mul_div_assoc,div_le_iff₀ p]
  by_cases t : w ≤ -d ∨ π ≤ w
  · have r : ‖1-Z k‖ ≤ 2 := by simpa [phase,one_add_one_eq_two] using norm_sub_le (1:ℂ) (Z k)
    have l := mul_le_mul r (flat (stop t) 11) (abs_nonneg _) (by norm_num)
    linarith only [l,high]
  push Not at t
  have hw := h.resolve_left (not_le.mpr t.2)
  have r : ‖1-Z k‖ ≤ 8192*(d+b) := by
    rw [norm_sub_rev]
    apply le_trans Real.norm_exp_I_mul_ofReal_sub_one_le
    rw [Real.norm_eq_abs,abs_mul,abs_of_pos (show (0:ℝ) < 8192 by norm_num)]
    gcongr
    linarith [t.1]
  have l := mul_le_mul r (low t.1.le (by linarith [abs_nonneg k]))
    (abs_nonneg _) (by unfold b d; norm_num)
  unfold b d at l
  linarith only [l,high]

#print axioms shrink
#print axioms unit
end LocalCharge
