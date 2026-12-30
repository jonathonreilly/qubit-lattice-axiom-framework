import WilsonBandSmall

/-!
If the moments of a symmetric operator are bounded by B times
a geometric sequence, the first moment satisfies the same rate
with B replaced by the norm squared. No uniform bound on B
over test functions or lattice volumes is needed.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Wave.Band
open Fold

theorem geometric_rate (a : ℕ → ℝ) (nn : 0 ≤ a 0)
    (cs : ∀ n, a n ^ 2 ≤ a 0 * a (n+n)) {B r : ℝ} (rp : 0 < r)
    (bound : ∀ n, a n ≤ r^n * B) : a 1 ≤ r * a 0 := by
  by_contra! bad
  have p : 0 < a 0 := by
    rcases nn.eq_or_lt with h|h
    · have e := cs 1
      rw [← h,zero_mul] at e
      rw [← h,mul_zero] at bad
      exact (not_le.mpr (sq_pos_of_pos bad) e).elim
    exact h
  let t := a 1 / a 0
  have gt : r < t := (lt_div_iff₀ p).mpr bad
  have tp := rp.trans gt
  have low (k : ℕ) : t^(2^k) * a 0 ≤ a (2^k) := by
    induction k with
    | zero => simp [t,p.ne']
    | succ k ih =>
      have m := (pow_le_pow_left₀ (by positivity) ih 2).trans (cs (2^k))
      rw [mul_pow] at m
      rw [pow_succ 2 k,Nat.mul_two,pow_add]
      apply le_of_mul_le_mul_left _ p
      linarith only [m]
  have g : 1 < t/r := (one_lt_div rp).mpr gt
  obtain ⟨n,large⟩ := pow_unbounded_of_one_lt (B/a 0) g
  have e := large.trans_le (pow_le_pow_right₀ g.le (show n < 2^n from Nat.lt_two_pow_self).le)
  rw [div_pow,div_lt_div_iff₀ p (by positivity)] at e
  rw [mul_comm B] at e
  exact not_lt_of_ge ((low n).trans (bound _)) e

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (β : ℝ) [IsProbabilityMeasure (law G N β)]

def mass (f : Obs G N) := ∫ U, |f U| ∂law G N β

theorem moment_rate (T : Op G N) (sym : adj (law G N β) T T) (f : Obs G N)
    {r : ℝ} (rp : 0 < r)
    (decay : ∀ n : ℕ, mass β ((T^n) f) ≤ r^n * mass β f) :
    test (law G N β) f (T f) ≤ r * test (law G N β) f f := by
  let μ := law G N β
  let a (n : ℕ) := test μ f ((T^n) f)
  have init : a 0 = test μ f f := by simp [a]
  have nn : 0 ≤ a 0 := by rw [init]; exact (square μ).pos f
  have cs (n : ℕ) : a n ^ 2 ≤ a 0 * a (n+n) := by
    have x : a (n+n) = test μ ((T^n) f) ((T^n) f) := by
      unfold a
      rw [pow_add,Module.End.mul_apply,← sym.pow n]
    rw [init,x]
    exact Orbit.cs β f _
  have bound (n : ℕ) : a n ≤ r^n * (‖f‖ * mass β f) := by
    let g := (T^n) f
    have i := g.continuous.abs.integrable_of_hasCompactSupport (μ := μ)
      (HasCompactSupport.of_compactSpace _)
    have h := integral_mono (mul_int μ g f) (i.mul_const ‖f‖) fun U => by
      change g U * f U ≤ |g U| * ‖f‖
      refine (le_abs_self _).trans ?_
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (by simpa using f.norm_coe_le_norm U) (abs_nonneg _)
    rw [integral_mul_const] at h
    exact h.trans ((mul_le_mul_of_nonneg_right (decay n) (norm_nonneg f)).trans_eq (by ring))
  have h := geometric_rate a nn cs rp bound
  simpa only [a,pow_one,pow_zero,Module.End.one_apply] using h

#print axioms geometric_rate
#print axioms moment_rate
end ObliqueWilson.Wave.Band
