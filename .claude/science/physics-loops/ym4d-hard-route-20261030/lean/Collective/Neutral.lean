import Mathlib

/-! From a bound on a positive approximation of the neutral trace ratio
to a single-cube trace threshold. -/
open Real
namespace Collective
noncomputable section

/-- A spectral list of normalized positive modes at one time,
omitting the single vacuum. -/
theorem thermal {I : Type*} (x : I → ℝ) (s : Summable x)
    (hx : ∀ i, 0 ≤ x i) (hu : ∀ i, x i ≤ 1) :
    1 + ∑' i, (x i)^2 ≤ 1 + ∑' i, x i ∧
    1 + ∑' i, (x i)^2 ≤ 1 + (∑' i, x i)^2 := by
  have b (i : I) : (x i)^2 ≤ x i := by nlinarith [hx i, hu i]
  have t := Summable.of_nonneg_of_le (fun i => sq_nonneg (x i)) b s
  have d (i : I) : (x i)^2 ≤ x i * ∑' j, x j := by
    rw [sq]
    exact mul_le_mul_of_nonneg_left (s.le_tsum i (fun j _ => hx j)) (hx i)
  constructor
  · exact add_le_add le_rfl (t.tsum_le_tsum b s)
  · have e := t.tsum_le_tsum d (s.mul_right (∑' j, x j))
    rw [tsum_mul_right] at e
    rw [sq]
    exact add_le_add le_rfl e

/-- D denotes the trace at p and E at 2p. The factor 9/5 is
attained at D=3/2 by a single excited mode of weight 1/2. -/
theorem margin {D E : ℝ} (mono : E ≤ D)
    (sq : E ≤ 1 + (D-1)^2) (test : 5*D^2 < 9*E) : D < 3/2 := by
  have h : D < 2 := by nlinarith
  by_contra! bad
  nlinarith [mul_nonneg (show 0 ≤ D-3/2 by linarith) (show 0 ≤ 2-D by linarith)]

/-- The normalization per layer cancels from the signed difference.
A,B are exact log partition functions, U,V their approximations. -/
theorem neutralTest {D E A B U V c u v : ℝ} (hd : 1 ≤ D)
    (he : 0 < E) (mono : E ≤ D) (sq : E ≤ 1 + (D-1)^2)
    (first : A = c + log D) (second : B = 2*c + log E)
    (one : |A-U| ≤ u) (two : |B-V| ≤ v)
    (test : 2*U - V + (2*u+v) < log (9/5)) :
    D < 3/2 := by
  have dp : 0 < D := by linarith
  have e : log (D^2/E) < log (9/5) := by
    rw [log_div (by positivity) he.ne', log_pow]
    norm_num only [Nat.cast_ofNat]
    rw [abs_le] at one two
    linarith
  have t : D^2/E < 9/5 := (log_lt_log_iff (by positivity) (by norm_num)).mp e
  rw [div_lt_div_iff₀ he (by norm_num)] at t
  exact margin mono sq (by linarith)

#print axioms thermal
#print axioms margin
#print axioms neutralTest
end
end Collective
