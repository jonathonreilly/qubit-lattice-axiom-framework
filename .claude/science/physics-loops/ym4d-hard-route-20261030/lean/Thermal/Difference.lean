import Mathlib

/-! A one-sided extrapolation estimate on a uniform mesh. -/

open Set
open scoped ContDiff

noncomputable section
namespace GapChain.Thermal

def delta (f : ℝ → ℝ) (h : ℝ) : ℕ → ℝ → ℝ
  | 0 => f
  | k + 1 => fun x => delta f h k (x + h) - delta f h k x

theorem delta_abs {f : ℝ → ℝ} {x h A : ℝ} {k : ℕ}
    (hs : ∀ i : ℕ, i ≤ k → |f (x + i * h)| ≤ A) :
    |delta f h k x| ≤ 2 ^ k * A := by
  induction k generalizing x with
  | zero => simpa [delta] using hs 0 le_rfl
  | succ k ih =>
    have h₁ := ih (x := x + h) (by
      intro i hi
      convert hs (i + 1) (by omega) using 3
      push_cast
      ring)
    have h₀ := ih (x := x) (fun i hi => hs i (by omega))
    rw [delta, pow_succ]
    exact (abs_sub _ _).trans (by linarith)

-- Only upper bounds on the highest differences are needed off the initial mesh.
theorem propagate {f : ℝ → ℝ} {x h A : ℝ} {k N : ℕ} (hA : 0 ≤ A)
    (hs : ∀ i : ℕ, i ≤ k → |f (x + i * h)| ≤ A)
    (ht : ∀ j : ℕ, j + k ≤ N → delta f h k (x + j * h) ≤ 2 ^ k * A)
    (t i : ℕ) (hi : i ≤ k) (hn : t + i ≤ N) :
    delta f h i (x + t * h) ≤ 2 ^ i * 3 ^ t * A := by
  induction t generalizing i with
  | zero =>
    simpa using (le_abs_self _).trans
      (delta_abs (k := i) (x := x) (h := h) (f := f) (fun j hj => hs j (hj.trans hi)))
  | succ t ih =>
    rcases hi.eq_or_lt with rfl | hi'
    · refine (ht _ hn).trans (mul_le_mul_of_nonneg_right ?_ hA)
      exact le_mul_of_one_le_right (by positivity) (one_le_pow₀ (by norm_num))
    have h₀ := ih i hi (by omega)
    have h₁ := ih (i + 1) hi' (by omega)
    rw [delta, pow_succ] at h₁
    rw [show x + ((t + 1 : ℕ) : ℝ) * h = x + t * h + h by push_cast; ring, pow_succ]
    linarith

theorem delta_deriv {f : ℝ → ℝ} (hf : Differentiable ℝ f) (h : ℝ) (k : ℕ) (x : ℝ) :
    HasDerivAt (delta f h k) (delta (deriv f) h k x) x := by
  induction k generalizing x with
  | zero => exact (hf x).hasDerivAt
  | succ k ih =>
    have ha := (ih (x + h)).comp x ((hasDerivAt_id' x).add_const h)
    simpa only [Function.comp_def, Pi.sub_def, mul_one, delta] using ha.sub (ih x)

theorem delta_value {f : ℝ → ℝ} (hf : ContDiff ℝ ∞ f) {h : ℝ} (hh : 0 < h)
    (k : ℕ) (x : ℝ) :
    ∃ y ∈ Icc x (x + k * h), delta f h k x = h ^ k * iteratedDeriv k f y := by
  induction k generalizing f x with
  | zero => exact ⟨x, by simp, by simp [delta]⟩
  | succ k ih =>
    obtain ⟨hd, hc⟩ := contDiff_infty_iff_deriv.mp hf
    have hD := delta_deriv hd h k
    obtain ⟨t, ⟨ht, ht'⟩, he⟩ := exists_hasDerivAt_eq_slope _ _
      (show x < x + h by linarith) (continuous_iff_continuousAt.mpr
        (fun z => (hD z).continuousAt)).continuousOn (fun z _ => hD z)
    rw [add_sub_cancel_left, eq_div_iff hh.ne'] at he
    obtain ⟨y, ⟨hy, hy'⟩, he'⟩ := ih hc t
    refine ⟨y, ⟨ht.le.trans hy, ?_⟩, ?_⟩
    · push_cast
      linarith
    · simp only [delta]
      rw [← he, he', pow_succ, iteratedDeriv_succ']
      ring

#print axioms delta_abs
#print axioms propagate
#print axioms delta_deriv
#print axioms delta_value

end GapChain.Thermal
end
