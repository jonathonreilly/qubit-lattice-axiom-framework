import WilsonPlaneExhaust

/-! Bound the total error on all tests of fixed size by a
finite sum of coefficient errors. This pays for every tuple. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave

variable (D : Finset Cell) (j k : ℕ) (c d : Tuple → ℝ)

def totalError := ∑ y : Fin k → ↥D,
  |c ⟨k,fun i => y i⟩ - d ⟨k,fun i => y i⟩| * (j:ℝ)^k

theorem controls (L K : ℕ) (f : Fin k → Point → ℝ) (t : ∀ i, tame j (f i)) :
    |evaluate L K f D c - evaluate L K f D d| ≤ totalError D j k c d := by
  unfold evaluate
  rw [← sum_sub_distrib]
  apply (abs_sum_le_sum_abs _ _).trans
  apply sum_le_sum
  intro y _
  rw [← sub_mul,abs_mul,abs_prod]
  apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
  have h := prod_le_prod (s:=univ) (f:=fun i => |f i (bary L K (y i))|)
    (fun i _ => abs_nonneg _) (fun i _ => (t i).1 _)
  simpa only [prod_const,card_univ,Fintype.card_fin] using h

theorem accurate {c : ℕ → Tuple → ℝ}
    (a : ∀ x, Tendsto (fun t => c t x) atTop (nhds (d x))) :
    Tendsto (fun t => totalError D j k (c t) d) atTop (nhds 0) := by
  have z (x : Tuple) :
      Tendsto (fun t => |c t x - d x| * (j:ℝ)^k) atTop (nhds 0) := by
    simpa using ((a x).sub_const (d x)).abs.mul_const ((j:ℝ)^k)
  simpa only [totalError,sum_const_zero] using
    tendsto_finsetSum (univ : Finset (Fin k → ↥D))
      (fun y _ => z ⟨k,fun i => y i⟩)

#print axioms controls
#print axioms accurate
end ObliqueWilson.Time.Smeared
