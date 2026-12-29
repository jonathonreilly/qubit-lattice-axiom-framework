import ChargeWindow
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic

/-!
Compact time support for the filter. The statement is a norm bound
on finite exponential sums with arbitrary frequencies and weights.
It includes errors from approximating a constant on the interval.
-/
noncomputable section
open Real MeasureTheory
namespace LocalCharge

def wave (w t : ℝ) : ℂ := Complex.exp (((t*w : ℝ) : ℂ) * Complex.I)

theorem wave_add (w t u : ℝ) : wave w (t+u) = wave w t * wave w u := by
  simp [wave,add_mul,Complex.exp_add]

theorem wave_unit (w t : ℝ) : ‖wave w t‖ = 1 := Complex.norm_exp_ofReal_mul_I _

theorem sinc_int (r : ℝ) :
    (∫ t : ℝ in -1..1, wave r t) = 2 * (sinc r : ℂ) := by
  by_cases h : r = 0
  · simp [h,wave,intervalIntegral.integral_const]
    norm_num
  apply mul_left_cancel₀ (show (r:ℂ) ≠ 0 by exact_mod_cast h)
  let f (x : ℝ) := Complex.exp ((x:ℂ) * Complex.I)
  change (r:ℂ) * (∫ t : ℝ in -1..1, f (t*r)) = _
  rw [← Complex.real_smul, intervalIntegral.smul_integral_comp_mul_right f r,
    neg_one_mul, one_mul, show (∫ t in -r..r, f t) = _ from integral_exp_mul_I_eq_sinc r]
  ring

def modulate (t : ℝ) : ℂ := ((π/4 : ℝ) : ℂ) * wave (d-π/2) t

theorem seed_int (w : ℝ) :
    (∫ t : ℝ in -1..1, modulate t * wave w t) = (seed w : ℂ) := by
  have h (t : ℝ) : modulate t * wave w t =
      ((π/4 : ℝ) : ℂ) * wave (w+d-π/2) t := by
    unfold modulate wave
    rw [mul_assoc, ← Complex.exp_add]
    congr 2
    push_cast
    ring
  simp_rw [h]
  rw [intervalIntegral.integral_const_mul,sinc_int,seed]
  push_cast
  ring

/-- C bounds amplification of error on the time interval of radius R. -/
def Window (R C : ℝ) (f : ℝ → ℂ) : Prop :=
  ∀ {ι : Type} [Fintype ι] (w : ι → ℝ) (a : ι → ℂ) (v : ℂ) (ε : ℝ),
    0 ≤ ε → (∀ t : ℝ, |t| ≤ R → ‖(∑ i, a i * wave (w i) t) - v‖ ≤ ε) →
      ‖(∑ i, a i * f (w i)) - v * f 0‖ ≤ C * ε

theorem seed_window : Window 1 2 (fun w => (seed w : ℂ)) := by
  intro ι inst w a v ε he h
  have lint (i : ι) : IntervalIntegrable
      (fun t => a i * (modulate t * wave (w i) t)) volume (-1) 1 := by
    apply Continuous.intervalIntegrable
    unfold modulate wave
    fun_prop
  have rint : IntervalIntegrable
      (fun t => v * (modulate t * wave 0 t)) volume (-1) 1 := by
    apply Continuous.intervalIntegrable
    unfold modulate wave
    fun_prop
  have ll : IntervalIntegrable
      (fun t => ∑ i, a i * (modulate t * wave (w i) t)) volume (-1) 1 := by
    apply Continuous.intervalIntegrable
    unfold modulate wave
    fun_prop
  have est : ‖∫ t in (-1:ℝ)..1,
      (∑ i, a i * (modulate t * wave (w i) t)) - v * (modulate t * wave 0 t)‖ ≤
      ε * |(1:ℝ) - -1| := by
    apply intervalIntegral.norm_integral_le_of_norm_le_const
    intro t ht
    rw [Set.uIoc_of_le (by norm_num : (-1:ℝ) ≤ 1)] at ht
    have hm : ‖modulate t‖ ≤ 1 := by
      rw [modulate,norm_mul,wave_unit,mul_one,Complex.norm_real,Real.norm_eq_abs,
        abs_of_pos (by positivity)]
      linarith [pi_lt_d2]
    have idn : (∑ i, a i * (modulate t * wave (w i) t)) -
        v * (modulate t * wave 0 t) = modulate t * ((∑ i, a i * wave (w i) t) - v) := by
      rw [mul_sub, Finset.mul_sum,show wave 0 t = 1 by simp [wave],mul_one,mul_comm v]
      simp_rw [mul_left_comm (modulate t)]
    rw [idn,norm_mul]
    exact (mul_le_mul hm (h t (abs_le.mpr ⟨ht.1.le,ht.2⟩)) (norm_nonneg _) zero_le_one).trans
      (one_mul ε).le
  rw [intervalIntegral.integral_sub ll rint,
    intervalIntegral.integral_finsetSum (f := fun i t => a i * (modulate t * wave (w i) t))
      (fun i _ => lint i)] at est
  simp only [intervalIntegral.integral_const_mul, seed_int] at est
  convert est using 1
  norm_num
  ring

theorem Window.mul {r s A B : ℝ} {f g : ℝ → ℂ}
    (hf : Window r A f) (hg : Window s B g) (hb : 0 ≤ B) :
    Window (r+s) (A*B) (fun w => f w * g w) := by
  intro ι inst w a v ε he h
  have hh := hf w (fun i => a i * g (w i)) (v*g 0) (B*ε) (mul_nonneg hb he)
  simp only [mul_assoc, mul_comm (g _)] at hh
  rw [mul_assoc]
  apply hh
  intro t ht
  have h' := hg w (fun i => a i * wave (w i) t) v ε he
  simp only [mul_assoc, ← wave_add] at h'
  exact h' (fun u hu => h (t+u) ((abs_add_le _ _).trans (add_le_add ht hu)))

theorem one_window {r : ℝ} (hr : 0 ≤ r) : Window r 1 (fun _ => 1) := by
  intro ι inst w a v ε he h
  simpa [wave] using h 0 (by simpa using hr)

theorem Window.step {r A : ℝ} {f : ℝ → ℂ}
    (hf : Window r A f) (hr : 0 ≤ r) (ha : 0 ≤ A) :
    Window (r+r) (2*(A*A)+1) (fun w => 2 * f w ^ 2 - 1) := by
  intro ι inst w a v ε he h
  have h1 := hf.mul hf ha w a v ε he h
  have h2 := one_window (add_nonneg hr hr) w a v ε he h
  have eqn : (∑ i, a i * (2 * f (w i) ^ 2 - 1)) - v * (2 * f 0 ^ 2 - 1) =
      2 * ((∑ i, a i * (f (w i) * f (w i))) - v * (f 0 * f 0)) -
      ((∑ i, a i * 1) - v * 1) := by
    simp only [pow_two,mul_sub, Finset.sum_sub_distrib,Finset.mul_sum,mul_left_comm (2:ℂ)]
    ring
  rw [eqn]
  apply (norm_sub_le _ _).trans
  rw [norm_mul,show ‖(2:ℂ)‖ = (2:ℝ) by simp]
  linarith only [h1,h2]

def loss : ℕ → ℝ
  | 0 => 2
  | j+1 => 2 * (loss j * loss j) + 1

theorem loss_pos (j : ℕ) : 0 < loss j := by
  cases j <;> rw [loss] <;> nlinarith [mul_self_nonneg (loss 0)]

theorem amp_window (j : ℕ) :
    Window (2^j) (loss j) (fun w => (amp j (seed w) : ℂ)) := by
  induction j with
  | zero => rw [pow_zero,loss]; exact seed_window
  | succ j ih =>
    rw [pow_succ,mul_two,loss]
    simp only [amp,Complex.ofReal_sub,Complex.ofReal_mul,Complex.ofReal_one,
      Complex.ofReal_ofNat,Complex.ofReal_pow]
    exact ih.step (by positivity) (loss_pos j).le

def cost := loss 11

theorem cost_pos : 0 < cost := loss_pos _

theorem W_window : Window 2048 cost (fun w => (W w : ℂ)) := by
  intro ι inst w a v ε he h
  have hh := amp_window 11 w a v ε he (by norm_num; exact h)
  simp only [W,Complex.ofReal_div,← mul_div_assoc,← Finset.sum_div,← sub_div]
  rw [norm_div,Complex.norm_real,Real.norm_eq_abs,abs_of_pos (by linarith [high])]
  exact (div_le_self (norm_nonneg _) (by linarith [high])).trans hh

theorem Window.pow {r C : ℝ} {f : ℝ → ℂ} (h : Window r C f) (hc : 0 ≤ C) (n : ℕ) :
    Window (n*r) (C^n) (fun w => f w ^ n) := by
  induction n with
  | zero =>
    simp only [Nat.cast_zero, zero_mul, pow_zero]
    exact one_window le_rfl
  | succ n ih =>
    simp only [Nat.cast_succ,add_mul,one_mul,pow_succ]
    exact Window.mul (f := fun w => f w ^ n) (g := f) ih h hc

theorem repeated_window (n : ℕ) :
    Window (n*2048) (cost^n) (fun w => (W w : ℂ)^n) :=
  Window.pow (f := fun w => (W w : ℂ)) W_window cost_pos.le n

#print axioms repeated_window
end LocalCharge
