import ArmContract

/-! Sum the initial autocorrelations and test the primitive
against its one-step difference. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Bath
variable (D : Region N)

theorem autocorrelation (f : Obs G N) (m : ℕ) :
    Q β (run β D m f) ≤ bil β f (run β D m f) := by
  let k := m/2
  by_cases e : m = k+k
  · refine (anti β D f (show k ≤ m by unfold k; omega)).trans ?_
    change bil β (run β D k f) (run β D k f) ≤ _
    rw [cross,← e]
  have u : m = k+(k+1) := by unfold k at *; omega
  refine (anti β D f (show k+1 ≤ m by omega)).trans ?_
  change Q β (run β D (k+1) f) ≤ _
  rw [← show k+(k+1) = m from u.symm,← cross,step]
  exact jensen β D _

def partialSum (f : Obs G N) (m : ℕ) := ∑ k ∈ range m, run β D k f

theorem telescope (f : Obs G N) (m : ℕ) :
    partialSum β D f m - update β D (partialSum β D f m) = f - run β D m f := by
  induction m with
  | zero => simp [partialSum,run]
  | succ m ih =>
    have e : partialSum β D f (m+1) = partialSum β D f m + run β D m f := sum_range_succ _ _
    rw [e,map_add,step]
    rw [show f - update β D (run β D m f) =
      (f - run β D m f) + run β D m f - update β D (run β D m f) by abel,← ih]
    abel

theorem nonnegative (f : Obs G N) (m : ℕ) :
    0 ≤ bil β (partialSum β D f m) (run β D m f) := by
  rw [partialSum,bil_sum]
  apply sum_nonneg
  intro i _
  rw [cross]
  exact (nonneg β _).trans (autocorrelation β D f _)

theorem accumulated (f : Obs G N) (m : ℕ) :
    m * Q β (run β D m f) ≤ bil β (partialSum β D f m) f := by
  rw [Columns.sym β,partialSum,map_sum]
  have a : m * Q β (run β D m f) = ∑ _ ∈ range m, Q β (run β D m f) := by
    rw [sum_const,card_range,nsmul_eq_mul]
  rw [a]
  exact sum_le_sum fun k hk => (anti β D f (mem_range.mp hk).le).trans (autocorrelation β D f _)

#print axioms autocorrelation
#print axioms telescope
#print axioms nonnegative
#print axioms accumulated
end Bath
end Arm
end ObliqueWilson.Time.Shear.Ward
