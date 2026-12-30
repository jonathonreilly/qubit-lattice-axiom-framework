import WilsonTimeInkTilt

/-!
Summing all words with any common real fugacity. At one
this is normalization of the probability law for each length.
-/
noncomputable section
open Matrix Finset
namespace ObliqueWilson.Time.Ink

def degree {n : ℕ} (w : Word n) := ∑ i, (w i).val

theorem transform (r z : ℝ) (n : ℕ) :
    ∑ w : Word n, z^degree w • line r n w = tilt r z ^ n := by
  induction n with
  | zero => simp [degree,line]
  | succ n ih =>
    rw [pow_succ',← ih,← Equiv.sum_comp (Fin.consEquiv (fun _ : Fin (n+1) => Letter)),
      Fintype.sum_prod_type,tilt,Finset.sum_mul]
    refine sum_congr rfl fun a _ => ?_
    rw [Finset.mul_sum]
    refine sum_congr rfl fun w _ => ?_
    change z ^ degree (Fin.cons a w) • line r (n+1) (Fin.cons a w) = _
    simp only [degree,Fin.sum_univ_succ,Fin.cons_zero,Fin.cons_succ,line,
      Matrix.smul_mul,Matrix.mul_smul,smul_smul,pow_add]
    rw [mul_comm (z^a.val)]

theorem total {r : ℝ} (lo : 1/2 ≤ r) (z : ℝ) (n : ℕ) :
    ∑ w : Word n, z^degree w * mass r n w = scalar z ^ n := by
  have rp : 0 < r := by linarith
  have t := congrArg trace (transform r z n)
  rw [generating,Matrix.trace_sum] at t
  simp only [Matrix.trace_smul,smul_eq_mul] at t
  simp only [mass,← mul_div_assoc,← sum_div,t]
  exact mul_div_cancel_right₀ _ (by positivity)

theorem normalize {r : ℝ} (lo : 1/2 ≤ r) (n : ℕ) : ∑ w, mass r n w = 1 := by
  simpa [show scalar 1 = 1 by norm_num [scalar]] using total lo 1 n

theorem summed (r : ℝ) (n : ℕ) :
    ∑ w, line r n w = T (r^n) := by
  simpa [zero_tilt,power] using transform r 1 n

#print axioms transform
#print axioms total
#print axioms normalize
#print axioms summed
end ObliqueWilson.Time.Ink
